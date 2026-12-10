# Unsloth (Windows) + OpenCode (Ubuntu) over LAN

Run **Unsloth** on a Windows host (`PC 1`) and use it from **OpenCode** on an Ubuntu client (`PC 2`) over LAN with full context window visibility and auto-compaction.

## Setup Overview

* **Host (`PC 1` - Windows):** NVIDIA RTX 5060 Ti (16 GB VRAM) running Unsloth
* **Client (`PC 2` - Ubuntu):** OpenCode (`@ai-sdk/openai-compatible`)
* **Available Models:**
* `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF` (`UD-IQ1_M` — `116,224` VRAM-fit context)
* `unsloth/Qwen4-35B-A3B-GGUF` (`UD-IQ1_M`)
* `unsloth/diffusiongemma-26B-A4B-it-GGUF` (`Q6_K`)



---

## 1. Windows Host (`PC 1`)

1. Open **Unsloth**, load your target model, and set the context length to fit in VRAM (e.g., `116224`).
2. Go to **Settings → API → Remote & LAN**, set a **Remote password**, then click **Start** on **LAN access**.
3. Note the LAN address (`[http://192.168.1.61:8888](http://192.168.1.61:8888)`).
4. Go to **Settings → API**, create an API key, and copy it (`sk-unsloth-...`).
5. Ensure Windows Firewall allows inbound TCP traffic on port `8888` (Private network).

---

## 2. Ubuntu Client (`PC 2`)

### Store the API Key as an Environment Variable

Add the key to `~/.bashrc` and reload it:

```bash
echo 'export UNSLOTH_API_KEY="YOUR_UNSLOTH_API_KEY"' >> ~/.bashrc
source ~/.bashrc

```

### Verify Connectivity & Loaded Model

```bash
curl -H "Authorization: Bearer $UNSLOTH_API_KEY" http://192.168.1.61:8888/v1/models

```

### Configure OpenCode

Edit `~/.config/opencode/opencode.json` (`mkdir -p ~/.config/opencode && micro ~/.config/opencode/opencode.json`):

```json
{
  "$schema": "https://opencode.ai/config.json",
  "compaction": {
    "auto": true,
    "prune": true
  },
  "provider": {
    "unsloth-windows": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Unsloth (Windows RTX 5060 Ti)",
      "options": {
        "baseURL": "http://192.168.1.61:8888/v1",
        "apiKey": "{env:UNSLOTH_API_KEY}"
      },
      "models": {
        "huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF": {
          "name": "Huihui Qwen4-35B-A3B Abliterated (UD-IQ1_M)",
          "limit": {
            "context": 116224,
            "output": 16384
          }
        },
        "unsloth/Qwen4-35B-A3B-GGUF": {
          "name": "Qwen4-35B-A3B (UD-IQ1_M)",
          "limit": {
            "context": 116224,
            "output": 16384
          }
        },
        "unsloth/diffusiongemma-26B-A4B-it-GGUF": {
          "name": "DiffusionGemma 26B-A4B (Q6_K)",
          "limit": {
            "context": 32768,
            "output": 8192
          }
        }
      }
    }
  }
}

```

> Setting `"limit.context": 116224` matches Unsloth's `vram_fit_context_length` and triggers auto-compaction around ~86% (`context - output`) before spilling out of your 16 GB VRAM.

---

## 3. Run

1. Make sure the desired model is **loaded** in Unsloth on `PC 1`.
2. Launch `opencode` on `PC 2`, open `/models`, and select the matching model under **Unsloth (Windows RTX 5060 Ti)**.