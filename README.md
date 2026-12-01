![Yihan Luo · Open-source AI systems, speculative decoding and inference](https://raw.githubusercontent.com/LUOseu/LUOseu/main/assets/upstream.svg)

**🟢 寻找实习机会 ing · Open to research & engineering internships**

我叫 Yihan Luo，做大模型推理和投机解码。我喜欢顺着一次 token 生成往下追：草稿模型能猜对几步？采样器做了多少无用功？优化最后能不能体现在请求延迟上？

**如果你的团队在做 LLM 推理、AI Infra 或多模态系统，欢迎聊聊。** [在 GitHub 留个言 ↗](https://github.com/LUOseu/LUOseu/issues/new?title=Internship%20opportunity)

## Merged upstream

**SGLang-Omni · 给语音合成采样器少做一道题**

MOSS-TTS 的混合 batch 里，有些行的下一个 token 已经由倒计时决定，采样器却还会在 155,648 个候选上抽一次。我把抽样收窄到真正需要的行。1 行需要采样、7 行处于倒计时时，采样计算图回放在 Ascend 910B3 上快了 **3.06×**，在 RTX 4090 上快了 **1.57×**。另一组 Ascend 端到端测试中，SeedTTS-en 的平均请求吞吐提升 **3.32%**（1,088 条样本，并发 8）。[查看已合并 PR #4505 ↗](https://github.com/sgl-project/sglang-omni/pull/4505)

| 已合并的工作 | 我做了什么 |
| --- | --- |
| **NeMo Automodel** · [Parallel Reconsideration #4917](https://github.com/NVIDIA-NeMo/Automodel/pull/4917) | 在 EAGLE-3.1 训练中加入「在同一位置再想一步」的路径。让两条 rollout 沿同一条已记录的 token 序列前进，使每一步都对齐 teacher 标签。 |
| **NeMo Automodel** · [EAGLE-3 并行预计算 #4895](https://github.com/NVIDIA-NeMo/Automodel/pull/4895) | 把离线特征预计算分给多张卡。任务中断后可以换卡数继续，只补缺失的分片。 |
| **NeMo Automodel** · [MMFlash 训练 #4870](https://github.com/NVIDIA-NeMo/Automodel/pull/4870) | 让 Qwen3.5-4B 的单图草稿模型直接读取缓存的视觉特征，接通 MMFlash 训练、验证和 checkpoint 恢复。 |
| **SpecForge** · [Ascend 上的 EAGLE3.1 #1223](https://github.com/sgl-project/SpecForge/pull/1223) | 在 910B3 上跑通 Qwen3-30B-A3B 的特征采集、草稿模型训练和 SGLang 权重导出，并公开了复现步骤与 checkpoint。 |

[浏览我在外部仓库已合并的 PR ↗](https://github.com/pulls?q=is%3Apr+is%3Amerged+is%3Apublic+author%3ALUOseu+-user%3ALUOseu)

## 个人开源项目

- **[VelaDraft](https://github.com/LUOseu/VelaDraft)** · 把 DFlash、DSpark 等多模态草稿模型放进同一套训练与评测流程，可以复用采集的数据，也能比较不同训练环节的开销。[Benchmarks ↗](https://github.com/LUOseu/VelaDraft/blob/main/BENCHMARKS.md)
- **[eagle3-tree-sparse-flashattn](https://github.com/LUOseu/eagle3-tree-sparse-flashattn)** · 一个 PyTorch + Triton 的树稀疏 Attention 前向原型。共享前缀走稠密计算，分叉后只访问可见的块，跳过互不可见的 token 对。
