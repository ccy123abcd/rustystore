# Catalog schema (current)

The catalog currently lives as structured data embedded in `site/index.html` (Chinese) and `site/en/index.html` (English), kept in sync per release. Each entry carries: name, category, plain-language summary, longer description, free/iap/paid flag, official download link, optional winget command, optional official icon under `site/icons/`.

Planned: extract to `data/apps.json` as the single source both pages render from, so contributors edit one file. Until then, edit both language pages in the same change.
