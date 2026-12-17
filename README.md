# ICCAD2025_benchmarks（ICCAD 2025 CAD Contest 測資）

[ICCAD 2025 CAD Contest](https://www.iccad-contest.org/2025/Problems.html) 三題官網公開的題目說明、測資、評分腳本和結果。整份約 16 MB，一個 repo 就放得下。

2026-12-17 下載，內容沒有修改。

## 來源

官網 [Problems 頁](https://www.iccad-contest.org/2025/Problems.html)上的檔案大多是 Google Drive 連結，Problem C 的測資是一個 Dropbox 資料夾。`MANIFEST.tsv` 逐一列出官網上的名稱、Drive 檔名、大小、連結、這裡的存放位置、SHA-256 和核對方式。Google Drive 不提供雜湊值，所以從 Drive 下載的檔案都核對了位元組數；`SHA256SUMS` 是下載時算的。

| 題目 | 出題單位 | 收錄情形 |
|---|---|---|
| A: Hardware Trojan Detection on Gate Level Netlist | Cadence | 官網檔案全部收錄，含 hidden 測資 |
| B: Power and Timing Optimization Using Multibit Flip-Flop | Synopsys | 官網檔案全部收錄；**測資不在官網**，要向 Synopsys 申請，見下 |
| C: Incremental Placement Optimization Beyond Detailed Placement: Simultaneous Gate Sizing, Buffering, and Cell Relocation | NVIDIA Research | 文件和結果收錄；**測資和 hidden 測資沒有收錄**，見下 |

## Problem A（`ProblemA/`）

| 官網名稱 | 檔案 | 大小（bytes） |
|---|---|---|
| 題目說明（07/29） | `A_20250729.pdf` | 408,543 |
| Q&A（09/03） | `Problem A_QA_0902.pdf` | 207,477 |
| Trojan Definition（04/26，Drive 資料夾） | `Trojan_Definition/trojan0.v`～`trojan9.v`（10 個） | 281～785 |
| Testcase（07/29） | `A_testcase_release_all(20250728).7z`：`release_all(20250728)/trojan/` 有 `design0.v`～`design19.v` 和參考答案 `result0.txt`～`result19.txt`，`trojan_free/` 有 `design20.v`～`design29.v`，另有 `README`（解壓後 2.83 MB） | 540,069 |
| Hidden testcase（09/24） | `release_hidden_0923.zip`：`release_hidden/design0.v`～`design59.v` 和 `result0.txt`～`result59.txt`（zip 裡另有 macOS 產生的 `__MACOSX/` 資料夾，可忽略） | 1,697,469 |
| Alpha test result（08/09） | `A_Top 10 Alpha Test Result.xlsx` | 11,211 |
| Beta test result（08/09） | `A_Top 10 Beta Test Result.xlsx` | 10,973 |
| 題目簡報（10/31） | `Cadcontest2025_problem_A_ICCAD.pdf` | 1,270,082 |
| Top 3 結果（11/19） | `Problem A Top 3 Result Summary.pdf` | 72,652 |

`.7z` 解壓：`7z x 'A_testcase_release_all(20250728).7z'`（Ubuntu 套件 `p7zip-full`），或 Python `py7zr`。

## Problem B（`ProblemB/`）

| 官網名稱 | 檔案 | 大小（bytes） |
|---|---|---|
| 題目說明（08/21） | `B_20250820.pdf` | 847,274 |
| Q&A（09/03） | `Problem B_QA_0902.pdf` | 2,110,736 |
| Alpha test result（07/18） | `Problem B Top 2 Alpha Test Result.pdf` | 72,518 |
| Beta test result（08/21） | `Problem B-Top 5 Beta Test Result.pdf` | 44,498 |
| 評分腳本（08/15） | `parse_report_qor_summary.py`、`public_cost.tcl`、`parse_report_power.py` | 1,211、5,299、5,485 |
| Compatible cell list（08/14，Drive 資料夾） | `compatible_cell_list/README.txt`、`banking_compatible.rpt.txt`、`debanking_compatible.rpt.txt` | 4,891、42,186、23,195 |
| Revision of initial weight score（09/05） | `revised_initial_weight.tar`：`initial_weight/testcase1_weight`～`testcase3_weight` | 365 |
| 題目簡報（11/05） | `2025 ICCAD CAD Contest Problem B Final Presentation 20251028.pdf` | 2,356,563 |

**測資沒有收錄**：題目說明第 6 節寫明測資是用 Synopsys 的技術產生，參賽者要在 Synopsys SolvNetPlus 註冊後才會收到，官網上沒有公開。評分腳本也要搭配 Synopsys Fusion Compiler 使用。

## Problem C（`ProblemC/`）

| 官網名稱 | 檔案 | 大小（bytes） |
|---|---|---|
| 題目說明（09/04） | `C_20250903.pdf` | 183,908 |
| Q&A（09/10） | `Problem C_QA_0910.pdf` | 5,612,189 |
| Example Docker Script（09/02） | `C_Example Docker Script(20250902).pdf` | 220,207 |
| Alpha test result（09/02） | `Problem C-Alpha Test Result.xlsx` | 10,190 |
| Beta test result（09/10） | `Problem C_Beta Test Result(Top 3 by design)original.csv` | 530 |
| 題目簡報（10/31） | `Cadcontest2025_problem_C_ICCAD.pdf` | 652,772 |
| 全部隊伍結果（12/01） | `ICCAD contest result - all.xlsx` | 92,195 |

## 沒有收錄

下載工具只能抓 10 MB 以內的 Google Drive 檔，也連不到 Dropbox，所以下面這些沒有收錄，要自己從官網下載：

| 官網名稱 | 內容 | 大小（bytes） | 官網連結 |
|---|---|---|---|
| Problem C Test case（11/03） | Dropbox 資料夾 `ICCAD25_PorbC`：`ASAP7/`（ASAP7 函式庫）、`ICCAD_ProbC_ENV/`（評測環境）、`ICCAD25_testcases/`（`ac97_top`、`aes`、`aes_cipher_top`、`ariane`、`des`、`pci_bridge32` 六個設計）、`openRoad_eval_script/` | 未知（Dropbox 沒顯示資料夾大小） | <https://www.dropbox.com/scl/fo/371p7r6he6d7neyx3xwml/ANPwpEIKcSwK77Aw5r6TsUQ?rlkey=zhzysjc23acsae6evh7irs4xz&dl=0> |
| Problem C Hidden case（11/05） | `ICCAD25_problemC_hidden_cases.zip` | 315,410,780 | <https://drive.google.com/file/d/188P5uITkTHfBNP15CQ-tF_PStDaasT_Z/view> |
| Problem C top-3 result（12/01） | `ICCAD problem C top-3 result.zip` | 84,364,452 | <https://drive.google.com/file/d/1yZstdjFc30xt9RYz583ecb8_jnDE1F9O/view> |
| Problem B 測資和 hidden 測資 | 只透過 Synopsys SolvNetPlus 發給註冊隊伍 | — | 見 B 題題目說明第 6 節 |

GitHub 上有參賽者的 repo 附了 C 題範例設計 `aes_cipher_top` 或 B 題 `testcase1`，但都沒有授權聲明，也無法和官方檔比對，所以沒有收進來。

## 授權

官網和 Google Drive 上沒有看到這些檔案的授權聲明，著作權屬出題單位和 ICCAD CAD Contest 主辦單位。

## 其他檔案

- `MANIFEST.tsv`：官網每個檔案的名稱、大小、連結、存放位置、SHA-256、核對方式；沒收錄的檔案也列在裡面。
- `SHA256SUMS`：這個 repo 每個檔案的 SHA-256。用 `sha256sum -c SHA256SUMS` 核對。
