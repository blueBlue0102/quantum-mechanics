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
scripts/        工具腳本（fetch_papers.py：下載免費全文；chsh_demo.py：CHSH 遊戲示範）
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

### 主張分級：什麼需要引用

| 主張類型 | 例子 | 要求 |
|---|---|---|
| 教科書層級的原理 | 波片怎麼轉偏振、分光鏡做什麼、光纖會衰減 | 不需逐條引用；有疑義時查標準教科書 |
| 具體實驗、數字、紀錄、「第一個」 | 「1002 km 光纖 QKD」「2010 年攻破商用系統」 | **必須**引用原始論文 |
| 有爭議或會被誤傳的說法 | 延遲選擇擦除器、QKD 是否值得部署 | 原始論文＋評論／後續研究，註明爭議 |

標準教科書（A 級，查原理用）：
- E. Hecht, *Optics*, 5th ed. (Pearson, 2017)：古典光學
- B. E. A. Saleh, M. C. Teich, *Fundamentals of Photonics*, 3rd ed. (Wiley, 2019)：光電元件、光纖、偵測器
- M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, 10th anniversary ed. (Cambridge, 2010)：量子資訊
- R. P. Feynman et al., *The Feynman Lectures on Physics*, Vol. III（Caltech 官方免費線上版）：量子力學入門

### 來源分級

| 等級 | 類型 | 用途 |
|---|---|---|
| A | 同儕審查的原始論文（期刊正式版或其 arXiv 版） | 實驗結果的唯一依據 |
| A | 權威教科書（如 Feynman Lectures） | 標準理論與概念 |
| B | 領域專家寫的評論與導讀（Nature *News & Views*、APS *Physics* Viewpoints、Rev. Mod. Phys. 等回顧論文） | 幫助理解、確認學界共識，但實驗細節仍回原始論文 |
| C | 大學／研究機構新聞稿、科普文章、新聞報導 | **只當線索**，用來找到原始論文，不作為任何說法的依據 |

### 核對清單（每引用一個實驗都要做）

1. **追到原始論文**：新聞標題常與論文標題完全不同，用作者、機構、日期回查，並以 Crossref / arXiv 核對書目。
2. **對照論文實際做了什麼**：寫的是論文中的裝置與數據，不是科普的描述（例：延遲選擇擦除器的原始數據沒有條紋，需事後分組）。
3. **檢查後續評論與更正**：查 Comment、Reply、Erratum 及重要的後續實驗；有爭議就在筆記中註明（例：Kocsis 2011、Sinha 2010）。
4. **「第一個」的說法要附條件**：寫明在什麼定義下是第一（真實狹縫或雙稜鏡、單粒子或粒子束……）。
5. **分清思想實驗與真實實驗**：若某個經典場景只被「替代版」實現過（換了粒子種類或路徑標記方式），要寫清楚。
6. **標示是否讀過全文**：只看過摘要的，在筆記中註明。

### 其他

- 每條引用登記在 `SOURCES.md`，附 DOI 或 arXiv 編號；尚未確認的資訊標 ⚠️。
- 論文 PDF 只存在本地 `papers/`（執行 `python3 scripts/fetch_papers.py`），不 commit，因為 repo 公開而多數論文不可轉載。
- 有爭議的詮釋要註明是「詮釋」而不是實驗結論。
