# J&M Tree Service & Property Maintenance

Website for J&M Tree Service & Property Maintenance, Rome, NY. A static site with no build step.

Two versions for review:

- `/` (`index.html`): looping treetop video at the top of the page
- `still/`: still photo at the top, plus a page for each service. This folder is self-contained (its own `img/` and `drop.mp4`), so it can be its own Vercel project with Root Directory set to `still`.

The service pages in `still/` are generated: edit `still/index.html` or `tools/build_still_pages.py`, then run `python3 tools/build_still_pages.py`.
