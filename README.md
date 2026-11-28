# 量子力學知識庫

透過研究與討論逐步建立對量子力學的理解。
第一階段：用 Markdown 收集知識點；之後再整合成好閱讀的形式（例如 HTML 網站）。

## 結構

```
notes/          每個主題一個 md 檔，編號代表建議閱讀順序
ROADMAP.md      學習路線與進度
QUESTIONS.md    討論中冒出的疑問（待解 / 已解）
GLOSSARY.md     名詞對照（中文 / English / 一句話解釋）
SOURCES.md      參考文獻總表（DOI、arXiv、授權）
scripts/        工具腳本（fetch_papers.py：下載免費全文到 papers/）
papers/         本地 PDF，不進 git（版權）
```

## 知識點筆記格式

每個 `notes/NN-主題.md` 建議包含：

- **一句話重點**：這個概念在說什麼
- **直覺**：不用數學怎麼理解
- **數學**：關鍵式子（用 `$...$` LaTeX，之後轉 HTML 可直接用 KaTeX/MathJax 渲染）
- **常見誤解**
- **與其他主題的關聯**：連到其他筆記
- **來源**：參考資料

## 資料來源原則

- 以同儕審查論文、科學期刊、權威教科書為主；新聞稿或科普文章只作為線索，引用時回溯到原始論文。
- 每條引用登記在 `SOURCES.md`，附 DOI 或 arXiv 編號；尚未確認的資訊標 ⚠️。
- 論文 PDF 只存在本地 `papers/`（執行 `python3 scripts/fetch_papers.py`），不 commit，因為 repo 公開而多數論文不可轉載。
- 有爭議的詮釋要註明是「詮釋」而不是實驗結論。
