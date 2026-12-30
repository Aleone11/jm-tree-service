# Instructions for Claude

## Always work from the latest version (standing rule)

The newest version of this site is the `main` branch on GitHub. Every push to `main` goes live.

Before changing anything, every time:
1. Get the newest `main` from GitHub (fresh clone, or `git fetch` and fast-forward). Never edit from a copy saved in a chat, a download, an artifact or an old branch.
2. Read the recent commits (`git log`) and compare with the live site. If they don't match, stop and tell the site owner before editing.
3. Tell the site owner you are on the latest version, then make the change.

Before publishing:
1. Fetch again. If `main` has moved, start from the new version.
2. Review the full `git diff`. If it removes or reverts anything that wasn't asked for, stop and fix it.
3. If a whole file was supplied from somewhere else, don't just swap it in. Compare it with the current file and carry over anything newer.
4. Never force-push `main`.

Why: a past update to another site was built from an old copy and silently erased newer work.
