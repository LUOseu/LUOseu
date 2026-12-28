<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/compact-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/compact-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.svg">
  <img src="./assets/terminal-light.svg" width="100%" alt="Yihan Luo (@LUOseu) · CS undergraduate at Southeast University · Speculative decoding and multimodal inference · Open to research and engineering internships">
</picture>

I build **[VelaDraft](https://github.com/LUOseu/VelaDraft)** and **[Spec-Omni](https://github.com/LUOseu/spec-omni)** to speed up vision-language and speech models.

- **[SGLang-Omni #5243](https://github.com/sgl-project/sglang-omni/pull/5243)** — Implemented DSpark speech decoding in MLX C++ on Apple silicon.
- **[NeMo Automodel #4917](https://github.com/NVIDIA-NeMo/Automodel/pull/4917)** — Added Parallel Reconsideration to the EAGLE-3 training recipe.
- **[SpecForge #1224](https://github.com/sgl-project/SpecForge/pull/1224)** — Split long sequences across Ascend 910B3 NPUs for EAGLE3 training.
- **[TorchSpec #260](https://github.com/lightseekorg/TorchSpec/pull/260)** — Reduced peak GPU memory by checkpointing the MTP output projection in chunks.

<details>
<summary>7 more merged pull requests</summary>

<!-- recent-merges:start -->
<!-- recent-merges:end -->

- **[SGLang-Omni #4879](https://github.com/sgl-project/sglang-omni/pull/4879)** — Made MiniCPM-o’s DSpark decoder honor per-request seeds.
- **[SGLang-Omni #4505](https://github.com/sgl-project/sglang-omni/pull/4505)** — Skipped redundant text sampling in mixed MOSS-TTS batches.
- **[NeMo Automodel #4870](https://github.com/NVIDIA-NeMo/Automodel/pull/4870)** — Trained MMFlash from cached image features.
- **[NeMo Automodel #4895](https://github.com/NVIDIA-NeMo/Automodel/pull/4895)** — Made offline EAGLE-3 precomputation parallel and resumable.
- **[SpecForge #1223](https://github.com/sgl-project/SpecForge/pull/1223)** — Validated and documented EAGLE3.1 online training on Ascend 910B3.
- **[MOSS-VL #29](https://github.com/OpenMOSS/MOSS-VL/pull/29)** — Limited video replay memory by streaming frames through a bounded queue.
- **[AgentCompass #563](https://github.com/open-compass/AgentCompass/pull/563)** — Updated scheduler state and cleared the transfer journal in one atomic write.

</details>

<p align="center"><sub><a href="https://github.com/search?q=is%3Apr+is%3Amerged+author%3ALUOseu+is%3Apublic+-user%3ALUOseu&amp;type=pullrequests">View all merged upstream pull requests ↗</a></sub></p>

<!-- Terminal layout inspired by https://github.com/nisarg1212. All source code, portrait data and statistics here are specific to LUOseu. -->
