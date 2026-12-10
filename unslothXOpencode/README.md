Voici une version courte, nette et sans bloc de code imbriqué qui casse l'affichage :

# Unsloth (Windows) + OpenCode (Ubuntu) over LAN

Run **Unsloth** on a Windows host (`PC 1`) and use it from **OpenCode** on an Ubuntu client (`PC 2`) over LAN with full `120K` context window visibility.

## Setup Overview

* **Host (`PC 1` - Windows):** NVIDIA RTX 5060 Ti (16 GB VRAM) running Unsloth
* **Model:** `unsloth/Qwen4-35B-A3B-GGUF` (`UD-IQ1_M`) — `120,000` context length (full VRAM)
* **Client (`PC 2` - Ubuntu):** OpenCode (`@ai-sdk/openai-compatible`)

---

## 1. Windows Host (`PC 1`)

1. Open **Unsloth**, load `unsloth/Qwen4-35B-A3B-GGUF` (`UD-IQ1_M`), and set context length to `120000`.
2. Go to **Settings → API → Remote & LAN**, set a **Remote password**, then click **Start** on **LAN access**.
3. Note the LAN address (e.g., `[http://192.168.1.61:8888](http://192.168.1.61:8888)`).
4. Go to **Settings → API**, create an API key, and copy it (`sk-unsloth-...`).
5. Ensure Windows Firewall allows inbound TCP traffic on port `8888` (Private network).

---

## 2. Ubuntu Client (`PC 2`)

Verify connectivity and get the exact model ID:

```bash
curl -H "Authorization: Bearer YOUR_UNSLOTH_API_KEY" http://192.168.1.61:8888/v1/models

```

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
        "apiKey": "YOUR_UNSLOTH_API_KEY"
      },
      "models": {
        "unsloth/Qwen4-35B-A3B-GGUF": {
          "name": "Qwen4-35B-A3B (UD-IQ1_M)",
          "limit": {
            "context": 120000,
            "output": 16384
          }
        }
      }
    }
  }
}

```

> Setting `"limit.context": 120000` enables real-time context usage tracking in OpenCode and triggers compaction before exceeding your 16 GB VRAM budget.

---

## 3. Run

Launch `opencode`, open `/models`, and select **Qwen4-35B-A3B (UD-IQ1_M)** under **Unsloth (Windows RTX 5060 Ti)**.
