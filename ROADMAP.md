# 學習路線

> 目前採「應用優先」：先從已確實實現的技術（量子通訊 → 量子計算）切入，遇到需要的基礎概念再回頭補。

## 基礎直覺（遇到再補）

- 🟨 基礎 01 光的偏振：從偏振片到單光子 → [notes/basics-01-polarization.md](notes/basics-01-polarization.md)

## 主線：量子通訊（依 Hajdušek & Van Meter《Quantum Communications》編排）

教科書：arXiv:2311.02367（CC BY-SA 4.0，免費），本地 `papers/HajdusekVanMeter2023.pdf`。每章讀完整理成一篇筆記；已有的筆記對應如下。

**Part I 量子力學基礎**
- 🟨 QC01 導論：從類比到數位、位元作為積木、量子時代的安全 → [notes/qc01-introduction.md](notes/qc01-introduction.md)
- ⬜ QC02 量子態：量子位元、么正操作、測量、多量子位元
- ⬜ QC03 純態與混合態：雜訊、密度矩陣、保真度
- ⬜ QC04 糾纏：CHSH 遊戲、貝爾態、SPDC、糾纏作為資源

**Part II 光學基礎**
- 🟨 QC05 同調光與單光子：雷射、單光子（部分見 [20a](notes/20a-quantum-communication-hardware.md)）
- 🟨 QC06 干涉：單光子干涉、量子位元干涉（部分見 [02 雙狹縫](notes/02-double-slit-experiment.md)）
- ⬜ QC07 波導：全反射、光纖

**Part III 量子通訊協定**
- ⬜ QC08 隱形傳態、不可複製定理與超光速（部分見 [20](notes/20-quantum-communication.md) §6）
- 🟨 QC09 BB84（見 [20](notes/20-quantum-communication.md) §2）
- ⬜ QC10 E91

**Part IV 量子中繼器基礎**
- ⬜ QC11 長距離通訊：色散、衰減、量子挑戰
- ⬜ QC12 量子中繼器：糾纏交換、純化、組網
- 🟨 QC13 物理層元件：貝爾態測量、靜態與飛行量子位元（部分見 [20a](notes/20a-quantum-communication-hardware.md)）

**Part V 量子中繼器系統**
- ⬜ QC14 再談糾纏：多體糾纏、時脈同步、分散式與盲量子計算
- ⬜ QC15 量子網際網路

輔助教材：Ekert 等《Introduction to Quantum Information Science》（qubit.guide）查理論；Vidick & Wehner TU Delft 講義深入密碼學安全性。實驗數字與紀錄仍依論文（見 [README](README.md)）。

---

## 原始總覽路線

狀態：⬜ 未開始 · 🟨 討論中 · ✅ 已整理

## 一、為什麼需要量子力學
- ⬜ 01 古典物理的危機：黑體輻射、光電效應、原子穩定性
- 🟨 02 雙狹縫實驗與它的變種 → [notes/02-double-slit-experiment.md](notes/02-double-slit-experiment.md)

## 二、核心框架
- ⬜ 03 量子態與波函數（機率振幅、Born 規則）
- ⬜ 04 疊加原理
- ⬜ 05 測量與坍縮
- ⬜ 06 可觀測量與算符（本徵值、本徵態）
- ⬜ 07 不確定性原理
- ⬜ 08 薛丁格方程式（時間演化）

## 三、典型系統
- ⬜ 09 無限位能井
- ⬜ 10 量子穿隧
- ⬜ 11 諧振子
- ⬜ 12 氫原子與原子軌域

## 四、更深的結構
- ⬜ 13 自旋與 Stern–Gerlach 實驗
- ⬜ 14 狄拉克符號與希爾伯特空間
- ⬜ 15 全同粒子：費米子、玻色子、包立不相容原理

## 五、量子的「怪」
- 🟨 16 糾纏 → [notes/16-entanglement.md](notes/16-entanglement.md)
- 🟨 17 EPR 悖論與貝爾不等式 → [notes/17-bell-inequality.md](notes/17-bell-inequality.md)
- ⬜ 18 退相干
- ⬜ 19 詮釋之爭：哥本哈根、多世界、隱變量、QBism…

## 六、延伸
- 🟨 20 量子通訊（QKD、隱形傳態、量子網路）→ [notes/20-quantum-communication.md](notes/20-quantum-communication.md)
  - 🟨 20a 量子通訊的物理零件 → [notes/20a-quantum-communication-hardware.md](notes/20a-quantum-communication-hardware.md)
- ⬜ 21 量子計算（量子位元、量子閘、演算法、現有硬體）
- ⬜ 22 量子場論是什麼（概念層次）
