from pathlib import Path

fichiers = sorted(Path("messages").glob("*.txt"))
print("LE MUR DE L'ÉQUIPE")
for f in fichiers:
    print(f.stem, ":", f.read_text(encoding="utf-8").strip())

print(len(fichiers), "messages")
