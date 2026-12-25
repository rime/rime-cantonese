[粵語](README.md) | [官話](README-cmn.md)

<p align="center">
  <a href="https://canclid.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/canclid-lockup-horizontal-on-dark.svg"/>
      <source media="(prefers-color-scheme: light)" srcset="./assets/canclid-lockup-horizontal.svg"/>
      <img src="./assets/canclid-lockup-horizontal.svg" alt="CanCLID — Cantonese Computational Linguistics Infrastructure Development Workgroup" width="240"/>
    </picture>
  </a>
</p>

<h1 align="center">Rime IME Cantonese Input Schema(Jyutping)</h1>

<p align="center">
  <a href="https://github.com/rime/rime-cantonese/releases"><img src="https://img.shields.io/github/v/release/rime/rime-cantonese?style=flat&label=Release&labelColor=12151C&color=0969da" alt="Release" height="24"/></a>
  <a href="https://github.com/rime/rime-cantonese/actions/workflows/deploy-test.yml"><img src="https://img.shields.io/github/actions/workflow/status/rime/rime-cantonese/deploy-test.yml?style=flat&label=Build&labelColor=12151C&logo=github&logoColor=white" alt="Build Status" height="24"/></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/divider-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/divider-light.svg"/><img src="./assets/badges/divider-light.svg" alt="" height="24"/></picture>
  <a href="https://www.jyutping.org/en/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/jyutping-en-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/jyutping-en-light.svg"/><img src="./assets/badges/jyutping-en-light.svg" alt="Jyutping" height="24"/></picture></a>
  <a href="https://t.me/rime_cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/telegram-en-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/telegram-en-light.svg"/><img src="./assets/badges/telegram-en-light.svg" alt="Telegram Group" height="24"/></picture></a>
  <a href="https://github.com/rime/rime-cantonese/issues"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/contribute-en-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/contribute-en-light.svg"/><img src="./assets/badges/contribute-en-light.svg" alt="Contribute" height="24"/></picture></a>
</p>

<p align="center">
  Developed and maintained by the <a href="https://canclid.org/">Cantonese Computational Linguistics Infrastructure Development Workgroup (CanCLID)</a>.<br/>
  Released under the <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 International License (CC BY 4.0)</a>.
</p>

<p align="center">
  <a href="https://jyutping.net"><img src="https://github.com/user-attachments/assets/f1e5b71f-f60e-4c35-8744-2513ce9e643b" alt="Download Rime Cantonese at jyutping.net"/></a>
</p>

> [!WARNING]
> **Note for macOS Squirrel Users**: Updating via Squirrel's built-in updater replaces the bundled Cantonese schemas with stock Mandarin defaults. Please download the pre-packaged `.pkg` installer from [Releases](https://github.com/rime/rime-cantonese/releases) or [jyutping.net](https://jyutping.net) and reinstall (no need to uninstall first; log out and log back in after installation).

---

## Typing Demo

This recipe ships two schemas: **`jyut6ping3`** (numbered-tone Jyutping display) and **`jyut6ping3_ipa`** (IPA transcription display). Press <kbd>Space</kbd> to commit Chinese characters, or <kbd>Ctrl</kbd> + <kbd>Enter</kbd> to commit the Jyutping / IPA string directly.

| Jyutping (`jyut6ping3`) | Jyutping · IPA (`jyut6ping3_ipa`) |
| :---: | :---: |
| <img src="./demo/tone.svg" alt="Rime Cantonese Jyutping tone demo" width="400"/> | <img src="./demo/ipa.svg" alt="Rime Cantonese IPA demo" width="400"/> |

## Quick Installation

| Platform / Method | Installation |
| :--- | :--- |
| **Windows / macOS Bundled Installers** | Download one-click Weasel (`.exe`) or Squirrel (`.pkg`) installers from [**jyutping.net**](https://jyutping.net) or [**GitHub Releases**](https://github.com/rime/rime-cantonese/releases) |
| **Plum (`rime-install`) Recipe** | Recipe: ℞ **`cantonese`** (`bash rime-install cantonese`) |
| **Debian / Ubuntu** | `sudo apt install ibus-rime rime-data-jyut6ping3` (or with `fcitx5-rime`) |
| **Arch Linux** | `sudo pacman -S rime-cantonese` |

## Romanization Scheme & Related Tools

- This schema **exclusively** uses the _LSHK Jyutping Romanization Scheme_ (**粵拼**):
  - [Jyutping Official Guide (jyutping.org)](https://www.jyutping.org/en/jyutping/)
  - [LSHK Jyutping Page](https://www.lshk.org/jyutping)
  - [Jyutping on Wikipedia](https://en.wikipedia.org/wiki/Jyutping)
- IPA display in `jyut6ping3_ipa` follows Bauer, Robert S., and Paul K. Benedict. _Modern Cantonese Phonology_. Berlin: Mouton de Gruyter, 1997 (Section 1.3 _Cantonese rimes_, pp. 48–92).
- Patches for other Cantonese romanization schemes (Yale, EduHK, Sidney Lau, etc.): [`CanCLID/rime-cantonese-schemes`](https://github.com/CanCLID/rime-cantonese-schemes)
- Typesetting & conversion tools for multiple romanization schemes: [`CanCLID/rime-cantonese-schemes-editor`](https://github.com/CanCLID/rime-cantonese-schemes-editor)

---

## Usage Guide

### 1. Tone Input

Tone markers are optional during normal typing, and can be entered with <kbd>v</kbd>, <kbd>x</kbd>, and <kbd>q</kbd> whenever you want to narrow down candidates:

| Tone | Contour | Key | Input Example | Output |
| :--- | :--- | :---: | :--- | :--- |
| Tone 1 | High level / High checked | <kbd>v</kbd> | `siv` / `sikv` | 詩 / 色 |
| Tone 2 | High rising | <kbd>x</kbd> | `six` | 史 |
| Tone 3 | Mid level / Mid checked | <kbd>q</kbd> | `siq` / `sekq` | 試 / 錫 |
| Tone 4 | Low falling | <kbd>vv</kbd> | `sivv` | 時 |
| Tone 5 | Low rising | <kbd>xx</kbd> | `sixx` | 市 |
| Tone 6 | Low level / Low checked | <kbd>qq</kbd> | `siqq` / `sikqq` | 事 / 食 |

### 2. Regional Character Standards

Press <kbd>Ctrl</kbd> + <kbd>`</kbd> to switch among four character glyph standards at any time:

- **Hong Kong Traditional (`香港傳統漢字`)** — default (`reset: 1`)
- **OpenCC Traditional (`傳統漢字`)** — etymological traditional baseline (`reset: 0`)
- **Taiwan Traditional (`臺灣傳統漢字`)** (`reset: 2`)
- **Mainland Simplified (`大陆简化汉字`)** (`reset: 3`)

### 3. Reverse Lookup

Look up the Cantonese Jyutping reading of unfamiliar characters using any of the built-in reverse-lookup prefixes:

| Reverse Lookup Method | Prefix Key | Notes |
| :--- | :---: | :--- |
| Putonghua Pinyin | <kbd>`</kbd> | Built-in `luna_pinyin` lookup |
| [Loengfan (粵語兩分)](https://github.com/CanCLID/rime-loengfan) | <kbd>r</kbd> | Two-part radical decomposition |
| Stroke Order | <kbd>x</kbd> | `h` (一), `s` (丨), `p` (丿), `n` (丶), `z` (乙) |
| Cangjie (5th Gen) | <kbd>v</kbd> | Full Cangjie code |
| Quick / Sucheng (5th Gen) | <kbd>q</kbd> | First + last Cangjie code |

### 4. Fuzzy Pronunciation Support

Fuzzy / merged pronunciations are **disabled by default** (pairs such as `n-/l-`, `ng-/∅-`, `gw-/g-`, `-n/-ng`, and `-t/-k` remain contrastive). To enable specific mergers, uncomment the corresponding lines under `speller/algebra:` in `jyut6ping3.schema.yaml` and redeploy:

```yaml
# Uncomment to allow l- for initial n- (e.g. typing "lei hou" for 你好 "nei5 hou2")
- derive/^n(?!g)/l/
```

### 5. Emoji Input

Press <kbd>Ctrl</kbd> + <kbd>`</kbd> and choose 「有 Emoji」 to enable Cantonese emoji candidates (powered by [rime-emoji-cantonese](https://github.com/rime/rime-emoji-cantonese)). To enable emoji permanently, set `reset: 1` under `emoji_cantonese_suggestion` in `jyut6ping3.schema.yaml`:

```yaml
- name: emoji_cantonese_suggestion
  reset: 1
  states: [ 冇 Emoji, 有 Emoji ]
```

### 6. Next-Word Prediction

This schema includes a Cantonese next-word prediction database (`predict-cantonese.db`), which is **disabled by default** so the candidate menu does not pop up automatically after committing a word. Toggle it anytime via <kbd>Ctrl</kbd> + <kbd>`</kbd> → 「開啓聯想詞」, or enable it by default in `jyut6ping3.schema.yaml`:

```yaml
- name: prediction
  states: [ 關閉聯想詞, 開啓聯想詞 ]
  reset: 1
```

### 7. Special Symbols

Type <kbd>/</kbd> + `symbol code` to insert special symbols. Full symbol tables:

- [`symbols.yaml`](https://github.com/rime/rime-prelude/blob/master/symbols.yaml)
- [`symbols_cantonese.yaml`](symbols_cantonese.yaml)

---

## Dictionary Data Sources

Upstream lexical data is maintained in [`CanCLID/rime-cantonese-upstream`](https://github.com/CanCLID/rime-cantonese-upstream). See the repository [Wiki](https://github.com/rime/rime-cantonese/wiki) for phonological conventions and source references.

## Contributing

Contributions of all kinds are welcome! Feel free to open an [issue or pull request](https://github.com/rime/rime-cantonese/issues), or join our [Telegram group](https://t.me/rime_cantonese) to report issues and share suggestions.
