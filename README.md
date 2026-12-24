# Laurent Hasson — technical portfolio

An offline Python build produces a fully rendered static portfolio. Primary content and navigation do not require JavaScript, a server-side runtime, or a JSON fetch.

## Build and preview

```powershell
python -m pip install -r C:\Projects\repos\ldhasson.github.io\requirements.txt
python C:\Projects\repos\ldhasson.github.io\build.py
python -m http.server 8000 --directory C:\Projects\repos\ldhasson.github.io\public
```

Open `http://localhost:8000/`. The public origin defaults to `https://ldhasson.github.io/`. To test a project-site deployment, pass `--base-url https://example.com --base-path /portfolio/ --output C:\path\to\output` and serve that output beneath `/portfolio/`. The output directory is a publication tree, not the repository root.

Run the automated checks with `python C:\Projects\repos\ldhasson.github.io\tests\test_build.py`. The build itself validates the schema, IDs, topic and case-study references, internal links and canonical URLs. It writes a generated-file manifest into the output and removes only previously generated stale files, preserving unrelated files. Review output before deployment.

## Content

`data/portfolio.json` is the **public-only** content registry. Edit records there; the schema is in `schemas/portfolio.schema.json`. Each asset needs a stable ID, type, title, topics and either a source URL or `"status": "in-progress"`. Patents require a source URL, a source-checked summary and a `patentGroups` array containing one or more of `ecommerce`, `workflows`, `search` and `web`; a record appears in every group assigned to it. Patent, publication, talk and reference titles link directly to available sources; complete descriptions appear on their category pages. Old detail URLs automatically redirect to the relevant category record. Keep IDs and a patent's first group stable or arrange redirects on the host. Patent topic labels and unresolved records remain marked in progress. Case-study bodies use Markdown; raw HTML is escaped. External links open in a new tab; the build checks this behavior. Templates and CSS are in `templates/` and `static/`.

Generated output includes HTML, CSS, sitemap, robots instructions, Atom feed, a public JSON asset index and `.nojekyll`. The supplied portrait is loaded from GitHub; no JavaScript is needed. The site intentionally provides no résumé download.

## Publication and privacy

Only deploy the generated `public/` tree. Publishing that tree does **not** make other files in a public GitHub repository private: the résumé, project brief and any other repository files remain accessible if the repository itself is public. Move private working material to an access-controlled location before making the repository public. Review attribution, sources, rights, claims, permissions and the generated pages before launch. The seed catalog includes research leads and unverified patent records, identified as in progress, not an independently audited bibliography.

GitHub Pages must be configured separately to publish the generated tree (for example via a Pages deployment workflow). Building locally does not change hosting, DNS or domain settings. `robots.txt` is not an access control; use a private preview if content must not be public.