import json
from sys import argv
from pathlib import Path

if __name__ == '__main__':
    path = Path(argv[0])

    file_stems = []

    for file in path.parent.iterdir():
        if file.is_file() and file.suffix.lower() == '.png':
            file_stems.append(file.stem)

    out_file_path = path.parent / f'{path.stem}.json'

    sorted_files = sorted(file_stems)
    sorted_files_json = json.dumps(sorted_files, indent=4)
    out_file_path.write_text(sorted_files_json, encoding='utf-8')
