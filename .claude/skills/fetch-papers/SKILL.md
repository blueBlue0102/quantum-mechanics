---
name: fetch-papers
description: Register references in SOURCES.md and download their free full texts into papers/. Use when a note cites a new paper, when the user asks to download/update papers, or after editing SOURCES.md.
---

# fetch-papers

`SOURCES.md` 是所有參考文獻的唯一登記處；`papers/` 是本地閱讀用的 PDF 資料夾（已被 .gitignore 排除，**絕不 commit PDF**，repo 是公開的）。

## 新增文獻時

1. **驗證書目**（不要憑記憶填）：
   - DOI：`curl -s -A "qm-notes-fetcher/0.1" https://api.crossref.org/works/<DOI>`，核對標題、期刊、卷、頁、年份；`license` 欄位顯示授權。
   - arXiv：查 `http://export.arxiv.org/api/query?search_query=ti:"<標題片語>"`，找到後開 `https://arxiv.org/abs/<id>` 核對標題作者，頁面中的 license 連結即授權。
   - arXiv 版若與正式版標題/作者不同，在「備註」註明是相關預印本。
   - 每次 API 請求間隔約 3 秒（arXiv 要求；Crossref 太快會回 429）。
2. **加一列到 `SOURCES.md`** 的 `<!-- refs:start -->` 與 `<!-- refs:end -->` 之間，Key 格式 `作者姓氏+年份`（去掉變音符號，如 `Durr1998`）。
   - arXiv 欄有值 → 會自動下載。
   - 沒有 arXiv 但出版商有開放取用 PDF（授權為 CC BY 等）→ 填 PDF 欄。
   - 不要填非官方來源（課程網站、Scribd、ResearchGate 轉貼等）。
3. 筆記中用 `[作者 年份]` 引用，並在筆記的「來源」段落附完整書目。

## 收錄前的核對

依 `README.md` 的「資料來源原則」：

- C 級來源（新聞稿、科普、新聞）不得登記為依據；只能用來追查原始論文。B 級（News & Views、Viewpoints、回顧論文）可登記，備註標「評論」。
- 檢查有無評論、更正或撤稿：在 arXiv 與期刊網站搜尋 `Comment on "<標題>"`、`Reply`、`Erratum`，Crossref 紀錄中的 `relation`／`update-to` 欄位也可能列出更正；有則寫進「備註」。
- 只讀過摘要的，在筆記中註明。

## 下載

```bash
python3 scripts/fetch_papers.py            # 下載全部缺少的
python3 scripts/fetch_papers.py Kim2000    # 只下載指定 Key
python3 scripts/fetch_papers.py --force    # 重新下載
```

回報給使用者：下載了哪些、哪些只有 DOI（無免費全文）、哪些失敗與原因。
