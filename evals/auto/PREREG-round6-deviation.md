# 第六轮预登记的偏离记录

2026-12-05 08:5x JST，冒烟测试时发现 gemini-3.1-pro-preview 配额已用尽（HTTP 429，“exceeded your current quota”），gemini-4-neon 同样不可用。评分员改为 **gemini-3.8-flash**（同一家、更小的模型）。这是在任何一份正式评分产生之前做的改动；判定标准 P1–P5 不变。

2026-12-05 09:1x JST，跑到一半 gemini-3.8-flash 的免费额度（每模型每天请求数）用尽。剩下的回答改为在 Gemini 的几个 flash 模型之间轮换评分（3.8-flash → 3.6-flash → 3.5-flash → 3-flash-preview → flash-latest → 2.5-flash → 3.1-flash-lite → 3.5-flash-lite，额度用尽就换下一个）。同一个场景、同一个第几次，新旧两份回答从同一个模型开始评，尽量配对。每份评分里记了用的是哪个模型（`_grader`）。判定标准 P1–P5 不变。

2026-12-05 09:1x JST，跑到一半 gemini-3.8-flash 的免费额度（每模型每天请求数）用尽。剩下的回答改为在 Gemini 的几个 flash 模型之间轮换评分（额度用尽就换下一个）。同一个场景、同一个第几次，新旧两份回答从同一个模型开始评，尽量配对。每份评分里记了用的是哪个模型（`_grader`）。判定标准 P1–P5 不变。
