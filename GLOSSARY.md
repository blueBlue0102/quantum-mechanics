# 名詞對照

| 中文 | English | 一句話解釋 |
|---|---|---|
| 干涉 | interference | 兩個波疊加時互相加強或抵消，產生明暗條紋 |
| 機率振幅 | probability amplitude | 量子力學中先相加、再平方才得到機率的量；可以互相抵消 |
| Born 規則 | Born rule | 機率 = 振幅的絕對值平方 |
| 路徑資訊 | which-way / which-path information | 能判斷粒子走哪條路的資訊；存在就會使干涉消失 |
| 互補性 | complementarity | 波動性（干涉）與粒子性（路徑）無法同時完整呈現 |
| 條紋清晰度 | fringe visibility | 干涉條紋明暗對比的程度，0～1 |
| 量子擦除器 | quantum eraser | 擦除路徑資訊後讓干涉（在分組數據中）重新出現的實驗 |
| 延遲選擇 | delayed choice | 粒子進入裝置後才決定要測量什麼 |
| 糾纏 | entanglement | 多個系統的狀態綁在一起，無法分開描述 |
| 退相干 | decoherence | 系統與環境糾纏而失去可觀察干涉的過程 |
| 弱測量 | weak measurement | 幾乎不擾動系統的測量，單次不準，靠統計平均 |
| 偏振 | polarization | 光波振動的方向；QKD 常用來編碼 0/1 |
| 基底 | basis | 一組測量方式（如「直橫」或「斜向」）；用錯基底量會得到隨機結果 |
| 不可複製定理 | no-cloning theorem | 未知量子態無法被完美複製 |
| 量子金鑰分發 | quantum key distribution (QKD) | 用量子態分發密鑰，竊聽會被偵測 |
| BB84 | BB84 protocol | Bennett 與 Brassard 1984 年提出的第一個 QKD 協定 |
| 隱私放大 | privacy amplification | 把可能洩漏的部分資訊壓縮掉，得到更短但安全的金鑰 |
| 誘騙態 | decoy state | 隨機穿插不同強度的脈衝，偵測針對多光子脈衝的攻擊 |
| 旁通道攻擊 | side-channel attack | 利用設備實際行為與理論模型的差異來攻擊 |
| 可信中繼 | trusted relay / trusted node | 長距離 QKD 的接力站，知道金鑰、必須被信任 |
| 量子中繼器 | quantum repeater | 用糾纏交換與純化延長距離，不需信任中間站；尚未實用 |
| 量子隱形傳態 | quantum teleportation | 藉糾纏＋古典通訊，把量子態轉移到遠方粒子 |
| 超密編碼 | superdense coding | 藉共享糾纏，傳 1 顆粒子帶 2 個古典位元 |
| 貝爾不等式 | Bell inequality | 任何區域實在論理論都必須滿足的相關性上限；量子力學會違反 |
| 裝置無關 QKD | device-independent QKD (DI-QKD) | 不信任任何設備，靠貝爾違反保證安全 |
| 後量子密碼 | post-quantum cryptography (PQC) | 能抵抗量子電腦的古典加密演算法 |
| 量子位元 | qubit | 量子資訊的基本單位；除了 0、1 還能處於疊加態 |
| 自由度 | degree of freedom | 光子上可用來編碼的性質：偏振、時間窗、相位、路徑、頻率 |
| 時間窗編碼 | time-bin encoding | 用光子「早到／晚到」編碼，適合光纖 |
| 弱同調脈衝 | weak coherent pulse | 衰減到平均不到一顆光子的雷射脈衝 |
| 自發參量下轉換 | spontaneous parametric down-conversion (SPDC) | 非線性晶體把一顆光子分裂成一對（可糾纏）光子 |
| 波片 | wave plate | 改變偏振的光學元件（半波片、四分之一波片） |
| 分光鏡 / 偏振分光鏡 | beam splitter (BS) / polarizing beam splitter (PBS) | 依比例／依偏振把光分成兩路 |
| 雪崩光二極體 | avalanche photodiode (APD) | 蓋格模式下可偵測單光子的半導體偵測器 |
| 超導奈米線單光子偵測器 | superconducting nanowire single-photon detector (SNSPD) | 高效率、低雜訊、需低溫的單光子偵測器 |
| 暗計數 | dark count | 沒有光子時偵測器的誤觸發 |
| 量子亂數產生器 | quantum random number generator (QRNG) | 利用量子測量的內在隨機性產生真亂數 |
| 量子記憶體 | quantum memory | 暫存光子量子態的裝置，量子中繼器的核心 |
| 隱變量 | hidden variables | 假設存在、能事先決定測量結果的未知變量 |
| 區域實在論 | local realism | 「結果事先存在」＋「影響不超光速」兩個假設的組合；被貝爾測試排除 |
| CHSH 不等式 | CHSH inequality | 最常用的貝爾不等式形式；古典上限 75%（遊戲版） |
| Tsirelson 上限 | Tsirelson bound | 量子力學在 CHSH 遊戲能達到的最高勝率 ≈ 85.4% |
| 漏洞 | loophole | 實驗不完美之處，讓區域實在論仍可能解釋結果（區域性、偵測、自由選擇） |
| 偏振片 | polarizer | 只讓沿其軸向的電場分量通過的光學元件 |
| 馬呂斯定律 | Malus's law | 通過偏振片的光強 = 原強度 × cos²θ |
| 圓偏振 | circular polarization | 電場方向隨傳播不斷旋轉的偏振 |
| 非線性光學晶體 | nonlinear optical crystal | 能讓光子分裂或合併、改變顏色的晶體，如 BBO |
| BBO | beta-barium borate | 偏硼酸鋇，最常用來產生糾纏光子對的晶體 |
