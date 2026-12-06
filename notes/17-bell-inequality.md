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
| 1967 | Kocher & Commins | 第一次觀測到糾纏光子對：鈣原子兩階段串級放出綠光、紫光兩顆光子，在原子相反兩側偵測偏振相關；還不是貝爾測試（只量了兩人角度相同、垂直的情況） | [Kocher & Commins 1967; Kocher 2024] |
| 1972 | Freedman & Clauser | 第一個貝爾測試，結果違反不等式 | [Freedman & Clauser 1972] |
| 1982 | Aspect 等 | 光子飛行途中快速切換測量設定，處理區域性漏洞 | [Aspect 1982] |
| 1998 | Weihs 等 | 「嚴格愛因斯坦區域性條件」下的違反 | [Weihs 1998] |
| 2015 | Hensen 等（電子自旋，相距 1.3 km）、Giustina 等、Shalm 等（光子） | **同時**堵住區域性與偵測漏洞：「無漏洞」貝爾測試 | [Hensen 2015; Giustina 2015; Shalm 2015] |
| 2022 | 諾貝爾物理獎：Aspect、Clauser、Zeilinger | 「以糾纏光子實驗確立貝爾不等式的違反，並開創量子資訊科學」 | [Nobel 2022] |

---

## 4.5 實驗上實際怎麼做（以光子實驗為例）

### 裝置：每一站其實就是「亂數＋可快速轉的偏振片＋兩個偵測器」

```
           Alice 站                     光源                      Bob 站
[亂數產生器]→[快速偏振旋轉器]        ← 光子 ←  [雷射＋晶體]  → 光子 →        [快速偏振旋轉器]←[亂數產生器]
                    ↓                         產生糾纏光子對                    ↓
             [偏振分光鏡]                                                [偏振分光鏡]
             ↙         ↘                                                ↙         ↘
       偵測器「0」  偵測器「1」                                     偵測器「0」  偵測器「1」
             └──── 紀錄：時間、題目、答案 ────┘                    └──── 紀錄：時間、題目、答案 ────┘
```

- **題目**：每一輪由亂數產生器隨機產生 0 或 1，就是遊戲裡裁判出的題。
- **選角度**：電光調變器在幾奈秒內「轉動」測量角度，等於瞬間換一片不同角度的偏振片。
- **答案**：光子被偏振分光鏡導向哪個偵測器，就是這一輪的答案 0 或 1。
- 每一站把「時間戳、題目、答案」寫進自己的硬碟，**實驗進行中兩站完全不通訊**。

### 流程

1. 重複非常多輪（光子實驗可達數百萬輪以上）。
2. 實驗**結束後**，把兩站的紀錄拿到一起，用時間戳配對「同一對光子」。
3. 依兩人收到的題目分成四組（00、01、10、11），各自計算贏的比例。
4. 合起來算總勝率，看有沒有超過 75%。

示意（**虛構數字**，只示範怎麼計算）：

| 題目組合 | 規則 | 輪數 | 贏的輪數 |
|---|---|---|---|
| 0, 0 | 要相同 | 1000 | 853 |
| 0, 1 | 要相同 | 1000 | 854 |
| 1, 0 | 要相同 | 1000 | 852 |
| 1, 1 | 要不同 | 1000 | 855 |
| **合計** | | 4000 | 3414 → **約 85.4%**（超過 75%） |

### 論文裡常見的「S 值」

論文通常不報勝率，而是報 **CHSH 的 S 值**。兩者可以直接換算：

| S 值 | 對應勝率 | 意義 |
|---|---|---|
| 2 | 75% | 古典上限（$S \le 2$ 就是貝爾不等式） |
| 2.37 | 約 79.6% | 墨子號 1203 km 糾纏分發 [Yin 2017] |
| 2.42 | 約 80.3% | Hensen 2015 無漏洞測試 |
| 2.83 | 約 85.4% | 量子上限（Tsirelson） |

（換算關係：勝率 = 1/2 + S/8。）

### 實際論文報告的結果

- **Hensen 2015**（電子自旋，相距 1.3 km）：只做了 **245 輪**（每一輪都要先成功建立遠距糾纏，很慢）。得到 $S = 2.42 \pm 0.20$；區域實在論產生這種結果的機率 $p = 0.039$ [Hensen 2015]。
- **Giustina 2015**（光子）：區域實在論產生這種結果的機率不超過 $3.74 \times 10^{-31}$，相當於 11.5 個標準差 [Giustina 2015]。
- **Shalm 2015**（光子）：p 值最小到 $5.9 \times 10^{-9}$ [Shalm 2015]。
- 為什麼要報 p 值：勝率只要**稍微**超過 75% 就有意義，但必須排除「運氣好」。輪數越多，p 值就能壓得越小。

### 怎麼堵住漏洞（對應 §4）

- **區域性**：兩站距離夠遠，並在光子飛行途中才用亂數選角度、完成測量。這樣在光速限制下，一站的題目來不及傳到另一站去影響結果。
- **偵測**：用高效率偵測器，讓「沒量到」的光子比例小到不可能靠挑樣本湊出結果。
- Hensen 2015 改用鑽石中的**電子自旋**當量子位元，讀取效率極高，所以從根本上沒有偵測漏洞。代價是每一輪都要先「預告式」地成功建立糾纏，輪數很少。

## 4.6 只能用光的偏振嗎？不是

偏振只是最方便的一種。貝爾測試需要的是**兩個相距遙遠、彼此糾纏、各自有兩種結果可以量的東西**。實驗上已經用過很多種：

| 載體 | 「兩種結果」是什麼 | 代表實驗 | 重點 |
|---|---|---|---|
| 光子的**偏振** | 通過／被擋 | Aspect 1982、Weihs 1998、Giustina 2015、Shalm 2015 | 最常用；光子容易飛遠，堵**區域性漏洞**方便 |
| 光子的**抵達時間**（能量-時間糾纏） | 早到／晚到 | Tittel 1998：光纖中相距 10 km 以上 [Tittel 1998] | 適合光纖，因為光纖會擾亂偏振 |
| **離子**（被電場困住的帶電原子）的能階 | 亮／暗（照雷射會不會發光） | Rowe 2001 [Rowe 2001]；Matsukevich 2008：兩顆離子分處兩個裝置 [Matsukevich 2008] | 讀取幾乎不漏，**第一次堵住偵測漏洞**；但 2001 年兩顆離子只相距幾微米 |
| 鑽石中的**電子自旋** | 上／下 | Hensen 2015，相距 1.3 km [Hensen 2015] | 2015 年第一個無漏洞測試，用的**不是**偏振 |
| 中性**原子**的自旋 | 上／下 | Rosenfeld 2017：相距 398 m，同時堵住偵測與區域性漏洞，S = 2.221 ± 0.033 [Rosenfeld 2017] | 物質粒子的無漏洞測試 |
| **超導電路**（量子電腦晶片的量子位元） | 0／1 | Ansmann 2009：同一晶片 [Ansmann 2009]；Storz 2023：相距 30 m 的兩台冰箱，無漏洞 [Storz 2023] | 和 IBM 等量子電腦是同一類技術 |

### 光子還是少不了

- 遠距離的物質粒子（電子自旋、原子、超導電路）**彼此不會直接碰面**。實驗做法是：
  1. 每個粒子各發出一顆光子，讓它和光子糾纏；
  2. 兩顆光子在中間相遇、一起測量；
  3. 測量成功時，兩邊的粒子就變成彼此糾纏（**糾纏交換**，QC11–QC12 會講）。
- 所以這些實驗裡，光子負責「**送糾纏**」，被拿來量貝爾的是物質粒子本身。
- 物質粒子的好處是讀取幾乎不會漏，所以沒有偵測漏洞；代價是建立糾纏很慢，Hensen 2015 只做了 245 輪。

### 一個要小心的例子

- Hasegawa 2003 在**單一個中子**身上，量「走哪條路」和「自旋」兩種性質，違反了「類貝爾」不等式 [Hasegawa 2003]。
- 這測的是同一顆粒子內部兩種性質的關係，**不是**兩顆相距遙遠的粒子，所以它排除的不是區域實在論，而是另一類隱變量模型。標題中的 "Bell-like" 就是這個意思。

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
- **[Kocher & Commins 1967]** C. A. Kocher, E. D. Commins, "Polarization correlation of photons emitted in an atomic cascade," *Phys. Rev. Lett.* **18**, 575 (1967). doi:10.1103/PhysRevLett.18.575
- **[Kocher 2024]** C. A. Kocher, "Quantum entanglement of optical photons: the first experiment, 1964–67," *Front. Quantum Sci. Technol.* **3**, 1451239 (2024). doi:10.3389/frqst.2024.1451239（當事人回顧，評論）
- **[Freedman & Clauser 1972]** S. J. Freedman, J. F. Clauser, "Experimental test of local hidden-variable theories," *Phys. Rev. Lett.* **28**, 938 (1972). doi:10.1103/PhysRevLett.28.938
- **[Tsirelson 1980]** B. S. Cirel'son, "Quantum generalizations of Bell's inequality," *Lett. Math. Phys.* **4**, 93 (1980). doi:10.1007/BF00417500
- **[Aspect 1982]** A. Aspect, J. Dalibard, G. Roger, "Experimental test of Bell's inequalities using time-varying analyzers," *Phys. Rev. Lett.* **49**, 1804 (1982). doi:10.1103/PhysRevLett.49.1804
- **[Weihs 1998]** G. Weihs, T. Jennewein, C. Simon, H. Weinfurter, A. Zeilinger, "Violation of Bell's inequality under strict Einstein locality conditions," *Phys. Rev. Lett.* **81**, 5039 (1998). doi:10.1103/PhysRevLett.81.5039
- **[Tittel 1998]** W. Tittel, J. Brendel, H. Zbinden, N. Gisin, "Violation of Bell inequalities by photons more than 10 km apart," *Phys. Rev. Lett.* **81**, 3563 (1998). doi:10.1103/PhysRevLett.81.3563
- **[Rowe 2001]** M. A. Rowe et al., "Experimental violation of a Bell's inequality with efficient detection," *Nature* **409**, 791 (2001). doi:10.1038/35057215
- **[Matsukevich 2008]** D. N. Matsukevich et al., "Bell inequality violation with two remote atomic qubits," *Phys. Rev. Lett.* **100**, 150404 (2008). doi:10.1103/PhysRevLett.100.150404
- **[Ansmann 2009]** M. Ansmann et al., "Violation of Bell's inequality in Josephson phase qubits," *Nature* **461**, 504 (2009). doi:10.1038/nature08363
- **[Rosenfeld 2017]** W. Rosenfeld et al., "Event-ready Bell test using entangled atoms simultaneously closing detection and locality loopholes," *Phys. Rev. Lett.* **119**, 010402 (2017). doi:10.1103/PhysRevLett.119.010402
- **[Storz 2023]** S. Storz et al., "Loophole-free Bell inequality violation with superconducting circuits," *Nature* **617**, 265 (2023). doi:10.1038/s41586-023-05885-0
- **[Hasegawa 2003]** Y. Hasegawa et al., "Violation of a Bell-like inequality in single-neutron interferometry," *Nature* **425**, 45 (2003). doi:10.1038/nature01881
- 沿用 [SOURCES.md](../SOURCES.md)：Hensen2015、Giustina2015、Shalm2015、Nobel2022、Ekert1991、Nadlinger2022、Zhang2022。
- CHSH 遊戲的推導與 cos² 相關性屬教科書層級（見 Nielsen & Chuang；Hajdušek & Van Meter Ch. 4）。
