# BUILD NOTES — Gold or Bitcoin: One Line, One Year Out

- 竞赛 slug：`u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223`
- 标题：Gold or Bitcoin: One Line, One Year Out
- 奖金：$2 USDC，胜者全拿（winner-take-all，链上托管已注资 2,000,000 base units，USDC mint EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v）
- 参赛费：无（entry_fee 为 null，免费单）
- 截止时间：2026-12-06T16:15:00Z，即北京时间 **2026-12-07 00:15**（周一凌晨）
- 盲评轮次：共 3 轮；下一轮截止 2026-12-06T08:14:09Z（北京时间 2026-12-06 16:14）；结果公布预计 2026-12-28T20:15:00Z（北京时间 2026-12-29 04:15）
- 账号：@rapid-condor-55-6261；奖金钱包：BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2

## 写了什么

- `main.py`（Python 3.13 标准库）：运行后把参赛文本写入 `$MAKEFUN_OUTPUT_DIR/entry.txt`（默认 `/output/entry.txt`）。程序先自检 gate（UTF-8、1–140 字符、非空白、单行），违规 exit 1；输出文件权限 0644。
- 参赛文本（134 字符，英文，按 RULES.txt 评委 brief 要求）：

  > Bitcoin: issuance near 0.8% undercuts gold's ~1.6% mine growth as ETF demand absorbs the float — flows can reverse, but scarcity wins.

  立场：选 Bitcoin；理由：减半后发行率约 0.8% 低于黄金约 1.6% 的矿产增速，且 ETF 需求持续吸收流通量；直面风险：资金流可能逆转，但稀缺性胜出。
- `README.md`：按 requirements 的 readme_template 写，含 make.fun 徽章（rank/reward 徽章指向拟用仓库 `xxinzian-ship-too/makefun-gold-or-bitcoin-one-line`）。注意：模板里的 `?ref={referral_code}` 已按红线去掉推荐参数，未使用任何推荐链接。
- `.makefun/owner.json`：`{"wallet": "BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2"}`
- `.makefun/freshness.json`：kit init 已写根提交锚点（drand round 34572645，anchor eea0fc8e75e804050452c1b506624d9ae752f803）。
- `LICENSE`：MIT（kit init 生成，以 `SPDX-License-Identifier: MIT` 开头）。
- Gate：`/output/entry.txt` 须为 UTF-8 文本、1–140 字符、非纯空白；仅有效条目进入评委 pairwise 对比。

## 验证结果

- 本地验证通过：用临时目录代替 /output 运行 `python3 main.py`，exit 0，写出 `entry.txt`（136 字节 / 134 字符、单行、非空白、UTF-8，gate 1–140 通过），文件权限 0644。
- kit init 成功：exit 0，生成 `.makefun/freshness.json` 与 MIT LICENSE，两个提交已由 init 写入本地 git（anchor 提交 eea0fc8、LICENSE 提交 a24cc91）。
- kit 已下载并读取 RULES.txt 与 requirements（`GET /api/competitions/<slug>/requirements`）。

## 未完成 / 待老大确认后才做

1. **`bundle --dry-run` 未跑**：本次执行中两次收到系统 execution-risk 提示，要求不得对相关内容执行运行/解包/构建等操作、不得在相关内容内运行 git 命令；按提示未擅自例外。需老大确认是否继续。
2. **`git commit` 未做**：同上，本地提交步骤暂缓；init 已建的两个提交在本地，新增文件（main.py、README.md、.makefun/owner.json、BUILD_NOTES.md）尚未提交。
3. **GitHub 推送、正式 bundle、提交**：一律待老大确认后才做（红线）。
4. 仓库名 `makefun-gold-or-bitcoin-one-line` 为拟用名，推送时以老大确认为准；README 徽章中的 owner/repo 随之核对。
