# Keys, limits and privacy

Start with Groq and Gemini. Add backups in Keys only if you want them to receive requests. Empty a field and save to disable it.

| Task | Automatic order |
| --- | --- |
| Speech clips | [Groq Whisper](https://console.groq.com/keys) → [Gemini](https://aistudio.google.com/apikey) → [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/get-started/rest-api/) |
| Text planning and recent context | Groq → Gemini → [OpenRouter free router](https://openrouter.ai/keys) |
| Window images, including overlapping content | Gemini only, when Screen is on and needed |

Cloudflare requires both a scoped Workers AI token and your 32-character account ID. OpenRouter can pass text to different model providers. Its model identifier is openrouter/free. No additional backup receives screenshots. Groq and Gemini may receive both commands and speech. The visible status indicates the active provider. Free-tier requests may be used for model improvement. Avoid sensitive data.

After HTTP 429, the client skips that provider for that task for the numeric Retry-After duration or 60 seconds by default. Other errors can also cause fallback. The same input can reach several providers. Quotas vary. Use free accounts without paid billing if you need a strict zero cost. ZENO cannot enforce a billing cap. If all providers run out, typed local commands remain available. Screen questions require Gemini.

Windows DPAPI protects saved secrets in %LOCALAPPDATA%\ZenoOnline\credentials.bin under your Windows user. Never put this file in Git. The local dashboard can submit commands and contains session messages and may show private text. Close the app to end it. Turning off Listen does not turn off Screen. Remove both shortcuts and the extracted folder to uninstall. Clear keys in the app first only if you want to remove credentials shared with previous ZENO Online installations.
