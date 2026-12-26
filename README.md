# RustyStore

**The best Rust apps for everyone. No coding needed.**

[![License: MIT](https://img.shields.io/badge/license-MIT-f59e0b?style=flat-square)](LICENSE)
[![Live site](https://img.shields.io/badge/live-rustystore.aivaultpro.com-2f81f7?style=flat-square)](https://rustystore.aivaultpro.com/)
[![Community](https://img.shields.io/badge/community-r%2FRustStore-ff4500?style=flat-square)](https://www.reddit.com/r/RustyStore/)

![RustyStore](assets/rustystore.png)

230 curated Rust apps, 190 of them free, explained in plain Chinese and English. Every entry links to the official download only. This project hosts and redistributes no installers.

**Live site:** https://rustystore.aivaultpro.com/ · **English:** https://rustystore.aivaultpro.com/en/ · **Community:** https://www.reddit.com/r/RustyStore/

Made by one person. If RustyStore helps you find a good app, please consider supporting it: [☕ Buy me a coffee](https://buymeacoffee.com/rickl337)

> [!IMPORTANT]
> **Get Rust apps only from each app's official link on the live site.** RustyStore never mirrors, repacks, or re-hosts installers.

| **Plain language** | **Official downloads only** | **Free first** |
|---|---|---|
| What it does, why it is good, and whether it is free, in Chinese and English, written for ordinary users, not only developers. | Every button goes to the developer's official site or release page. No mirrors, no repacks, no bundled junk. | Featured picks are fully free, our own apps excepted. Paid promotion, when it exists, is labeled Sponsored and never buys a listing verdict. |

## Why

Most Rust app lists are built for developers. RustyStore is built for everyone: what an app does, why it is good, whether it is free, and where to get it officially, in plain language, Chinese first, English in sync.

## Listing rules

1. The app must be written in Rust: a `Cargo.toml` in its repo, or an official statement that it is built with Rust. Unverified apps are not listed.
2. Official download links only. No mirrors, no repacks.
3. Featured picks are fully free, our own apps excepted.
4. Use the official icon or logo when one exists.
5. Chinese and English entries stay in sync.
6. Paid promotion is labeled Sponsored. It buys exposure only, never Rust proof, never an Editor's Pick, never a changed verdict.

## Add your app (self-submission)

Built a Rust app? Add it yourself with a pull request — a few lines of TOML:

1. Copy `data/apps/_template.toml` to `data/apps/<your-app>.toml` and fill it in (name, repo, official download, one plain-language sentence in English and Chinese, what it replaces, price).
2. Open a pull request. CI checks the fields, that the repo has a `Cargo.toml` (or an official Rust statement), and that links work.
3. A maintainer gives it a quick look, then it goes live in Chinese and English. Listing is free; paid promotion, when it exists, is labeled Sponsored and never buys a verdict.

No GitHub? Suggest an app: [support@aivaultpro.com](mailto:support@aivaultpro.com) or post in [r/RustyStore](https://www.reddit.com/r/RustyStore/) with your `Cargo.toml` or official Rust statement.

Machine-readable catalog: https://rustystore.aivaultpro.com/data/apps.json (all apps + alternatives map, free to cite with a link back).

## Repository layout

- `site/` — the static website: Chinese `index.html`, English `en/index.html`, official app icons in `icons/`
- `data/` — catalog notes and schema for contributors
- `assets/` — README screenshot
- `CONTRIBUTING.md` — how to add or fix an app
- `LICENSE` — MIT for code and catalog text; app names, logos and icons belong to their owners

## Run locally

Any static server works:

```bash
python3 -m http.server -d site 8080
```

## Support

RustyStore is free to browse and free to list. Support keeps the catalog, icons and verification work going:

[☕ Buy me a coffee](https://buymeacoffee.com/rickl337)

## Trademark

"RustyStore", the domain, and the community are maintained by AI Vault Pro. The MIT license covers code and catalog text, not the brand. Rust is a trademark of the Rust Foundation; this project is not affiliated with or endorsed by the Rust Foundation.

## License

MIT, see [LICENSE](LICENSE). By TXJ · Tianxuanjing.
