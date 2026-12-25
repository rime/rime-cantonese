[English](README-en.md) | [官話](README-cmn.md)

<p align="center">
  <a href="https://canclid.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/canclid-lockup-horizontal-on-dark.svg"/>
      <source media="(prefers-color-scheme: light)" srcset="./assets/canclid-lockup-horizontal.svg"/>
      <img src="./assets/canclid-lockup-horizontal.svg" alt="CanCLID 粵語計算語言學基礎建設組" width="240"/>
    </picture>
  </a>
</p>

<h1 align="center">中州韻輸入法粵語拼音方案</h1>

<p align="center">
  <a href="https://github.com/rime/rime-cantonese/releases"><img src="https://img.shields.io/github/v/release/rime/rime-cantonese?style=flat&label=%E7%A9%A9%E5%AE%9A%E7%89%88%E6%9C%AC&labelColor=12151C&color=0969da" alt="Release" height="24"/></a>
  <a href="https://github.com/rime/rime-cantonese/actions/workflows/deploy-test.yml"><img src="https://img.shields.io/github/actions/workflow/status/rime/rime-cantonese/deploy-test.yml?style=flat&label=%E7%B7%A8%E8%AD%AF%E6%B8%AC%E8%A9%A6&labelColor=12151C&logo=github&logoColor=white" alt="編譯測試" height="24"/></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/divider-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/divider-light.svg"/><img src="./assets/badges/divider-light.svg" alt="" height="24"/></picture>
  <a href="https://www.jyutping.org/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/jyutping-zh-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/jyutping-zh-light.svg"/><img src="./assets/badges/jyutping-zh-light.svg" alt="粵拼 Jyutping" height="24"/></picture></a>
  <a href="https://t.me/rime_cantonese"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/telegram-zh-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/telegram-zh-light.svg"/><img src="./assets/badges/telegram-zh-light.svg" alt="Telegram 交流組" height="24"/></picture></a>
  <a href="https://github.com/rime/rime-cantonese/issues"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/badges/contribute-zh-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="./assets/badges/contribute-zh-light.svg"/><img src="./assets/badges/contribute-zh-light.svg" alt="參與貢獻" height="24"/></picture></a>
</p>

<p align="center">
  本項目由<a href="https://canclid.org/">粵語計算語言學基礎建設組 CanCLID</a>開發同維護，全庫循「<a href="https://creativecommons.org/licenses/by/4.0/">共享創意-署名 4.0 國際（CC BY 4.0）</a>」協議發佈。
</p>

<p align="center">
  <a href="https://jyutping.net"><img src="https://github.com/user-attachments/assets/aa3833a0-f520-46dd-823f-d0e4300f76a6" alt="jyutping.net 一鍵下載粵拼輸入法"/></a>
</p>

> [!WARNING]
> **macOS 用户請注意**：如果你透過鼠鬚管（Squirrel）內置更新功能升級，更新後可能會變返普通話輸入而唔見晒粵語方案。請直接到 [Releases 發佈頁](https://github.com/rime/rime-cantonese/releases) 或 [jyutping.net](https://jyutping.net) 下載返粵拼安裝包重新安裝一次；重新安裝前**唔需要**移除舊版本，安裝後**登出再登入**即可正常使用。

---

## 打字演示

配方內置兩套輸入方案：**`jyut6ping3`**（粵拼聲調數字顯示版）同 **`jyut6ping3_ipa`**（國際音標 IPA 顯示版）。撳 <kbd>空格</kbd> 上屏漢字，撳 <kbd>Ctrl</kbd> + <kbd>Enter</kbd> 可直接上屏粵拼或 IPA 音標。

| 粵語拼音（`jyut6ping3`） | 粵語拼音・IPA 版（`jyut6ping3_ipa`） |
| :---: | :---: |
| <img src="./demo/tone.svg" alt="粵語拼音聲調版打字演示" width="400"/> | <img src="./demo/ipa.svg" alt="粵語拼音 IPA 音標版打字演示" width="400"/> |

## 快速安裝

| 平台／方式 | 安裝方法 |
| :--- | :--- |
| **Windows / macOS 一鍵安裝包** | 前往 [**jyutping.net**](https://jyutping.net) 或 [**GitHub Releases**](https://github.com/rime/rime-cantonese/releases) 下載預置粵拼嘅小狼毫（Weasel `.exe`）或鼠鬚管（Squirrel `.pkg`）安裝包 |
| **東風破（`plum`）配方** | 配方名稱：℞ **`cantonese`**（執行 `bash rime-install cantonese`） |
| **Debian / Ubuntu** | `sudo apt install ibus-rime rime-data-jyut6ping3`（或配搭 `fcitx5-rime`） |
| **Arch Linux** | `sudo pacman -S rime-cantonese` |

## 拼音方案與延伸工具

- 本方案**淨係**支援「香港語言學學會粵語拼音方案」（簡稱「**粵拼**」）：
  - [粵拼 Jyutping 官方網站（jyutping.org）](https://www.jyutping.org/)
  - [香港語言學學會粵拼介紹（lshk.org）](https://www.lshk.org/jyutping)
  - [香港語言學學會粵語拼音方案（維基百科）](https://zh-yue.wikipedia.org/wiki/%E9%A6%99%E6%B8%AF%E8%AA%9E%E8%A8%80%E5%AD%B8%E5%AD%B8%E6%9C%83%E7%B2%B5%E8%AA%9E%E6%8B%BC%E9%9F%B3%E6%96%B9%E6%A1%88)
- `jyut6ping3_ipa` 音標轉寫以 Bauer, Robert S., and Paul K. Benedict. _Modern Cantonese Phonology_. Berlin: Mouton de Gruyter, 1997 為準（詳見 Section 1.3 _Cantonese rimes_, pp. 48–92）。
- 其他粵語拼音方案（耶魯、教院、劉錫祥等）補丁：[`CanCLID/rime-cantonese-schemes`](https://github.com/CanCLID/rime-cantonese-schemes)
- 多方案對照與排版工具：[`CanCLID/rime-cantonese-schemes-editor`](https://github.com/CanCLID/rime-cantonese-schemes-editor)

---

## 使用説明

### 1. 聲調輸入

日常打字可以完全忽略聲調；如果想打埋聲調縮窄候選範圍，可以用 <kbd>v</kbd>、<kbd>x</kbd>、<kbd>q</kbd> 輸入：

| 聲調 | 調類 | 按鍵 | 輸入示例 | 輸出結果 |
| :--- | :--- | :---: | :--- | :--- |
| 第 1 聲 | 陰平／上陰入 | <kbd>v</kbd> | `siv` / `sikv` | 詩 / 色 |
| 第 2 聲 | 陰上 | <kbd>x</kbd> | `six` | 史 |
| 第 3 聲 | 陰去／下陰入 | <kbd>q</kbd> | `siq` / `sekq` | 試 / 錫 |
| 第 4 聲 | 陽平 | <kbd>vv</kbd> | `sivv` | 時 |
| 第 5 聲 | 陽上 | <kbd>xx</kbd> | `sixx` | 市 |
| 第 6 聲 | 陽去／陽入 | <kbd>qq</kbd> | `siqq` / `sikqq` | 事 / 食 |

### 2. 用字標準切換

撳 <kbd>Ctrl</kbd> + <kbd>`</kbd> 打開方案選單，可以隨時切換四種漢字字形標準：

- **香港傳統漢字**（預設，`reset: 1`）
- **傳統漢字**（OpenCC 標準字形，`reset: 0`）
- **臺灣傳統漢字**（`reset: 2`）
- **大陆简化汉字**（`reset: 3`）

### 3. 反查讀音

唔識讀某隻字嗰陣，可以撳以下引導鍵用其他拆字／拼音反查粵拼讀音：

| 反查方式 | 引導鍵 | 備註 |
| :--- | :---: | :--- |
| 普通話拼音 | <kbd>`</kbd> | 內置朙月拼音反查 |
| [粵語兩分](https://github.com/CanCLID/rime-loengfan) | <kbd>r</kbd> | 首尾兩部分拆字查音 |
| 筆畫 | <kbd>x</kbd> | `h` 橫、`s` 豎、`p` 撇、`n` 點、`z` 折 |
| 倉頡五代 | <kbd>v</kbd> | 完整倉頡碼反查 |
| 速成五代 | <kbd>q</kbd> | 首尾倉頡碼反查 |

### 4. 添加模糊音支援

本方案預設**唔開啓**任何模糊音同懶音（嚴格區分 `n-/l-`、`ng-/∅-`、`gw-/g-`、`-n/-ng`、`-t/-k` 等）。如果想開啓模糊音，打開 `jyut6ping3.schema.yaml` 拉到 `speller/algebra:` 部分，刪走對應行前面嘅 `#` 號再重新部署即可。例如支援 `n-` 併入 `l-`：

```yaml
# 取消下行註釋，支援泥來合流： n- 併入 l- ，如「你」讀若「理」
- derive/^n(?!g)/l/
```

重新部署之後，打 `lei hou` 都可以出到「你好」嘞。

### 5. Emoji 輸入

撳 <kbd>Ctrl</kbd> + <kbd>`</kbd> 打開方案選單揀「有 Emoji」即可啓用（碼表見 [rime-emoji-cantonese](https://github.com/rime/rime-emoji-cantonese)）。如果想預設永久開啓，喺 `jyut6ping3.schema.yaml` 將 `emoji_cantonese_suggestion` 取消註釋 `reset: 1`：

```yaml
- name: emoji_cantonese_suggestion
  reset: 1
  states: [ 冇 Emoji, 有 Emoji ]
```

### 6. 聯想詞輸入

本方案內置基於粵語口語語料訓練嘅聯想詞庫（`predict-cantonese.db`），預設為**關閉**狀態（避免打完字後自動彈出候選面板）。可隨時撳 <kbd>Ctrl</kbd> + <kbd>`</kbd> 打開選單揀「開啓聯想詞」，或喺 `jyut6ping3.schema.yaml` 將 `prediction` 設為 `reset: 1` 永久預設開啓：

```yaml
- name: prediction
  states: [ 關閉聯想詞, 開啓聯想詞 ]
  reset: 1
```

### 7. 特殊符號輸入

打 <kbd>/</kbd> 加符號代碼即可輸入各類特殊符號，完整代碼表見：

- [`symbols.yaml`](https://github.com/rime/rime-prelude/blob/master/symbols.yaml)
- [`symbols_cantonese.yaml`](symbols_cantonese.yaml)（粵語及香港常用符號擴充）

---

## 字音及詞庫資料來源

上游詞庫位於 [`CanCLID/rime-cantonese-upstream`](https://github.com/CanCLID/rime-cantonese-upstream)，詳細收音原則與文獻來源請參閱本倉庫 [Wiki](https://github.com/rime/rime-cantonese/wiki)。

## 貢獻指南

歡迎任何形式嘅參與同修改建議！你可以直接[開 Issue 或 Pull Request](https://github.com/rime/rime-cantonese/issues)，亦歡迎加入 [Telegram 交流組](https://t.me/rime_cantonese)一齊討論。
