# 17 貝爾不等式

> 狀態：🟨 討論中　·　教科書對應：Hajdušek & Van Meter Ch. 4 §17「CHSH Game」（QC04）

## 一句話重點

貝爾不等式是一條**任何「事先寫好答案、且影響不超光速」的理論都必須遵守的統計上限**。量子力學預測糾纏粒子會**超過**這個上限，實驗也一再觀察到超過。所以大自然不是用「事先寫好答案」的方式運作的。

---

## 1. 問題的起點：EPR 1935

- 愛因斯坦、Podolsky、Rosen 主張：糾纏的兩顆粒子，量一顆就能確定另一顆的結果，所以結果一定**事先就存在**。量子力學只給機率，代表它「不完備」，背後應該有更深的**隱變量** [EPR 1935]。
- 這在當時被視為哲學爭論，似乎無法用實驗分辨。
- **貝爾 1964** 的突破：證明「事先寫好答案」＋「區域性（不超光速）」這兩個假設，會導出一條**可測量的不等式**；而量子力學預測它會被違反。哲學問題從此變成實驗問題 [Bell 1964]。

---

## 2. 用遊戲理解：CHSH 遊戲

實驗上最常用的是 Clauser、Horne、Shimony、Holt 的版本 [CHSH 1969]。用「遊戲」講最清楚：

### 規則

- Alice 和 Bob 分處兩地，**遊戲開始後不能溝通**（開始前可以事先商量策略）。
- 裁判隨機給 Alice 一個位元 $x$、給 Bob 一個位元 $y$（各為 0 或 1）。
- 兩人各回答一個位元 $a$、$b$。
- **獲勝條件**：
  - 當 $x = y = 1$ 時，兩人的答案必須**不同**；
  - 其他三種情況（00、01、10），答案必須**相同**。

  數學上寫成 $a \oplus b = x \cdot y$。

### 古典策略最多贏 75%

- 簡單策略：兩人永遠都回答 0，四種情況贏三種 → **75%**。
- **證明不可能更好**：任何事先寫好的策略，都等於 Alice 有一張表 $(a_0, a_1)$（收到 $x=0$ 或 $1$ 時答什麼），Bob 也有一張 $(b_0, b_1)$。想全贏需要同時滿足：

  | 情況 | 需要 |
  |---|---|
  | $x=0, y=0$ | $a_0 = b_0$ |
  | $x=0, y=1$ | $a_0 = b_1$ |
  | $x=1, y=0$ | $a_1 = b_0$ |
  | $x=1, y=1$ | $a_1 \ne b_1$ |

  前三條串起來：$a_1 = b_0 = a_0 = b_1$，與第四條矛盾。所以**四條最多只能同時滿足三條**，最多 75%。
- 就算兩人事先共享隨機數（例如擲同一枚硬幣決定用哪張表），也只是在多張表之間隨機切換，平均仍然 ≤ 75%。
- **「≤ 75%」就是 CHSH 形式的貝爾不等式。**

### 量子策略可以贏約 85.4%

- 兩人事先共享一對**偏振糾纏光子**，各拿一顆。
- 收到題目後，依題目選偏振片的角度去測量，用測到的結果當答案：
  - Alice：$x=0$ → 0°；$x=1$ → 45°
  - Bob：$y=0$ → 22.5°；$y=1$ → −22.5°
- 這種糾纏光子對的性質：兩邊結果**相同**的機率是 $\cos^2(\text{兩人角度差})$。
  - 前三種情況，角度差都是 22.5° → 相同機率 $\cos^2 22.5° \approx 85.4\%$ ✓（需要相同）
  - $x=y=1$ 時，角度差 67.5° → 相同機率 $\approx 14.6\%$，也就是**不同**機率 $\approx 85.4\%$ ✓（需要不同）
- 四種情況都約 85.4% 會贏 → **超過 75% 的古典上限**。
- 85.4%（$\cos^2(\pi/8)$）也是量子力學能達到的上限，稱為 **Tsirelson 上限** [Tsirelson 1980]。

---

## 3. 違反了什麼？「區域實在論」

古典上限依賴兩個假設：

1. **實在性**：每顆粒子事先就帶著「每一種可能測量的答案」（那張表）。
2. **區域性**：Alice 這邊選什麼角度，不會瞬間影響 Bob 那邊的結果（影響不超光速）。

實驗超過 75%，代表這兩個假設**至少有一個**不成立。

- ❗ 它**沒有**排除所有隱變量理論。像玻姆力學這種**非區域**的隱變量理論，仍與實驗相容。
- ❗ 它**也不代表可以超光速傳訊**：
  - Alice 單看自己的結果，永遠是隨機 50/50，不受 Bob 選什麼角度影響。
  - 相關性只有在**事後把兩邊的紀錄拿來比對**時才看得到，而比對需要一般（光速以下）的通訊。
  - 這和延遲選擇擦除器「要事後分組才看到條紋」是同一件事（見 [02 雙狹縫](02-double-slit-experiment.md) §4）。

---

## 4. 實驗史：一步步堵住漏洞

真實實驗不完美，留下讓區域實在論「鑽」的漏洞：

| 漏洞 | 意思 | 怎麼堵 |
|---|---|---|
| **區域性漏洞** | 兩邊距離太近或選角度太慢，說不定有訊號偷偷跑過去 | 把兩站拉遠，並在光子飛行途中用快速亂數選角度 |
| **偵測漏洞** | 偵測器效率低，只量到一部分光子；如果「被量到的」恰好是偏差樣本呢？ | 高效率偵測器（如超導偵測器） |
| 自由選擇漏洞 | 角度選擇本身是否真的隨機、獨立於粒子？ | 用量子亂數，甚至用遙遠星光決定設定；原則上無法完全排除 |

| 年份 | 實驗 | 意義 | 來源 |
|---|---|---|---|
| 1972 | Freedman & Clauser | 第一個貝爾測試，結果違反不等式 | [Freedman & Clauser 1972] |
| 1982 | Aspect 等 | 光子飛行途中快速切換測量設定，處理區域性漏洞 | [Aspect 1982] |
| 1998 | Weihs 等 | 「嚴格愛因斯坦區域性條件」下的違反 | [Weihs 1998] |
| 2015 | Hensen 等（電子自旋，相距 1.3 km）、Giustina 等、Shalm 等（光子） | **同時**堵住區域性與偵測漏洞：「無漏洞」貝爾測試 | [Hensen 2015; Giustina 2015; Shalm 2015] |
| 2022 | 諾貝爾物理獎：Aspect、Clauser、Zeilinger | 「以糾纏光子實驗確立貝爾不等式的違反，並開創量子資訊科學」 | [Nobel 2022] |

---

## 5. 為什麼對量子通訊重要？

- **E91**：用 CHSH 分數檢查糾纏是否完好。分數接近 85.4%，代表沒有第三者介入；分數掉下來，代表有人動過手腳 [Ekert 1991]。
- **裝置無關 QKD**：連設備都不必信任，只要實驗觀測到違反貝爾不等式，就能保證金鑰安全 [Nadlinger 2022; Zhang 2022]。
- **量子亂數**：觀測到貝爾違反，就證明結果不可能是事先寫好的，也就是真隨機。
- 見 [20 量子通訊](20-quantum-communication.md) §2、§4。

---

## 常見誤解

1. ❌「貝爾測試證明了超光速」→ 不能傳訊；單邊結果永遠隨機。
2. ❌「貝爾測試證明沒有隱變量」→ 只排除**區域**隱變量。
3. ❌「量子相關性可以任意強」→ 最多 85.4%（Tsirelson 上限）。
4. ❌「這只是理論爭論」→ 從 1972 年起就是實驗問題，2015 年做到無漏洞。

## 與其他主題的關聯

- ← 16 糾纏
- → QC04（書中的 CHSH 遊戲）
- → 19 詮釋之爭（放棄區域性還是實在性？）
- → [20 量子通訊](20-quantum-communication.md)（E91、DI-QKD）

---

## 來源

- **[EPR 1935]** A. Einstein, B. Podolsky, N. Rosen, "Can quantum-mechanical description of physical reality be considered complete?," *Phys. Rev.* **47**, 777 (1935). doi:10.1103/PhysRev.47.777
- **[Bell 1964]** J. S. Bell, "On the Einstein Podolsky Rosen paradox," *Physics Physique Fizika* **1**, 195 (1964). doi:10.1103/PhysicsPhysiqueFizika.1.195
- **[CHSH 1969]** J. F. Clauser, M. A. Horne, A. Shimony, R. A. Holt, "Proposed experiment to test local hidden-variable theories," *Phys. Rev. Lett.* **23**, 880 (1969). doi:10.1103/PhysRevLett.23.880
- **[Freedman & Clauser 1972]** S. J. Freedman, J. F. Clauser, "Experimental test of local hidden-variable theories," *Phys. Rev. Lett.* **28**, 938 (1972). doi:10.1103/PhysRevLett.28.938
- **[Tsirelson 1980]** B. S. Cirel'son, "Quantum generalizations of Bell's inequality," *Lett. Math. Phys.* **4**, 93 (1980). doi:10.1007/BF00417500
- **[Aspect 1982]** A. Aspect, J. Dalibard, G. Roger, "Experimental test of Bell's inequalities using time-varying analyzers," *Phys. Rev. Lett.* **49**, 1804 (1982). doi:10.1103/PhysRevLett.49.1804
- **[Weihs 1998]** G. Weihs, T. Jennewein, C. Simon, H. Weinfurter, A. Zeilinger, "Violation of Bell's inequality under strict Einstein locality conditions," *Phys. Rev. Lett.* **81**, 5039 (1998). doi:10.1103/PhysRevLett.81.5039
- 沿用 [SOURCES.md](../SOURCES.md)：Hensen2015、Giustina2015、Shalm2015、Nobel2022、Ekert1991、Nadlinger2022、Zhang2022。
- CHSH 遊戲的推導與 cos² 相關性屬教科書層級（見 Nielsen & Chuang；Hajdušek & Van Meter Ch. 4）。
