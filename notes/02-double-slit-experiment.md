# 02 雙狹縫實驗與它的變種

> 狀態：🟨 討論中

## 一句話重點

一次只送**一個**粒子穿過兩條狹縫，每個粒子在屏幕上只留下**一個點**；但累積成千上萬個點之後，會排出**干涉條紋**。只要有任何方法（原則上）能知道粒子走哪一條縫，條紋就消失。

費曼稱它「包含了量子力學唯一的謎」 [Feynman 1965]。

---

## 0. 歷史釐清：「楊氏雙狹縫實驗」到底是哪個實驗？

科普文說的「雙狹縫實驗」其實混合了**三件不同的事**，沒有單一一篇「原始論文」同時涵蓋它們：

### (a) 楊格本人的實驗（1801–1807，古典光學）

- 證明的是**光是波**（干涉），**和量子力學無關**。那時還沒有光子的概念。
- **1802**：楊格在皇家學會的講座中提出光的「干涉原理」 [Young 1802]。
- **1803 年宣讀、1804 年刊出**：他用一張很薄的卡片，把一道陽光分成從兩側經過的兩半，看到干涉條紋。這是真正發表在期刊上的實驗，但**不是兩條縫** [Young 1804]。
- **1807**：「兩個小孔或細縫」的版本第一次出現在文字中，是在他的講義書 [Young 1807] 裡，不是期刊論文。
- ⚠️ 常見說法「楊格 1801 年做了雙狹縫實驗」缺乏直接文獻證據。科學史學者對他是否真的照書上描述做過雙狹縫有不同看法，可確定的是雙孔／雙縫描述最早見於 1807 年的講義 [Mollon 2002]。

### (b) 「一次一個粒子」的量子版本（思想實驗）

- 科普文說的「電子一個一個射過去」「偷看就沒有條紋」，主要來自**費曼的教科書** [Feynman 1965]。它是**思想實驗**：費曼在書中明說這個實驗「從來沒有照這個方式做過」，因為儀器得做到不切實際的小。
- 「觀察哪條縫就沒條紋」這段，很長時間都只是思想實驗，後來才由第 3 節的各種實驗分別實現。

### (c) 真正做出來的量子版本（分散在多篇論文）

| 年份 | 做了什麼 | 來源 |
|---|---|---|
| 1909 | 極弱的光拍出干涉條紋（但不足以證明是單光子） | [Taylor 1909] |
| 1961 | 第一次用真實的人造狹縫做電子雙縫干涉（電子束，不是一次一個） | [Jönsson 1961] |
| 1976 | 低強度電子逐顆累積出條紋（用電子雙稜鏡） | [Merli 1976] |
| 1986 | 真正的單光子源：證明不分身，又能干涉 | [Grangier 1986] |
| 1989 | 單電子累積成條紋的經典影像（電子雙稜鏡） | [Tonomura 1989] |
| 2013 | 真實雙縫加上可控制的遮罩，完整實現費曼的思想實驗 | [Bach 2013] |

- 2002 年《Physics World》讀者票選「最美的物理實驗」，第一名是「**電子**的雙狹縫干涉」，楊格的光學雙縫也進了前十。票選者指的是這個概念，而不是某一篇特定論文。

**結論**：當有人說「楊氏雙狹縫實驗證明了量子的奇怪」，比較精確的說法應該是：「楊格的實驗證明光會干涉（古典）；量子版的單粒子雙縫最早是費曼的思想實驗，後來由 1970–2010 年代的多個實驗分別實現。」

---

## 1. 基本版：先搞清楚「怪」在哪

三種情境對比：

| 送進去的東西 | 屏幕上看到 |
|---|---|
| 子彈（古典粒子） | 兩條縫後各一堆，總和 = 單縫 A + 單縫 B |
| 水波（古典波） | 干涉條紋（波峰疊波峰變強、波峰疊波谷抵消） |
| 電子／光子，**一次一個** | 每次一個點（像粒子），累積起來是干涉條紋（像波） |

**怪的地方**：

- 一次只有一個粒子在裝置裡，所以條紋**不是**「粒子之間互相干擾」造成的。
- 某些位置是「暗紋」：只開一條縫時粒子會落在那裡，**兩條縫都打開反而不會去**。多開一條路，反而讓某些地方變得到不了。用「粒子走了其中一條」無法解釋這件事。
- 量子力學的描述：每條路徑有一個「機率振幅」（可正可負，嚴格說是複數），**先把振幅相加，再平方得到機率**。振幅可以互相抵消，機率不行。這就是 Born 規則。

### 實驗證據：一顆一顆累積

- **Taylor 1909**：用極微弱的光拍干涉條紋，曝光數個月仍得到條紋 [Taylor 1909]。⚠️ 但微弱的古典光不等於「單光子」，這個實驗本身還不能證明光是一個一個的。
- **Grangier, Roger, Aspect 1986**：用真正的單光子源，先證明光子在分光鏡上「不會分身」（兩邊探測器不會同時響，像粒子），再用同一種光子做出干涉（像波）。這是光的「單粒子雙縫」比較嚴格的版本 [Grangier 1986]。（怎麼確定只有一顆光子、實驗數據，見 [基礎 01 偏振](basics-01-polarization.md) §3「怎麼確定一次只有一顆光子？」）
- **Jönsson 1961**：第一次用真正的人造微小狹縫做電子雙縫干涉 [Jönsson 1961]。
- **Tonomura 等 1989（日立）**：一次一個電子，拍下條紋從 10、100、3000、20000、70000 個電子逐步浮現的過程 [Tonomura 1989]。這是最常被引用的「單電子累積」影像。（註：他們用「電子雙稜鏡」而不是實體雙縫，物理上等價。更早有 Merli 等人 1976 年的實驗。）
- **Bach 等 2013**：用可移動遮罩分別控制每條縫的開關，完整實現了費曼教科書中的思想實驗：單縫、雙縫、逐顆電子記錄 [Bach 2013]。

---

## 2. 變種 A：越來越大的東西也會干涉

| 年份 | 粒子 | 質量 | 來源 |
|---|---|---|---|
| 1999 | C60 富勒烯（足球烯，60 個碳原子） | 720 u | [Arndt 1999] |
| 2019 | 寡聚卟啉分子，約 2000 個原子 | > 25,000 u | [Fein 2019] |

- 實驗用的是「光柵」（很多條縫）或 Talbot–Lau 干涉儀，原理和雙縫一樣。
- **意義**：量子行為沒有明確的「尺寸上限」。有些理論（自發坍縮模型）預測東西夠重就會自動失去疊加，這類實驗正在逐步壓縮那些理論的空間 [Fein 2019]。
- 那為什麼日常物體看不到干涉？主因是**退相干**：大物體不斷和環境（空氣分子、熱輻射）交換資訊，等於一直被「偷看」路徑（見第 3 節）。C60 實驗中，分子加熱到夠高溫時放出的熱光子會帶走路徑資訊，條紋就會變淡。

---

## 3. 變種 B：「偷看」路徑，條紋就消失（互補性）

- 在縫邊放探測器確認粒子走哪條縫 → 條紋消失，變成兩堆。
- **常見誤解 1**：「是因為觀測者的意識」。❌ 不需要人看，只要路徑資訊被**記錄在任何物理系統裡**（原則上可讀出）就夠了。
- **常見誤解 2**：「是因為測量時撞了粒子一下，把它撞歪了」。這是海森堡和玻爾早期的解釋，但不是根本原因：
  - **Dürr, Nonn, Rempe 1998**：用原子干涉儀，把路徑資訊記錄在原子自己的內部狀態上。這種標記幾乎不給原子動量衝擊，衝擊小到不足以抹掉條紋，但條紋還是消失了 [Dürr 1998]。這是 Scully、Englert、Walther 1991 年提案的實現 [Scully 1991]。
  - 真正的原因是**糾纏**：粒子的「路徑」和「標記器的狀態」綁在一起後，兩條路徑的振幅就不能再互相抵消／加強。
- **不是全有或全無**：Englert 1996 推導出 $D^2 + V^2 \le 1$ [Englert 1996]
  - $D$ = 能多確定地分辨路徑（0 到 1）
  - $V$ = 條紋清晰度（0 到 1）
  - 知道越多路徑，條紋越淡；兩者此消彼長。
- **2025 MIT 實驗**：用兩顆單一原子當作「狹縫」，讓光子散射。原子被困得越鬆（位置越模糊），光子越容易留下「撞了哪顆原子」的痕跡，干涉就越弱。這是愛因斯坦與玻爾 1927 年爭論的「會彈動的狹縫」思想實驗的乾淨版本，結果站在玻爾這邊 [Fedoseev 2025]。

---

## 4. 變種 C：量子擦除器（Quantum Eraser）

- 想法：先做路徑標記（條紋消失），再把標記資訊**「擦掉」**，條紋能回來嗎？能。
- **Walborn 等 2002**：用糾纏光子對。一顆光子穿過真的雙縫，縫前放波片，用偏振標記路徑；再測量另一顆夥伴光子的偏振，擦除路徑資訊，干涉重新出現 [Walborn 2002]。
- **延遲選擇量子擦除器（Kim 等 2000）**：「擦或不擦」由夥伴光子決定，而且決定發生在訊號光子**已經打到屏幕之後**（約 8 ns）[Kim 2000]。

### ⚠️ 最重要的誤解：這不是「未來改變過去」

- 單看訊號光子在屏幕上的**全部**落點，**永遠沒有條紋**，只是一團。不論之後擦不擦都一樣。
- 條紋只會在你**事後**拿夥伴光子的結果把落點「分組」之後才浮現：某一組出現條紋，另一組出現互補的「反條紋」，兩組相加剛好抵消成一團。
- 所以沒有資訊被送回過去，也不能用它來傳訊。它展示的是**糾纏的相關性**，不是逆時因果。

---

## 5. 變種 D：惠勒延遲選擇（Wheeler's Delayed Choice）

- 惠勒的問題：如果等光子「已經進入裝置」之後，才決定要測「波」（看干涉）還是「粒子」（看路徑），光子要怎麼「事先知道」自己該表現成哪一種？
- **Jacques 等 2007**：用單光子和量子亂數產生器，在光子進入干涉儀**之後**才隨機決定是否放上第二片分光鏡。這個選擇和光子入射在相對論意義上「類空分離」，不可能有訊號往返 [Jacques 2007]。
- **結果**：完全符合量子力學預測，選了什麼就看到什麼。
- **教訓**：問題出在「光子在途中『是』波或『是』粒子」這種想法本身。量子力學只對**整個實驗安排**給出預測，不需要光子在途中有一個確定的身分。

---

## 6. 變種 E：「平均軌跡」（弱測量）

- **Kocsis 等 2011**：用「弱測量」技術，輕輕碰觸光子、幾乎不擾動它，統計重建出光子穿過雙縫後的**平均**軌跡 [Kocsis 2011]。
- 重建出的軌跡形狀和玻姆力學（一種「粒子永遠有確定位置」的詮釋）預測的軌跡相似。
- ⚠️ 注意：這是大量光子的**統計平均**，不是追蹤單一光子的路徑。它並沒有證明玻姆詮釋，也沒有打破互補性。後續有關於數據處理的評論與爭議。

---

## 7. 變種 F：用三條縫檢驗 Born 規則

- 如果「機率 = 振幅的平方」嚴格成立，那麼三條縫的干涉圖樣可以完全由各種「兩兩組合」算出來，不會有額外的「三階干涉項」。
- **Sinha 等 2010**：用光子做三縫實驗，三階干涉項被限制在兩縫干涉的 1% 以下。Born 規則在這個精度內成立 [Sinha 2010]。
- 後續研究指出：真實狹縫中，光會走一些「繞彎的路徑」，所以三階項其實不會完全是零，只是極小。這是實驗修正，不是量子力學出錯。

---

## 8. 變種 G：時間上的雙狹縫

- **Tirole 等 2023**：不是在空間上開兩條縫，而是讓一面鏡子在時間上「閃兩下」（兩次極短的反射率上升）。反射光的**頻率**分佈出現干涉條紋 [Tirole 2023]。
- 空間雙縫 ↔ 角度上的條紋；時間雙縫 ↔ 頻率上的條紋。
- 這主要是波動光學的實驗，展示「時間」和「空間」在波的數學裡是對稱的。它不是專門檢驗量子怪異性的實驗，但常被誤報成「量子時間旅行」之類的標題。

---

## 常見誤解總整理

1. ❌「觀察者的意識讓波函數坍縮」→ 只需要路徑資訊被物理系統記錄。
2. ❌「測量時撞歪了粒子」→ 不需要動量衝擊也會消失（Dürr 1998）；根本原因是糾纏。
3. ❌「延遲選擇擦除器證明未來能改變過去」→ 原始數據永遠沒有條紋，必須事後分組。
4. ❌「粒子同時是波又是粒子」或「粒子會在波和粒子之間切換」→ 比較準確的說法是：它是量子物體，「波」和「粒子」只是不同實驗安排下看到的兩種側面。
5. ❌「條紋是很多粒子互相干擾」→ 一次一個也有條紋。

## 與其他主題的關聯

- → 03 量子態與波函數（振幅是什麼）
- → 04 疊加原理
- → 05 測量與坍縮
- → 16 糾纏（路徑標記本質上是糾纏）
- → 18 退相干（為什麼大物體看不到干涉）
- → 19 詮釋之爭（延遲選擇、玻姆軌跡）
- → 20 量子計算（干涉是量子演算法的核心機制：讓錯誤答案的振幅互相抵消）

---

## 來源

- **[Feynman 1965]** R. P. Feynman, R. B. Leighton, M. Sands, *The Feynman Lectures on Physics*, Vol. III, Ch. 1 "Quantum Behavior" (Addison-Wesley, 1965). 線上免費版：https://www.feynmanlectures.caltech.edu/III_01.html
- **[Young 1802]** T. Young, "The Bakerian Lecture: On the theory of light and colours," *Phil. Trans. R. Soc. Lond.* **92**, 12–48 (1802). doi:10.1098/rstl.1802.0004
- **[Young 1804]** T. Young, "The Bakerian Lecture: Experiments and calculations relative to physical optics," *Phil. Trans. R. Soc. Lond.* **94**, 1–16 (1804). doi:10.1098/rstl.1804.0001
- **[Young 1807]** T. Young, *A Course of Lectures on Natural Philosophy and the Mechanical Arts* (London, 1807).
- **[Mollon 2002]** J. D. Mollon, "The origins of the concept of interference," *Phil. Trans. R. Soc. A* **360**, 807–819 (2002). doi:10.1098/rsta.2001.0968
- **[Taylor 1909]** G. I. Taylor, "Interference fringes with feeble light," *Proc. Camb. Phil. Soc.* **15**, 114 (1909).
- **[Jönsson 1961]** C. Jönsson, "Elektroneninterferenzen an mehreren künstlich hergestellten Feinspalten," *Z. Phys.* **161**, 454–474 (1961). doi:10.1007/BF01342460
- **[Merli 1976]** P. G. Merli, G. F. Missiroli, G. Pozzi, "On the statistical aspect of electron interference phenomena," *Am. J. Phys.* **44**, 306–307 (1976). doi:10.1119/1.10184
- **[Grangier 1986]** P. Grangier, G. Roger, A. Aspect, "Experimental evidence for a photon anticorrelation effect on a beam splitter: a new light on single-photon interferences," *Europhys. Lett.* **1**, 173–179 (1986). doi:10.1209/0295-5075/1/4/004
- **[Tonomura 1989]** A. Tonomura, J. Endo, T. Matsuda, T. Kawasaki, H. Ezawa, "Demonstration of single-electron buildup of an interference pattern," *Am. J. Phys.* **57**, 117 (1989). doi:10.1119/1.16104
- **[Scully 1991]** M. O. Scully, B.-G. Englert, H. Walther, "Quantum optical tests of complementarity," *Nature* **351**, 111–116 (1991). doi:10.1038/351111a0
- **[Englert 1996]** B.-G. Englert, "Fringe visibility and which-way information: an inequality," *Phys. Rev. Lett.* **77**, 2154 (1996). doi:10.1103/PhysRevLett.77.2154
- **[Dürr 1998]** S. Dürr, T. Nonn, G. Rempe, "Origin of quantum-mechanical complementarity probed by a 'which-way' experiment in an atom interferometer," *Nature* **395**, 33–37 (1998). doi:10.1038/25653
- **[Arndt 1999]** M. Arndt, O. Nairz, J. Vos-Andreae, C. Keller, G. van der Zouw, A. Zeilinger, "Wave–particle duality of C60 molecules," *Nature* **401**, 680–682 (1999). doi:10.1038/44348
- **[Kim 2000]** Y.-H. Kim, R. Yu, S. P. Kulik, Y. Shih, M. O. Scully, "Delayed 'choice' quantum eraser," *Phys. Rev. Lett.* **84**, 1 (2000). doi:10.1103/PhysRevLett.84.1 · arXiv:quant-ph/9903047
- **[Walborn 2002]** S. P. Walborn, M. O. Terra Cunha, S. Pádua, C. H. Monken, "Double-slit quantum eraser," *Phys. Rev. A* **65**, 033818 (2002). doi:10.1103/PhysRevA.65.033818 · arXiv:quant-ph/0106078
- **[Jacques 2007]** V. Jacques et al., "Experimental realization of Wheeler's delayed-choice gedanken experiment," *Science* **315**, 966 (2007). doi:10.1126/science.1136303 · arXiv:quant-ph/0610241
- **[Sinha 2010]** U. Sinha, C. Couteau, T. Jennewein, R. Laflamme, G. Weihs, "Ruling out multi-order interference in quantum mechanics," *Science* **329**, 418–421 (2010). doi:10.1126/science.1190545
- **[Kocsis 2011]** S. Kocsis et al., "Observing the average trajectories of single photons in a two-slit interferometer," *Science* **332**, 1170 (2011). doi:10.1126/science.1202218
- **[Bach 2013]** R. Bach, D. Pope, S.-H. Liou, H. Batelaan, "Controlled double-slit electron diffraction," *New J. Phys.* **15**, 033018 (2013). doi:10.1088/1367-2630/15/3/033018 · arXiv:1210.6243
- **[Fein 2019]** Y. Y. Fein et al., "Quantum superposition of molecules beyond 25 kDa," *Nature Physics* **15**, 1242–1245 (2019). doi:10.1038/s41567-019-0663-9
- **[Tirole 2023]** R. Tirole et al., "Double-slit time diffraction at optical frequencies," *Nature Physics* **19**, 999–1002 (2023). doi:10.1038/s41567-023-01993-w · arXiv:2206.04362
- **[Fedoseev 2025]** V. Fedoseev, H. Lin, Y.-K. Lu, Y. K. Lee, J. Lyu, W. Ketterle, "Coherent and incoherent light scattering by single-atom wave packets," *Phys. Rev. Lett.* **135**, 043601 (2025). doi:10.1103/zwhd-1k2t · arXiv:2410.19671

> 驗證狀態：書目已透過 Crossref / arXiv 官方紀錄核對（2026-11-28），完整連結與授權見 [SOURCES.md](../SOURCES.md)。內文描述根據摘要與二手整理，尚未逐篇讀全文。
