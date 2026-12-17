"""列出两个目录中各自独有的文件。"""

import argparse
import os
from pathlib import Path

FOLDER_1 = Path("/Users/zhuqy/PhotoReadMount/2.照片/赵音的photo")
FOLDER_2 = Path("/Users/zhuqy/PhotoReadMount/赵音的photo")


def raise_walk_error(error: OSError) -> None:
    raise error


def collect_files(root: Path) -> set[str]:
    """递归收集相对于根目录的文件路径。"""
    files = set()
    for directory, _, names in os.walk(root, onerror=raise_walk_error):
        for name in names:
            path = Path(directory) / name
            if path.is_file():
                files.add(path.relative_to(root).as_posix())
    return files


def print_report(root: Path, files: set[str]) -> None:
    print(f"仅存在于 {root}（{len(files)} 个文件）")
    if not files:
        print("  无")
    for path in sorted(files):
        print(f"  {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path, nargs="?", default=FOLDER_1,
                        metavar="目录A")
    parser.add_argument("second", type=Path, nargs="?", default=FOLDER_2,
                        metavar="目录B")
    args = parser.parse_args()

    try:
        first = args.first.expanduser()
        second = args.second.expanduser()
        first_files = collect_files(first)
        second_files = collect_files(second)
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"无法扫描目录：{error}\n")

    print_report(first, first_files - second_files)
    print()
    print_report(second, second_files - first_files)


if __name__ == "__main__":
    main()
