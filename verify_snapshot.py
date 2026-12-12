"""Match the repository inventory without fetching or executing any vendor code."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
links = []
for line in subprocess.check_output(["git", "ls-files", "-s"], cwd=root, text=True).splitlines():
    if line.startswith("160000 "):
        _, sha, _, name = line.split(maxsplit=3)
        links.append((name, sha))
source = (root / "bot.ts").read_text(encoding="utf-8")
imports = sorted(set(re.findall(r"""from\s+['"](\./[^'"]+)['"]""", source)))
lines = ["# Snapshot inventory", "", "## Git links without recorded remotes", "",
         "| Path | Commit |", "| --- | --- |"]
lines.extend(f"| `{name}` | `{sha}` |" for name, sha in links)
lines.extend(["", "## Missing local modules", ""])
lines.extend(f"- `{name}`" for name in imports)
expected = "\n".join(lines) + "\n"
if sys.argv[1:] == ["--print"]:
    print(expected, end="")
    raise SystemExit
if len(links) != 14 or len(imports) != 6 or expected != (root / "SNAPSHOT.md").read_text(encoding="utf-8"):
    raise SystemExit("Snapshot inventory differs. Review the recorded pointers and imports.")
files = [".gitmodules", "package.json", "tsconfig.json"]
files.extend(name + ext for name in imports for ext in (".ts", ".js", "/index.ts", "/index.js"))
if any((root / path).is_file() for path in files):
    raise SystemExit("Sources may have been restored. Review the snapshot status.")
print("Historical inventory verified. 14 unmapped links and 6 unresolved local modules.")
