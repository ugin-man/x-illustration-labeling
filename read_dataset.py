"""Materialize one named research snapshot from its verified files."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re


DATASETS = ('fixed-11543', 'additions-20261124')


def datasets_at(root):
    release = root / 'release.json'
    if not release.exists():
        return DATASETS
    metadata = json.loads(release.read_text(encoding='utf-8'))
    baseline, latest = metadata['baseline'], metadata['latest_additions']
    if baseline != DATASETS[0] or not re.fullmatch(r'additions-\d{8}', latest):
        raise ValueError('Invalid release dataset IDs')
    final = metadata.get('final')
    if final is None:
        return baseline, latest
    if final != latest.replace('additions-', 'final-', 1):
        raise ValueError('Invalid final dataset ID')
    return baseline, latest, final


def load(root, name):
    manifest = json.loads((root / name / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['dataset'] != name:
        raise ValueError('Dataset ID mismatch')
    rows = {}
    for item in manifest['files']:
        path = (root / item['path']).resolve()
        if not path.is_relative_to((root / name).resolve()):
            raise ValueError('Dataset member outside its directory')
        if item.get('storage') == 'per-post-json':
            data = b''.join(p.read_bytes().rstrip(b'\r\n') + b'\n'
                            for p in sorted(path.glob('post-*.json')))
        else:
            data = path.read_bytes()
        expected = item['bytes'], item['sha256']
        actual = len(data), hashlib.sha256(data).hexdigest()
        if actual != expected and (
            item.get('storage') == 'per-post-json' or path.suffix in {'.json', '.jsonl'}
        ):
            data = data.replace(b'\r\n', b'\n')
            actual = len(data), hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise ValueError(f'Checksum mismatch: {path}')
        if path.name.endswith('.gz'):
            data = gzip.decompress(data)
        lines = [line for line in data.splitlines(keepends=True) if line.strip()]
        if len(lines) != item['records']:
            raise ValueError(f'Row count mismatch: {path}')
        for line in lines:
            post = json.loads(line)
            pid = post['post_id']
            if pid in rows:
                raise ValueError(f'Duplicate post: {pid}')
            rows[pid] = (line if line.endswith(b'\n') else line + b'\n',
                         post.get('record_type') == 'exclusion')
    if len(rows) != manifest['records']:
        raise ValueError('Dataset record count mismatch')
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', default=DATASETS[0])
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    root = args.root.resolve()
    datasets = datasets_at(root)
    if args.dataset not in (*datasets, 'combined'):
        parser.error('choose ' + ', '.join((*datasets, 'combined')))
    rows = {}
    names = (args.dataset,)
    if args.dataset == 'combined':
        names = datasets[-1:] if len(datasets) == 3 else datasets
    for name in names:
        selected = load(root, name)
        if rows.keys() & selected.keys():
            raise ValueError('Selected snapshots contain overlapping posts')
        rows.update(selected)
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / 'records.jsonl').open('wb') as all_rows, \
            (args.output / 'labels.jsonl').open('wb') as labels, \
            (args.output / 'exclusions.jsonl').open('wb') as exclusions:
        for raw, excluded in rows.values():
            all_rows.write(raw)
            (exclusions if excluded else labels).write(raw)
    print(json.dumps({'dataset': args.dataset, 'records': len(rows),
                      'labels': sum(not excluded for _, excluded in rows.values()),
                      'exclusions': sum(excluded for _, excluded in rows.values())}))


if __name__ == '__main__':
    main()
