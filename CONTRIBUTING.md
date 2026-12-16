# Contributing · 参与维护

Corrections, new navigation papers and small reproducible examples are welcome. An issue with a source link is enough to start. English and Chinese are both welcome.

欢迎纠错、推荐论文和补充小型可复现实例。可以直接在 Issues 里附原始来源和说明，中文或英文均可。

## Suggest a paper · 推荐论文

- Give the full title, venue, conference year, task and primary URL. Label workshop papers and preprints explicitly. Consolidate multiple versions of the same paper.
- Link an author repository, dataset or project page if available. Leave the resource field empty if uncertain. Describe any access restrictions.
- Add one concrete reading question or technical distinction in each language. Explain the goal and success rule before contrasting scores.

请给出完整题名、会议年份、任务、论文原文和作者资源页。区分主会、研讨会和预印本，同一工作只保留一条记录。补充值得关注的技术差异，避免跨协议比较分数。

## Send a patch · 提交修改

1. Edit [catalog.csv](catalog.csv) as UTF-8 CSV. Quote fields containing commas. Use a unique short name and HTTPS URLs. Reuse task tags where possible.
2. Update the matching sections and counts in [English](README.md) and [中文](README.zh-CN.md). Keep dates, URLs and notes aligned with the CSV.
3. Run `python nav.py check` and `python -m unittest -v` from the repository root. Check changed links manually. Describe the change and the evidence in your pull request.

请同步更新数据表和两份索引，在项目根目录运行校验与单元测试，并手工打开变更的链接。在 PR 里说明修改依据。

Only contribute original text or material you may distribute under [MIT](LICENSE). Link to third-party assets at their source. Do not upload restricted datasets, papers, model weights, credentials or private logs.

仅提交有权按 MIT 许可发布的内容。论文、数据和权重请链接至原始来源。请勿上传受限资源、凭据或私人日志。
