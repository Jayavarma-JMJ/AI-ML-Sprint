import re
from pathlib import Path

# Puzzle 1
# current = Path("/home/ai_ml_sprint/Desktop/AI-ML-Sprint/folder/dummy.csv")
# print(f"{[parent for parent in current.parts]}")

# backup = current.parent / "backups" / current.with_stem(f"{current.stem}_bak").name

# print(f"{backup}")

#Puzzle 2
# files = [
#     Path("policy_2025_v1.pdf"),
#     Path("policy_2026_v12.pdf"),
#     Path("policy_26_v1.pdf"),        # 2-digit year -> skip
#     Path("policy_2025_v1.docx"),    # wrong extension -> skip
#     Path("summary_2025_v1.pdf"),    # wrong prefix -> skip
# ]

# files = [file
#     for file in files
#     if re.fullmatch(r"^policy_[0-9]{4}_v[0-9]+\.pdf$",file.name)
# ]

# print(files)

#puzzle 3
# file = Path("/archive/ABC_2026_SI50L.pdf")
# match = re.search(r"(?P<insurer>[a-zA-Z ]+)_(?P<year>\d{4})_SI(?P<si>\d+)L", file.stem)
# print(match.groupdict())

#puzzle 4

# paths = [Path("docs/readme.txt"), Path("docs/notes.md"), Path("src/archive.tar.gz")]

# new_paths = [
#     path.with_suffix(".md") if path.suffix == ".txt" else path
#     for path in paths
# ]

# print(paths)
# print(new_paths)

#puzzle 5

path = Path("/uploads/Total Care - Plan & Riders (2026).PDF")
match = re.sub(r"[ \-&()]+","_", path.stem).lower().strip("_")
print(match)
final_path = path.parent / f"{match}{path.suffix}"
print(final_path)