# ASR（语音转文字）Provider 配置

pm-sum 的语音转写走**可配置 provider**，让用户按手头资源开箱即用。配置读取顺序：

1. **企业根 `.pm/config.json`** 的 `asr` 段（项目级，优先）
2. **`~/.pm/config.json`** 的 `asr` 段（全局默认）
3. 都没有 → 提示用户配置，或让用户手动转写后以文本方式喂给 pm-sum

## 配置格式

```json
{
  "asr": {
    "provider": "mimo | openai-whisper | funasr | local-cli | custom",
    "model": "MiMo-V2.5-ASR",
    "endpoint": "https://... 或本地地址",
    "api_key_env": "MIMO_API_KEY",
    "command": "可选：本地 CLI 转写命令模板，用 {input} {output} 占位"
  }
}
```

## 各 provider 处理方式

| provider | 方式 |
|----------|------|
| `mimo` / API 类 | 走 `endpoint` + `api_key_env` 提交音频，取回文本 |
| `openai-whisper` | Whisper API 或本地 whisper.cpp |
| `funasr` | 开源 FunASR（中文友好，轻量本地） |
| `local-cli` | 按 `command` 模板执行本地转写命令（如 `whisper {input} -o {output}`）|
| `custom` | 用户自定义命令/脚本 |

## 兜底

- 未配置或转写失败：**不阻塞**——提示用户"ASR 未配置/失败，请手动转写或粘贴文本"，pm-sum 照常处理文本部分。
- 转写结果同样要经 Phase 1 信息分级（会议转写里大量是讨论/待定，绝不直接当结论）。

> 保持轻量：不强绑任何一家。中文会议推荐 FunASR（本地开源）或 MiMo-ASR（若有端点）。
