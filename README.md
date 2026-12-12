# solanatrading

**Historical source snapshot · Read only**

This repository preserves an incomplete research snapshot for code reading. There is no supported build, install command or runnable bot. No wallet, key, account or network access is needed to inspect the files. Do not use this snapshot for transactions.

## What is preserved

- [bot.ts](bot.ts) contains the original TypeScript fragment from [the source snapshot](https://github.com/Llllleon755/solanatrading/commit/5c1f340). Its authorship and redistribution terms have not been independently verified.
- The snapshot includes a historical note and 14 Git links. A Git link records a commit identifier. The original checkout did not contain a `.gitmodules` file with repository addresses.
- [Snapshot inventory](SNAPSHOT.md) records the exact Git links and unresolved local imports. No authoritative dependency manifest, lockfile or TypeScript project configuration is included.

## Inspect offline

From the repository root, run `python3 verify_snapshot.py` with Git and Python 3.9 or newer. It checks tracked object IDs and local import paths without fetching dependencies, executing TypeScript or initializing submodules. Passing this check only verifies the inventory.

## Conditions for resuming development

Recover the original source, licenses and submodule mappings from their maintainers. Restore the manifest, locked dependencies and compiler configuration together. Require an isolated fresh checkout, an offline type check and mock-only tests before changing the project status. Keep the original snapshot available for comparison.
