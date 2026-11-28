# 20 量子通訊

> 狀態：🟨 討論中

## 一句話重點

量子通訊目前最成熟的應用是**量子金鑰分發（QKD）**：利用「測量會改變量子態」與「未知量子態無法複製」，讓兩地共享一組密鑰，且任何竊聽都會留下可偵測的痕跡。它**不傳送資料本身、不超光速**，而且「理論上安全」與「實際設備安全」是兩回事。

---

## 0. 先釐清：量子通訊是什麼、不是什麼

| 名稱 | 做什麼 | 成熟度 |
|---|---|---|
| **量子金鑰分發（QKD）** | 用量子態分發**密鑰**；真正的資料仍用一般（古典）通道加密傳送 | 已有長距離實驗、實地網路 [Chen 2021] |
| **量子隱形傳態** | 把一個粒子的**量子態**轉移到遠方另一個粒子上（不是傳送物質） | 實驗已實現，含衛星距離 [Ren 2017] |
| **糾纏分發** | 把一對糾纏粒子送到兩個遠方地點，是上面兩者與「量子網際網路」的基礎 | 衛星 1203 km [Yin 2017] |
| **量子網際網路／量子中繼器** | 在節點之間任意傳送量子態 | 仍在研究階段 [Wehner 2018] |

---

## 1. 需要的三個量子性質（不用數學）

用光子的**偏振**（光振動的方向）當作 0 與 1 的載體：

1. **測量會改變狀態**
   - 用「直橫」濾鏡（+ 基底）量一顆「直」或「橫」偏振的光子 → 結果確定。
   - 用「直橫」濾鏡量一顆「斜 45°」的光子 → 隨機 50% 直、50% 橫，**而且量完它就真的變成直或橫了**，原本的斜向資訊消失。
   - 這和雙狹縫裡「取得路徑資訊就破壞干涉」是同一件事（見 [02 雙狹縫](02-double-slit-experiment.md) 第 3 節）。
2. **不可複製定理（No-cloning theorem）**
   - 不存在任何裝置能把一個**未知**的量子態完美複製一份 [Wootters & Zurek 1982; Dieks 1982]。
   - 所以竊聽者不能「先拷貝一份，原件照常送出」。
   - 電機角度的副作用：**量子訊號不能用一般放大器中繼**（放大 = 複製），光纖損耗（約 0.2 dB/km）造成的訊號指數衰減無法靠放大補回，這就是 QKD 距離受限的根本原因。
3. **糾纏**
   - 兩顆粒子的測量結果有很強的相關性，強到任何「事先寫好答案」的古典機制都做不到（貝爾不等式被違反）。
   - 2015 年三個團隊各自完成了「無漏洞」貝爾測試 [Hensen 2015; Giustina 2015; Shalm 2015]。

---

## 2. BB84：第一個量子金鑰協定 [Bennett & Brassard 1984]

### 步驟

1. **Alice** 每次隨機選一個位元（0/1）和一個基底（+ 或 ×），送出對應偏振的單一光子：

   | 基底 | 0 | 1 |
   |---|---|---|
   | + | 橫 → | 直 ↑ |
   | × | 斜 ↗ | 斜 ↖ |

2. **Bob** 不知道 Alice 用了哪個基底，也隨機選 + 或 × 來量。
3. 兩人透過**公開**通道只比對「用了哪個基底」（不公開位元值）。基底相同的那些（約一半）結果必然一致，保留下來；其他丟掉。
4. 拿保留位元的一部分公開比對，估計**錯誤率**。

### 為什麼能抓到竊聽者 Eve

- Eve 不知道每顆光子用了哪個基底，只能猜。猜錯基底時（一半機率），她的測量會把光子改成錯的偏振，再送給 Bob。
- 如果 Eve 攔截每一顆光子，Bob 保留下來的位元中大約 **25%** 會出錯。Alice 和 Bob 比對時就會發現，此時放棄這組金鑰。
- 錯誤率夠低時，再用「錯誤修正」與「隱私放大」（把可能洩漏給 Eve 的部分資訊壓縮掉）產生最終密鑰。

### 安全性的前提（常被省略）

- BB84 的安全性在 2000 年前後被嚴格證明 [Shor & Preskill 2000]，安全性只依賴物理定律，**不依賴計算困難度**（與 RSA 不同）。
- 但前提是：
  - 公開通道必須經過**身分認證**（否則 Eve 可以冒充 Bob），而認證本身需要預先共享的少量密鑰 [Gisin 2002]。
  - 設備的行為要和理論模型一致（見第 4 節）。

### E91：用糾纏做 QKD [Ekert 1991]

- 雙方各拿糾纏對的一半來測量，**用貝爾不等式的違反程度**檢查有沒有人動過手腳。
- 這個想法後來發展成「裝置無關 QKD」（見第 4 節）。

---

## 3. 從 32 公分到 1000 公里：實驗里程碑

| 年份 | 成果 | 來源 |
|---|---|---|
| 1992 | 第一個 QKD 原型，距離 **32 公分**（桌上實驗） | [Bennett 1992]（距離見 [Chen 2021] 引述） |
| 2003–2005 | **誘騙態**方法：解決雷射脈衝偶爾含多顆光子而被竊聽的問題，讓實用光源也能安全 | [Hwang 2003; Lo, Ma, Chen 2005] |
| 2017 | 墨子號衛星：衛星到地面 QKD，距離可達 1200 km，每次過境 kHz 等級的金鑰率 | [Liao 2017] |
| 2017 | 墨子號：糾纏光子對分發到相距 1203 km 的兩個地面站 | [Yin 2017] |
| 2018 | 光纖 QKD 421 km（405 km 時金鑰率 6.5 bit/s） | [Boaron 2018] |
| 2018 | 「雙場 QKD」理論與實驗：突破點對點 QKD 的速率–距離極限 | [Lucamarini 2018] |
| 2018 | 墨子號當**可信中繼**，中國–奧地利相距 7600 km 交換金鑰 | [Liao 2018] |
| 2021 | 天地一體網路：700 多條光纖 QKD 鏈路（可信中繼，地面超過 2000 km）＋ 2 條衛星鏈路，端到端最遠 4600 km | [Chen 2021] |
| 2023 | 雙場 QKD 光纖 1002 km（金鑰率極低：每脈衝約 $10^{-11}$ 量級） | [Liu 2023] |

---

## 4. 理論安全 ≠ 實際安全：駭客與反制

### 實際系統被攻破

- **Lydersen 等 2010**：用特製的強光照射，**完全遙控**了兩套商用 QKD 系統的單光子偵測器，可以不留痕跡地取得全部金鑰 [Lydersen 2010]。
- 重點：被攻破的不是量子力學或 BB84 的數學證明，而是**偵測器的實際行為和理論假設不一致**（「旁通道」）。

### 反制的演進

| 方法 | 解決什麼 | 來源 |
|---|---|---|
| 誘騙態 | 光源不是完美單光子 | [Hwang 2003; Lo, Ma, Chen 2005] |
| 測量裝置無關 QKD（MDI-QKD） | 移除**所有偵測器**旁通道：讓不可信的第三方做測量 | [Lo, Curty, Qi 2012] |
| 裝置無關 QKD（DI-QKD） | 連光源和偵測器都不必信任，安全性由實驗中觀測到的貝爾不等式違反來保證 | 理論源自 [Ekert 1991]；2022 年首次實驗 [Nadlinger 2022; Zhang 2022] |

- DI-QKD 的 2022 實驗規模還很小：一個在同一實驗室內用光纖連接的兩顆離子 [Nadlinger 2022]，另一個是相距 400 公尺的兩顆銣原子 [Zhang 2022]，離實用還遠。
- 回顧整理見 [Xu 2020]（實際設備的安全性）與 [Pirandola 2020]（整體進展）。

---

## 5. 「可信中繼」：長距離網路的現實妥協

- 因為量子訊號不能放大，目前的長距離 QKD 網路都是**一段一段接力**：每個中繼站先和兩邊各自產生金鑰，再把金鑰轉交下去。
- 墨子號洲際實驗中，衛星本身就是可信中繼：分別和兩個地面站產生金鑰，再做 XOR 轉交 [Liao 2018]。
- **代價**：每個中繼站都知道金鑰，必須被**實體保護並完全信任**。所以「7600 km 量子加密」**不是**端到端的量子安全。
- 真正的解法是**量子中繼器**（用糾纏交換與純化，不需信任中間站）[Briegel 1998]，但 2021 年的論文仍寫道它「無法用現有技術部署」[Chen 2021]。

---

## 6. 量子隱形傳態

- **理論**：Bennett 等 1993 [Bennett 1993]。
  1. Alice 和 Bob 事先共享一對糾纏粒子。
  2. Alice 拿要傳的粒子和自己那半顆做一個聯合測量，得到 2 個古典位元。
  3. 用一般通道把這 2 個位元傳給 Bob。
  4. Bob 依據這 2 位元對他那半顆做 4 種操作之一 → 變成原本的量子態。
- **三個關鍵**：
  - 原粒子的狀態在測量時被破壞，沒有違反不可複製定理。
  - 沒有那 2 個古典位元，Bob 什麼都得不到，所以**不能超光速**。
  - 傳的是**狀態**，不是物質。
- **實驗**：1997 年第一次用光子實現 [Bouwmeester 1997]；2017 年從地面傳到衛星，距離可達 1400 km，平均保真度 0.80（高於古典極限）[Ren 2017]。
- **超密編碼**（反過來）：共享糾纏後，送 1 顆粒子可以傳 2 個古典位元 [Bennett & Wiesner 1992]。

---

## 7. 現況評估：哪些是確定的，哪些有爭議

### 確定的（A 級來源，多組獨立重複）

- QKD 的物理原理與安全性證明。
- 長距離 QKD、糾纏分發、隱形傳態都已實驗實現。
- 實地大型 QKD 網路已在運作 [Chen 2021]。

### 有爭議的：值不值得部署？

多國資安機關的**官方技術評估**（不是同儕審查論文，但出自國家級專業機構）態度保守：

- **美國 NSA（2020）**：不建議國家安全系統使用 QKD，理由包括
  - 只解決了金鑰分發，仍需古典方式做身分認證；
  - 需要專用硬體；
  - 可信中繼增加成本與內部人員風險；
  - 對竊聽敏感，反而容易被阻斷服務攻擊；
  - 實際安全取決於硬體實作。
  
  NSA 建議改用**後量子密碼（PQC）**：用新的數學難題設計、可在一般電腦與網路上運作的加密法 [NSA 2020]。
- **法、德、荷、瑞典四國聯合立場（2024）**：QKD 只適合少數利基用途，安全成熟度尚不足，應優先部署後量子密碼 [ANSSI et al. 2024]。
- 學界與業界也有反對這些看法的聲音。這是**工程與政策層面的爭論**，不是物理正確性的爭論。

---

## 常見誤解總整理

1. ❌「量子通訊可以超光速」→ 糾纏不能傳訊；隱形傳態必須搭配古典通道。
2. ❌「量子通訊用量子態傳資料」→ QKD 只分發金鑰，資料走一般通道（加密後）。
3. ❌「量子加密絕對無法破解」→ 理論證明有前提；實際設備曾被攻破 [Lydersen 2010]；可信中繼必須被信任。
4. ❌「墨子號實現了 7600 km 端到端量子安全通訊」→ 衛星是可信中繼 [Liao 2018]。
5. ❌「隱形傳態是把東西傳過去」→ 傳的是量子態，且原本的狀態被破壞。
6. ❌「量子電腦出現後，量子通訊是唯一的安全解」→ 各國資安機關主推的是後量子密碼。

## 與其他主題的關聯

- ← 02 雙狹縫（測量改變狀態 ↔ 路徑資訊破壞干涉）
- → 05 測量與坍縮
- → 13 自旋與 Stern–Gerlach（基底的概念）
- → 16 糾纏、17 貝爾不等式（E91、DI-QKD 的基礎）
- → 21 量子計算（Shor 演算法威脅 RSA，是 QKD 與後量子密碼的共同動機）

---

## 來源

### 理論基礎
- **[Wootters & Zurek 1982]** W. K. Wootters, W. H. Zurek, "A single quantum cannot be cloned," *Nature* **299**, 802–803 (1982). doi:10.1038/299802a0
- **[Dieks 1982]** D. Dieks, "Communication by EPR devices," *Phys. Lett. A* **92**, 271–272 (1982). doi:10.1016/0375-9601(82)90084-6
- **[Bennett & Brassard 1984]** C. H. Bennett, G. Brassard, "Quantum cryptography: Public key distribution and coin tossing," *Proc. IEEE Int. Conf. on Computers, Systems and Signal Processing*, Bangalore, pp. 175–179 (1984)；重刊 *Theor. Comput. Sci.* **560**, 7–11 (2014). doi:10.1016/j.tcs.2014.05.025 · arXiv:2003.06557
- **[Ekert 1991]** A. K. Ekert, "Quantum cryptography based on Bell's theorem," *Phys. Rev. Lett.* **67**, 661 (1991). doi:10.1103/PhysRevLett.67.661
- **[Bennett & Wiesner 1992]** C. H. Bennett, S. J. Wiesner, "Communication via one- and two-particle operators on Einstein-Podolsky-Rosen states," *Phys. Rev. Lett.* **69**, 2881 (1992). doi:10.1103/PhysRevLett.69.2881
- **[Bennett 1993]** C. H. Bennett et al., "Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels," *Phys. Rev. Lett.* **70**, 1895 (1993). doi:10.1103/PhysRevLett.70.1895
- **[Briegel 1998]** H.-J. Briegel, W. Dür, J. I. Cirac, P. Zoller, "Quantum repeaters: the role of imperfect local operations in quantum communication," *Phys. Rev. Lett.* **81**, 5932 (1998). doi:10.1103/PhysRevLett.81.5932
- **[Shor & Preskill 2000]** P. W. Shor, J. Preskill, "Simple proof of security of the BB84 quantum key distribution protocol," *Phys. Rev. Lett.* **85**, 441 (2000). doi:10.1103/PhysRevLett.85.441 · arXiv:quant-ph/0003004
- **[Hwang 2003]** W.-Y. Hwang, "Quantum key distribution with high loss: toward global secure communication," *Phys. Rev. Lett.* **91**, 057901 (2003). doi:10.1103/PhysRevLett.91.057901 · arXiv:quant-ph/0211153
- **[Lo, Ma, Chen 2005]** H.-K. Lo, X. Ma, K. Chen, "Decoy state quantum key distribution," *Phys. Rev. Lett.* **94**, 230504 (2005). doi:10.1103/PhysRevLett.94.230504 · arXiv:quant-ph/0411004
- **[Lo, Curty, Qi 2012]** H.-K. Lo, M. Curty, B. Qi, "Measurement-device-independent quantum key distribution," *Phys. Rev. Lett.* **108**, 130503 (2012). doi:10.1103/PhysRevLett.108.130503 · arXiv:1109.1473

### 實驗
- **[Bennett 1992]** C. H. Bennett et al., "Experimental quantum cryptography," *J. Cryptology* **5**, 3–28 (1992). doi:10.1007/BF00191318
- **[Bouwmeester 1997]** D. Bouwmeester et al., "Experimental quantum teleportation," *Nature* **390**, 575–579 (1997). doi:10.1038/37539 · arXiv:1901.11004
- **[Lydersen 2010]** L. Lydersen et al., "Hacking commercial quantum cryptography systems by tailored bright illumination," *Nature Photonics* **4**, 686–689 (2010). doi:10.1038/nphoton.2010.214 · arXiv:1008.4593
- **[Hensen 2015]** B. Hensen et al., "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres," *Nature* **526**, 682–686 (2015). doi:10.1038/nature15759 · arXiv:1508.05949
- **[Giustina 2015]** M. Giustina et al., "Significant-loophole-free test of Bell's theorem with entangled photons," *Phys. Rev. Lett.* **115**, 250401 (2015). doi:10.1103/PhysRevLett.115.250401 · arXiv:1511.03190
- **[Shalm 2015]** L. K. Shalm et al., "Strong loophole-free test of local realism," *Phys. Rev. Lett.* **115**, 250402 (2015). doi:10.1103/PhysRevLett.115.250402 · arXiv:1511.03189
- **[Yin 2017]** J. Yin et al., "Satellite-based entanglement distribution over 1200 kilometers," *Science* **356**, 1140–1144 (2017). doi:10.1126/science.aan3211 · arXiv:1707.01339
- **[Liao 2017]** S.-K. Liao et al., "Satellite-to-ground quantum key distribution," *Nature* **549**, 43–47 (2017). doi:10.1038/nature23655 · arXiv:1707.00542
- **[Ren 2017]** J.-G. Ren et al., "Ground-to-satellite quantum teleportation," *Nature* **549**, 70–73 (2017). doi:10.1038/nature23675 · arXiv:1707.00934
- **[Liao 2018]** S.-K. Liao et al., "Satellite-relayed intercontinental quantum network," *Phys. Rev. Lett.* **120**, 030501 (2018). doi:10.1103/PhysRevLett.120.030501 · arXiv:1801.04418
- **[Boaron 2018]** A. Boaron et al., "Secure quantum key distribution over 421 km of optical fiber," *Phys. Rev. Lett.* **121**, 190502 (2018). doi:10.1103/PhysRevLett.121.190502 · arXiv:1807.03222
- **[Lucamarini 2018]** M. Lucamarini, Z. L. Yuan, J. F. Dynes, A. J. Shields, "Overcoming the rate–distance limit of quantum key distribution without quantum repeaters," *Nature* **557**, 400–403 (2018). doi:10.1038/s41586-018-0066-6 · arXiv:1811.06826
- **[Chen 2021]** Y.-A. Chen et al., "An integrated space-to-ground quantum communication network over 4,600 kilometres," *Nature* **589**, 214–219 (2021). doi:10.1038/s41586-020-03093-8
- **[Nadlinger 2022]** D. P. Nadlinger et al., "Experimental quantum key distribution certified by Bell's theorem," *Nature* **607**, 682–686 (2022). doi:10.1038/s41586-022-04941-5 · arXiv:2109.14600
- **[Zhang 2022]** W. Zhang et al., "A device-independent quantum key distribution system for distant users," *Nature* **607**, 687–691 (2022). doi:10.1038/s41586-022-04891-y · arXiv:2110.00575
- **[Liu 2023]** Y. Liu et al., "Experimental twin-field quantum key distribution over 1000 km fiber distance," *Phys. Rev. Lett.* **130**, 210801 (2023). doi:10.1103/PhysRevLett.130.210801 · arXiv:2303.15795

### 回顧（B 級）
- **[Gisin 2002]** N. Gisin, G. Ribordy, W. Tittel, H. Zbinden, "Quantum cryptography," *Rev. Mod. Phys.* **74**, 145 (2002). doi:10.1103/RevModPhys.74.145 · arXiv:quant-ph/0101098
- **[Kimble 2008]** H. J. Kimble, "The quantum internet," *Nature* **453**, 1023–1030 (2008). doi:10.1038/nature07127 · arXiv:0806.4195
- **[Wehner 2018]** S. Wehner, D. Elkouss, R. Hanson, "Quantum internet: A vision for the road ahead," *Science* **362**, eaam9288 (2018). doi:10.1126/science.aam9288
- **[Xu 2020]** F. Xu, X. Ma, Q. Zhang, H.-K. Lo, J.-W. Pan, "Secure quantum key distribution with realistic devices," *Rev. Mod. Phys.* **92**, 025002 (2020). doi:10.1103/RevModPhys.92.025002 · arXiv:1903.09051
- **[Pirandola 2020]** S. Pirandola et al., "Advances in quantum cryptography," *Adv. Opt. Photon.* **12**, 1012 (2020). doi:10.1364/AOP.361502 · arXiv:1906.01645

### 官方技術立場（B 級：國家機構評估，非同儕審查）
- **[NSA 2020]** U.S. National Security Agency, "Quantum Key Distribution (QKD) and Quantum Cryptography (QC)" (2020)，收錄於 NSA Post-Quantum Cybersecurity Resources：https://www.nsa.gov/Cybersecurity/Post-Quantum-Cybersecurity-Resources/
- **[ANSSI et al. 2024]** ANSSI（法）、BSI（德）、NLNCSA（荷）、Swedish Armed Forces（瑞典）, "Position Paper on Quantum Key Distribution" (2024-01). https://cyber.gouv.fr/en/publications/jointly-led-international-publications/position-paper-on-quantum-key-distribution/

> 驗證狀態：論文書目透過 Crossref 核對，arXiv 版本透過 arXiv API 比對（2026-11-28）。實驗數字取自論文摘要（arXiv／PubMed），尚未逐篇讀全文。官方立場依其官網頁面與搜尋摘要，⚠️ NSA 官網擋自動存取，網址依搜尋結果，內容待用瀏覽器確認。
