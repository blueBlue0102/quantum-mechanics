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

授權欄「依 arXiv 授權」表示尚未逐篇查該 arXiv 版的授權；未確認前一律視為不可轉載。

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
| Grangier1986 | P. Grangier, G. Roger, A. Aspect, "Experimental evidence for a photon anticorrelation effect on a beam splitter," *Europhys. Lett.* 1, 173 (1986) | 10.1209/0295-5075/1/4/004 | | | 出版商版權 | 鈣原子串級＋預告；α = 0.18 ± 0.06，違反古典下限 >13σ（讀過課程網站轉貼的掃描全文） |
| Thorn2004 | J. J. Thorn, M. S. Neel, V. W. Donato, G. S. Bergreen, R. E. Davies, M. Beck, "Observing the quantum behavior of light in an undergraduate laboratory," *Am. J. Phys.* 72, 1210–1219 (2004) | 10.1119/1.1737397 | | | 出版商版權 | Grangier 1986 的 SPDC 版重做；g⁽²⁾(0) = 0.0177 ± 0.0026，377σ（只讀摘要） |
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
| WoottersZurek1982 | W. K. Wootters, W. H. Zurek, "A single quantum cannot be cloned," *Nature* 299, 802 (1982) | 10.1038/299802a0 |  |  | 出版商版權 | 不可複製定理 |
| Dieks1982 | D. Dieks, "Communication by EPR devices," *Phys. Lett. A* 92, 271 (1982) | 10.1016/0375-9601(82)90084-6 |  |  | 出版商版權 | 不可複製定理（獨立提出） |
| BennettBrassard1984 | C. H. Bennett, G. Brassard, "Quantum cryptography: Public key distribution and coin tossing," Proc. IEEE ICCSSP, Bangalore, 175 (1984)；重刊 *Theor. Comput. Sci.* 560, 7 (2014) | 10.1016/j.tcs.2014.05.025 | 2003.06557 |  | 依 arXiv 授權 | BB84；DOI 為 2014 重刊版 |
| Ekert1991 | A. K. Ekert, "Quantum cryptography based on Bell's theorem," *PRL* 67, 661 (1991) | 10.1103/PhysRevLett.67.661 |  |  | 出版商版權 | E91 |
| Bennett1992 | C. H. Bennett et al., "Experimental quantum cryptography," *J. Cryptology* 5, 3 (1992) | 10.1007/BF00191318 |  |  | 出版商版權 | 第一個 QKD 原型，32 cm |
| BennettWiesner1992 | C. H. Bennett, S. J. Wiesner, "Communication via one- and two-particle operators on Einstein-Podolsky-Rosen states," *PRL* 69, 2881 (1992) | 10.1103/PhysRevLett.69.2881 |  |  | 出版商版權 | 超密編碼 |
| Bennett1993 | C. H. Bennett et al., "Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels," *PRL* 70, 1895 (1993) | 10.1103/PhysRevLett.70.1895 |  |  | 出版商版權 | 隱形傳態理論 |
| Bouwmeester1997 | D. Bouwmeester et al., "Experimental quantum teleportation," *Nature* 390, 575 (1997) | 10.1038/37539 | 1901.11004 |  | 依 arXiv 授權 | arXiv 版為 2019 年補上傳 |
| Briegel1998 | H.-J. Briegel, W. Dür, J. I. Cirac, P. Zoller, "Quantum repeaters: the role of imperfect local operations in quantum communication," *PRL* 81, 5932 (1998) | 10.1103/PhysRevLett.81.5932 | quant-ph/9803056 |  | 依 arXiv 授權 | arXiv 標題為〈Quantum repeaters for communication〉 |
| ShorPreskill2000 | P. W. Shor, J. Preskill, "Simple proof of security of the BB84 quantum key distribution protocol," *PRL* 85, 441 (2000) | 10.1103/PhysRevLett.85.441 | quant-ph/0003004 |  | 依 arXiv 授權 |  |
| Gisin2002 | N. Gisin, G. Ribordy, W. Tittel, H. Zbinden, "Quantum cryptography," *Rev. Mod. Phys.* 74, 145 (2002) | 10.1103/RevModPhys.74.145 | quant-ph/0101098 |  | 依 arXiv 授權 | B：回顧 |
| Hwang2003 | W.-Y. Hwang, "Quantum key distribution with high loss: toward global secure communication," *PRL* 91, 057901 (2003) | 10.1103/PhysRevLett.91.057901 | quant-ph/0211153 |  | 依 arXiv 授權 | 誘騙態 |
| LoMaChen2005 | H.-K. Lo, X. Ma, K. Chen, "Decoy state quantum key distribution," *PRL* 94, 230504 (2005) | 10.1103/PhysRevLett.94.230504 | quant-ph/0411004 |  | 依 arXiv 授權 | 誘騙態 |
| Kimble2008 | H. J. Kimble, "The quantum internet," *Nature* 453, 1023 (2008) | 10.1038/nature07127 | 0806.4195 |  | 依 arXiv 授權 | B：回顧 |
| Lydersen2010 | L. Lydersen et al., "Hacking commercial quantum cryptography systems by tailored bright illumination," *Nature Photonics* 4, 686 (2010) | 10.1038/nphoton.2010.214 | 1008.4593 |  | 依 arXiv 授權 |  |
| LoCurtyQi2012 | H.-K. Lo, M. Curty, B. Qi, "Measurement-device-independent quantum key distribution," *PRL* 108, 130503 (2012) | 10.1103/PhysRevLett.108.130503 | 1109.1473 |  | 依 arXiv 授權 | MDI-QKD |
| Hensen2015 | B. Hensen et al., "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres," *Nature* 526, 682 (2015) | 10.1038/nature15759 | 1508.05949 |  | 依 arXiv 授權 |  |
| Giustina2015 | M. Giustina et al., "Significant-loophole-free test of Bell's theorem with entangled photons," *PRL* 115, 250401 (2015) | 10.1103/PhysRevLett.115.250401 | 1511.03190 |  | 依 arXiv 授權 |  |
| Shalm2015 | L. K. Shalm et al., "Strong loophole-free test of local realism," *PRL* 115, 250402 (2015) | 10.1103/PhysRevLett.115.250402 | 1511.03189 |  | 依 arXiv 授權 |  |
| Yin2017 | J. Yin et al., "Satellite-based entanglement distribution over 1200 kilometers," *Science* 356, 1140 (2017) | 10.1126/science.aan3211 | 1707.01339 |  | 依 arXiv 授權 | 墨子號 |
| Liao2017 | S.-K. Liao et al., "Satellite-to-ground quantum key distribution," *Nature* 549, 43 (2017) | 10.1038/nature23655 | 1707.00542 |  | 依 arXiv 授權 | 墨子號 |
| Ren2017 | J.-G. Ren et al., "Ground-to-satellite quantum teleportation," *Nature* 549, 70 (2017) | 10.1038/nature23675 | 1707.00934 |  | 依 arXiv 授權 | 墨子號 |
| Liao2018 | S.-K. Liao et al., "Satellite-relayed intercontinental quantum network," *PRL* 120, 030501 (2018) | 10.1103/PhysRevLett.120.030501 | 1801.04418 |  | 依 arXiv 授權 | 衛星為可信中繼 |
| Boaron2018 | A. Boaron et al., "Secure quantum key distribution over 421 km of optical fiber," *PRL* 121, 190502 (2018) | 10.1103/PhysRevLett.121.190502 | 1807.03222 |  | 依 arXiv 授權 |  |
| Lucamarini2018 | M. Lucamarini, Z. L. Yuan, J. F. Dynes, A. J. Shields, "Overcoming the rate–distance limit of quantum key distribution without quantum repeaters," *Nature* 557, 400 (2018) | 10.1038/s41586-018-0066-6 | 1811.06826 |  | 依 arXiv 授權 | 雙場 QKD |
| Wehner2018 | S. Wehner, D. Elkouss, R. Hanson, "Quantum internet: A vision for the road ahead," *Science* 362, eaam9288 (2018) | 10.1126/science.aam9288 |  |  | 出版商版權 | B：回顧 |
| Xu2020 | F. Xu, X. Ma, Q. Zhang, H.-K. Lo, J.-W. Pan, "Secure quantum key distribution with realistic devices," *Rev. Mod. Phys.* 92, 025002 (2020) | 10.1103/RevModPhys.92.025002 | 1903.09051 |  | 依 arXiv 授權 | B：回顧 |
| Pirandola2020 | S. Pirandola et al., "Advances in quantum cryptography," *Adv. Opt. Photon.* 12, 1012 (2020) | 10.1364/AOP.361502 | 1906.01645 |  | 依 arXiv 授權 | B：回顧 |
| Chen2021 | Y.-A. Chen et al., "An integrated space-to-ground quantum communication network over 4,600 kilometres," *Nature* 589, 214 (2021) | 10.1038/s41586-020-03093-8 |  |  | 出版商版權 | 摘要見 PubMed 33408416 |
| Nadlinger2022 | D. P. Nadlinger et al., "Experimental quantum key distribution certified by Bell's theorem," *Nature* 607, 682 (2022) | 10.1038/s41586-022-04941-5 | 2109.14600 |  | 依 arXiv 授權 | DI-QKD |
| Zhang2022 | W. Zhang et al., "A device-independent quantum key distribution system for distant users," *Nature* 607, 687 (2022) | 10.1038/s41586-022-04891-y | 2110.00575 |  | 依 arXiv 授權 | DI-QKD |
| Liu2023 | Y. Liu et al., "Experimental twin-field quantum key distribution over 1000 km fiber distance," *PRL* 130, 210801 (2023) | 10.1103/PhysRevLett.130.210801 | 2303.15795 |  | 依 arXiv 授權 |  |
| NSA2020 | U.S. NSA, "Quantum Key Distribution (QKD) and Quantum Cryptography (QC)" (2020) |  |  |  | 美國政府公開文件 | B：官方技術立場；https://www.nsa.gov/Cybersecurity/Post-Quantum-Cybersecurity-Resources/ （擋自動存取） |
| ANSSI2024 | ANSSI, BSI, NLNCSA, Swedish Armed Forces, "Position Paper on Quantum Key Distribution" (2024) |  |  | | 政府公開文件 | B：官方技術立場；https://cyber.gouv.fr/en/publications/jointly-led-international-publications/position-paper-on-quantum-key-distribution/ （PDF 擋自動下載，請用瀏覽器） |
| Kwiat1995 | P. G. Kwiat et al., "New high-intensity source of polarization-entangled photon pairs," *PRL* 75, 4337 (1995) | 10.1103/PhysRevLett.75.4337 |  |  | 出版商版權 | SPDC 偏振糾纏源 |
| Brendel1999 | J. Brendel, N. Gisin, W. Tittel, H. Zbinden, "Pulsed energy-time entangled twin-photon source for quantum communication," *PRL* 82, 2594 (1999) | 10.1103/PhysRevLett.82.2594 | quant-ph/9809034 |  | 依 arXiv 授權 | 時間窗編碼 |
| Brassard2000 | G. Brassard, N. Lütkenhaus, T. Mor, B. C. Sanders, "Limitations on practical quantum cryptography," *PRL* 85, 1330 (2000) | 10.1103/PhysRevLett.85.1330 | quant-ph/9911054 |  | 依 arXiv 授權 | 光子數分離攻擊；arXiv 標題為〈Security aspects of practical quantum cryptography〉 |
| Goltsman2001 | G. N. Gol'tsman et al., "Picosecond superconducting single-photon optical detector," *Appl. Phys. Lett.* 79, 705 (2001) | 10.1063/1.1388868 |  |  | 出版商版權 | SNSPD 首次展示 |
| Kok2007 | P. Kok et al., "Linear optical quantum computing with photonic qubits," *Rev. Mod. Phys.* 79, 135 (2007) | 10.1103/RevModPhys.79.135 | quant-ph/0512071 |  | 依 arXiv 授權 | B：回顧 |
| Hadfield2009 | R. H. Hadfield, "Single-photon detectors for optical quantum information applications," *Nature Photonics* 3, 696 (2009) | 10.1038/nphoton.2009.230 |  |  | 出版商版權 | B：回顧 |
| Lvovsky2009 | A. I. Lvovsky, B. C. Sanders, W. Tittel, "Optical quantum memory," *Nature Photonics* 3, 706 (2009) | 10.1038/nphoton.2009.231 | 1002.4659 |  | 依 arXiv 授權 | B：回顧 |
| OBrien2009 | J. L. O'Brien, A. Furusawa, J. Vučković, "Photonic quantum technologies," *Nature Photonics* 3, 687 (2009) | 10.1038/nphoton.2009.229 | 1003.3928 |  | 依 arXiv 授權 | B：回顧 |
| Eisaman2011 | M. D. Eisaman, J. Fan, A. Migdall, S. V. Polyakov, "Invited review article: Single-photon sources and detectors," *Rev. Sci. Instrum.* 82, 071101 (2011) | 10.1063/1.3610677 |  |  | 出版商版權 | B：回顧 |
| Natarajan2012 | C. M. Natarajan, M. G. Tanner, R. H. Hadfield, "Superconducting nanowire single-photon detectors: physics and applications," *Supercond. Sci. Technol.* 25, 063001 (2012) | 10.1088/0953-2048/25/6/063001 | 1204.5560 |  | 依 arXiv 授權 | B：回顧 |
| HerreroCollantes2017 | M. Herrero-Collantes, J. C. Garcia-Escartin, "Quantum random number generators," *Rev. Mod. Phys.* 89, 015004 (2017) | 10.1103/RevModPhys.89.015004 | 1604.03304 |  | 依 arXiv 授權 | B：回顧 |
| Senellart2017 | P. Senellart, G. Solomon, A. White, "High-performance semiconductor quantum-dot single-photon sources," *Nature Nanotechnology* 12, 1026 (2017) | 10.1038/nnano.2017.218 |  |  | 出版商版權 | B：回顧 |
| Flamini2019 | F. Flamini, N. Spagnolo, F. Sciarrino, "Photonic quantum information processing: a review," *Rep. Prog. Phys.* 82, 016001 (2019) | 10.1088/1361-6633/aad5b2 | 1803.02790 |  | 依 arXiv 授權 | B：回顧 |
| HajdusekVanMeter2023 | M. Hajdušek, R. Van Meter, *Quantum Communications*（慶應大學 Quantum Academy 教科書，草稿 v1，2023） |  | 2311.02367 |  | CC BY-SA 4.0 ✅ | A：教科書（未經同儕審查的草稿）；量子通訊學習主線 |
| EkertQubitGuide | A. Ekert, T. Hosgood, A. Kay, C. Macchiavello, *Introduction to Quantum Information Science*（線上免費教科書） |  |  |  | 免費線上閱讀 | A：教科書；https://qubit.guide |
| VidickWehnerOCW | T. Vidick, S. Wehner, *Quantum Cryptography* 課程講義（TU Delft OpenCourseWare） |  |  |  | CC BY-NC-SA 4.0 | A：教科書級講義；https://ocw.tudelft.nl/courses/quantum-cryptography/ ；正式書為 Cambridge UP 出版 |
| Nobel2022 | The Nobel Prize in Physics 2022: A. Aspect, J. F. Clauser, A. Zeilinger, "for experiments with entangled photons, establishing the violation of Bell inequalities and pioneering quantum information science" | | | | 公開資料 | B：官方；https://www.nobelprize.org/prizes/physics/2022/summary/ |
| EPR1935 | A. Einstein, B. Podolsky, N. Rosen, "Can quantum-mechanical description of physical reality be considered complete?," *Phys. Rev.* 47, 777 (1935) | 10.1103/PhysRev.47.777 |  |  | 出版商版權 |  |
| Bell1964 | J. S. Bell, "On the Einstein Podolsky Rosen paradox," *Physics Physique Fizika* 1, 195 (1964) | 10.1103/PhysicsPhysiqueFizika.1.195 |  |  | 出版商版權 |  |
| CHSH1969 | J. F. Clauser, M. A. Horne, A. Shimony, R. A. Holt, "Proposed experiment to test local hidden-variable theories," *PRL* 23, 880 (1969) | 10.1103/PhysRevLett.23.880 |  |  | 出版商版權 |  |
| KocherCommins1967 | C. A. Kocher, E. D. Commins, "Polarization correlation of photons emitted in an atomic cascade," *PRL* 18, 575 (1967) | 10.1103/PhysRevLett.18.575 |  |  | 出版商版權 | 第一次觀測糾纏光子對（鈣原子串級）；只讀摘要 |
| Kocher2024 | C. A. Kocher, "Quantum entanglement of optical photons: the first experiment, 1964–67," *Front. Quantum Sci. Technol.* 3, 1451239 (2024) | 10.3389/frqst.2024.1451239 |  |  | CC BY 4.0 | 評論（當事人回顧） |
| LambScully1969 | W. E. Lamb Jr., M. O. Scully, "The photoelectric effect without photons," in *Polarisation, matière et rayonnement* (Presses Universitaires de France, 1969) | |  |  | 出版商版權 | 書籍章節；NASA NTRS 19690054849 有書目；光電效應的半古典解釋 ⚠️ 書目未經 Crossref 核對 |
| ScullySargent1972 | M. O. Scully, M. Sargent III, "The concept of the photon," *Physics Today* 25(3), 38 (1972) | |  |  | 出版商版權 | 評論；提到 Wentzel 1927 不用光量子解釋光電效應 ⚠️ 作者與標題依記憶，DOI 未核對 |
| FreedmanClauser1972 | S. J. Freedman, J. F. Clauser, "Experimental test of local hidden-variable theories," *PRL* 28, 938 (1972) | 10.1103/PhysRevLett.28.938 |  |  | 出版商版權 |  |
| Tsirelson1980 | B. S. Cirel'son, "Quantum generalizations of Bell's inequality," *Lett. Math. Phys.* 4, 93 (1980) | 10.1007/BF00417500 |  |  | 出版商版權 |  |
| Aspect1982 | A. Aspect, J. Dalibard, G. Roger, "Experimental test of Bell's inequalities using time-varying analyzers," *PRL* 49, 1804 (1982) | 10.1103/PhysRevLett.49.1804 |  |  | 出版商版權 |  |
| Weihs1998 | G. Weihs et al., "Violation of Bell's inequality under strict Einstein locality conditions," *PRL* 81, 5039 (1998) | 10.1103/PhysRevLett.81.5039 |  |  | 出版商版權 |  |
| Bell1966 | J. S. Bell, "On the problem of hidden variables in quantum mechanics," *Rev. Mod. Phys.* 38, 447 (1966) | 10.1103/RevModPhys.38.447 | | | 出版商版權 | 含單一粒子的隱變量模型 |
| Pironio2010 | S. Pironio et al., "Random numbers certified by Bell's theorem," *Nature* 464, 1021 (2010) | 10.1038/nature09008 | 0911.3427 | | 依 arXiv 授權 | 有未經審查的 arXiv 評論：1501.03581 |
| Dehlinger2002 | D. Dehlinger, M. W. Mitchell, "Entangled photons, nonlocality, and Bell inequalities in the undergraduate laboratory," *Am. J. Phys.* 70, 903 (2002) | 10.1119/1.1498860 | | | 出版商版權 | 大學部教學實驗 |
| IBMCHSH | IBM Quantum, "CHSH inequality" tutorial | | | | 廠商文件 | C：操作指引；https://quantum.cloud.ibm.com/docs/tutorials/chsh-inequality |
| Tittel1998 | W. Tittel et al., "Violation of Bell inequalities by photons more than 10 km apart," *PRL* 81, 3563 (1998) | 10.1103/PhysRevLett.81.3563 | quant-ph/9806043 |  | 依 arXiv 授權 | 能量-時間糾纏 |
| Rowe2001 | M. A. Rowe et al., "Experimental violation of a Bell's inequality with efficient detection," *Nature* 409, 791 (2001) | 10.1038/35057215 |  |  | 出版商版權 | 離子；首次堵偵測漏洞 |
| Matsukevich2008 | D. N. Matsukevich et al., "Bell inequality violation with two remote atomic qubits," *PRL* 100, 150404 (2008) | 10.1103/PhysRevLett.100.150404 | 0801.2184 |  | 依 arXiv 授權 | 兩個分開的離子阱 |
| Ansmann2009 | M. Ansmann et al., "Violation of Bell's inequality in Josephson phase qubits," *Nature* 461, 504 (2009) | 10.1038/nature08363 | 0911.4009 |  | 依 arXiv 授權 | 超導，同一晶片 |
| Rosenfeld2017 | W. Rosenfeld et al., "Event-ready Bell test using entangled atoms simultaneously closing detection and locality loopholes," *PRL* 119, 010402 (2017) | 10.1103/PhysRevLett.119.010402 | 1611.04604 |  | 依 arXiv 授權 | 原子，398 m |
| Storz2023 | S. Storz et al., "Loophole-free Bell inequality violation with superconducting circuits," *Nature* 617, 265 (2023) | 10.1038/s41586-023-05885-0 |  |  | 出版商版權 | 超導，30 m，無漏洞 |
| Hasegawa2003 | Y. Hasegawa et al., "Violation of a Bell-like inequality in single-neutron interferometry," *Nature* 425, 45 (2003) | 10.1038/nature01881 |  |  | 出版商版權 | 單粒子內部，非區域性測試 |
<!-- refs:end -->
