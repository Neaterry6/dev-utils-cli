# 🧰 Dev Utils Cli

[![CI](https://github.com/Neaterry6/dev-utils-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/dev-utils-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

Dev utilities CLI — JSON/YAML formatting, hashes, UUIDs, passwords, encoding and cron explanations.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6): [site-crawl-auditor](https://github.com/Neaterry6/site-crawl-auditor) · [web-security-checker](https://github.com/Neaterry6/web-security-checker) · [authorized-pentest-toolkit](https://github.com/Neaterry6/authorized-pentest-toolkit) · [web-scraper-toolkit](https://github.com/Neaterry6/web-scraper-toolkit) · [static-site-builder](https://github.com/Neaterry6/static-site-builder) · [api-tester-cli](https://github.com/Neaterry6/api-tester-cli) · [image-optimizer-toolkit](https://github.com/Neaterry6/image-optimizer-toolkit) · [dev-utils-cli](https://github.com/Neaterry6/dev-utils-cli)

## ✨ Features

- **JSON** format/minify and **YAML** tidy (stdin or argument)
- **Hash** (sha256 and friends), **UUID**, secure **password** generator
- **Encode/decode**: base64, URL, hex
- **Cron explainer**: `0 9 * * 1` → plain English

## 📦 Install

Requires Python 3.10+. No third-party dependencies required.

```bash
git clone https://github.com/Neaterry6/dev-utils-cli
cd dev-utils-cli
pip install -e .
```

## 🚀 Usage

```bash
dev-utils-cli json '{"a":1}'
dev-utils-cli hash hello
dev-utils-cli password --length 24
dev-utils-cli cron "0 9 * * 1"
```

Run `dev-utils-cli --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, APIs, files and systems you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
