"""列出两个目录中各自独有的文件和文件夹，并保存到 ~/compare_result.txt。"""

import argparse
import os
from pathlib import Path

FOLDER_1 = Path("/Users/zhuqy/PhotoReadMount/2.照片/赵音的photo")
FOLDER_2 = Path("/Users/zhuqy/PhotoReadMount/赵音的photo")


def collect_paths(root: Path) -> tuple[set[str], set[str]]:
    """递归收集相对于根目录的文件和文件夹路径。"""
    files: set[str] = set()
    folders: set[str] = set()
    pending = [(root, "")]
    while pending:
        directory, prefix = pending.pop()
        with os.scandir(directory) as entries:
            for entry in entries:
                relative_path = prefix + entry.name
                if entry.is_dir():
                    folders.add(relative_path)
                    # 列出指向文件夹的符号链接，但不进入链接目标。
                    if not entry.is_symlink():
                        pending.append((Path(entry.path), relative_path + "/"))
                elif entry.is_file():
                    files.add(relative_path)
    return files, folders


def format_report(root: Path, files: set[str], folders: set[str]) -> str:
    lines = [f"仅存在于 {root}"]
    for label, paths in (("文件", files), ("文件夹", folders)):
        lines.append(f"{label}（{len(paths)} 个）")
        lines.extend(f"  {path}" for path in sorted(paths))
        if not paths:
            lines.append("  无")
    return "\n".join(lines)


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
        first_files, first_folders = collect_paths(first)
        second_files, second_folders = collect_paths(second)
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"无法扫描目录：{error}\n")

    first_report = format_report(
        first, first_files - second_files, first_folders - second_folders
    )
    second_report = format_report(
        second, second_files - first_files, second_folders - first_folders
    )
    report = f"{first_report}\n\n{second_report}\n"

    try:
        output = Path.home() / "compare_result.txt"
        output.write_text(report, encoding="utf-8")
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"无法保存比较结果：{error}\n")

    print(report, end="")


if __name__ == "__main__":
    main()
