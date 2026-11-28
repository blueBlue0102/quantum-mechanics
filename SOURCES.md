# 參考文獻總表

所有筆記引用的來源都登記在這裡。`scripts/fetch_papers.py` 會讀這張表，把有免費全文的論文下載到 `papers/`（該資料夾不進 git，只供本地閱讀）。

## 欄位說明

- **Key**：筆記中引用的標籤，如 `[Tonomura 1989]` 對應 `Tonomura1989`；也是下載檔名 `papers/<Key>.pdf`
- **DOI**：正式出版版本，`https://doi.org/<DOI>`
- **arXiv**：官方預印本，`https://arxiv.org/abs/<編號>`；有填才會自動下載
- **PDF**：沒有 arXiv 時，可填一個官方開放取用 PDF 的網址（出版商或作者機構）
- **授權**：全文授權。只有 CC BY 類才可重新散布；其餘僅供個人閱讀
- 驗證方式：DOI 透過 Crossref、arXiv 透過 arXiv 官方頁面比對（最後確認 2026-11-28）

## 文獻

<!-- refs:start -->
| Key | 文獻 | DOI | arXiv | PDF | 授權 | 備註 |
|---|---|---|---|---|---|---|
| Feynman1965 | Feynman, Leighton, Sands, *The Feynman Lectures on Physics* Vol. III Ch. 1 (1965) | | | | © Caltech，官方免費線上閱讀 | https://www.feynmanlectures.caltech.edu/III_01.html |
| Young1802 | T. Young, "The Bakerian Lecture: On the theory of light and colours," *Phil. Trans. R. Soc. Lond.* 92, 12–48 (1802) | 10.1098/rstl.1802.0004 | | | 公有領域（年代）；Royal Society 官網可免費閱讀，但擋自動下載 | 提出光的干涉原理 |
| Young1804 | T. Young, "The Bakerian Lecture: Experiments and calculations relative to physical optics," *Phil. Trans. R. Soc. Lond.* 94, 1–16 (1804)，1803-11-24 宣讀 | 10.1098/rstl.1804.0001 | | | 公有領域（年代）；Royal Society 官網可免費閱讀，但擋自動下載 | 用細卡片把一道光分成兩半，不是雙狹縫 |
| Young1807 | T. Young, *A Course of Lectures on Natural Philosophy and the Mechanical Arts* (London, 1807) | | | | 公有領域（年代） | 雙狹縫（兩個小孔或細縫）第一次出現在文字中；掃描本見 Internet Archive / Biodiversity Heritage Library |
| Mollon2002 | J. D. Mollon, "The origins of the concept of interference," *Phil. Trans. R. Soc. A* 360, 807–819 (2002) | 10.1098/rsta.2001.0968 | | | 出版商版權 | 科學史論文：楊氏干涉概念的起源 |
| Taylor1909 | G. I. Taylor, "Interference fringes with feeble light," *Proc. Camb. Phil. Soc.* 15, 114 (1909) | | | | 公有領域（年代） | 未找到可靠線上版本 |
| Jonsson1961 | C. Jönsson, "Elektroneninterferenzen an mehreren künstlich hergestellten Feinspalten," *Z. Phys.* 161, 454 (1961) | 10.1007/BF01342460 | | | 出版商版權 | 德文 |
| Grangier1986 | P. Grangier, G. Roger, A. Aspect, "Experimental evidence for a photon anticorrelation effect on a beam splitter," *Europhys. Lett.* 1, 173 (1986) | 10.1209/0295-5075/1/4/004 | | | 出版商版權 | |
| Merli1976 | P. G. Merli, G. F. Missiroli, G. Pozzi, "On the statistical aspect of electron interference phenomena," *Am. J. Phys.* 44, 306–307 (1976) | 10.1119/1.10184 | | | 出版商版權 | 低強度電子逐顆累積條紋（早於 Tonomura） |
| Tonomura1989 | A. Tonomura et al., "Demonstration of single-electron buildup of an interference pattern," *Am. J. Phys.* 57, 117 (1989) | 10.1119/1.16104 | | | 出版商版權 | |
| Scully1991 | M. O. Scully, B.-G. Englert, H. Walther, "Quantum optical tests of complementarity," *Nature* 351, 111 (1991) | 10.1038/351111a0 | | | 出版商版權 | |
| Englert1996 | B.-G. Englert, "Fringe visibility and which-way information: an inequality," *PRL* 77, 2154 (1996) | 10.1103/PhysRevLett.77.2154 | | | 出版商版權 | |
| Durr1998 | S. Dürr, T. Nonn, G. Rempe, "Origin of quantum-mechanical complementarity probed by a 'which-way' experiment in an atom interferometer," *Nature* 395, 33 (1998) | 10.1038/25653 | | | 出版商版權 | |
| Arndt1999 | M. Arndt et al., "Wave–particle duality of C60 molecules," *Nature* 401, 680 (1999) | 10.1038/44348 | | | 出版商版權 | |
| Kim2000 | Y.-H. Kim, R. Yu, S. P. Kulik, Y. Shih, M. O. Scully, "Delayed 'choice' quantum eraser," *PRL* 84, 1 (2000) | 10.1103/PhysRevLett.84.1 | quant-ph/9903047 | | arXiv 預設（不可轉載） | |
| Walborn2002 | S. P. Walborn et al., "Double-slit quantum eraser," *PRA* 65, 033818 (2002) | 10.1103/PhysRevA.65.033818 | quant-ph/0106078 | | arXiv 預設（不可轉載） | |
| Jacques2007 | V. Jacques et al., "Experimental realization of Wheeler's delayed-choice gedanken experiment," *Science* 315, 966 (2007) | 10.1126/science.1136303 | quant-ph/0610241 | | arXiv 預設（不可轉載） | |
| Sinha2010 | U. Sinha et al., "Ruling out multi-order interference in quantum mechanics," *Science* 329, 418 (2010) | 10.1126/science.1190545 | 0811.2068 | | arXiv 預設（不可轉載） | arXiv 為較早的相關預印本〈Testing Born's rule… with a triple slit experiment〉，作者與內容和 Science 版不完全相同 |
| Kocsis2011 | S. Kocsis et al., "Observing the average trajectories of single photons in a two-slit interferometer," *Science* 332, 1170 (2011) | 10.1126/science.1202218 | | | 出版商版權 | 評論：Coffey & Wyatt, arXiv:1109.4436 |
| Bach2013 | R. Bach, D. Pope, S.-H. Liou, H. Batelaan, "Controlled double-slit electron diffraction," *New J. Phys.* 15, 033018 (2013) | 10.1088/1367-2630/15/3/033018 | 1210.6243 | | 正式版 CC BY 3.0 ✅ | |
| Fein2019 | Y. Y. Fein et al., "Quantum superposition of molecules beyond 25 kDa," *Nature Physics* 15, 1242 (2019) | 10.1038/s41567-019-0663-9 | | | 出版商版權 | |
| Tirole2023 | R. Tirole et al., "Double-slit time diffraction at optical frequencies," *Nature Physics* 19, 999 (2023) | 10.1038/s41567-023-01993-w | 2206.04362 | | arXiv 版 CC BY 4.0 ✅ | |
| Fedoseev2025 | V. Fedoseev et al., "Coherent and incoherent light scattering by single-atom wave packets," *PRL* 135, 043601 (2025) | 10.1103/zwhd-1k2t | 2410.19671 | | arXiv 版 CC BY-NC-ND 4.0 | 後續預印本：Lin et al., arXiv:2507.19801 |
<!-- refs:end -->
