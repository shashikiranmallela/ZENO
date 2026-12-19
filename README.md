# ZENO Relay · Voice control for Windows 11

Use voice or text to navigate your existing browser, move the pointer, ask about a visible window, or continue a conversation in your preferred language. ZENO is an independent, MIT-licensed desktop assistant for people looking for a free-tier, voice-driven alternative to Skydive. It uses personal cloud API keys. It has no affiliation with OpenAI.

> **Try it** with five tabs open in Chrome. Say “Open the fifth tab.” Then say “In a new tab, search for WhatsApp and open it.” ZENO sends Ctrl+5, then Ctrl+T and navigates to WhatsApp Web in your browser profile. You sign in yourself if needed.

## Dashboard and continuous chat

Open **Dashboard** on the floating bar. Choose **Voice** to select Automatic, Telugu, Hindi, Hinglish or another language. For hands-free conversation select **Chat only** and press **Listen** once. Ask a question, pause briefly and follow up with “Make it shorter.” Responses appear as text. Switch to **Assistant** for desktop commands. Changing modes stops the mic and starts a fresh context. **Connections** shows which provider keys are configured. **Activity** lists recent messages. Never share the dashboard URL.

| Capability | How it works |
| --- | --- |
| Multilingual input | 230 language and script choices plus Automatic. 110 choices map to Whisper language hints including variants. Others require Gemini for speech. Availability and accuracy vary. |
| Quick commands | ZENO’s phrase matcher handles exact local commands for scrolling, Calculator and opening Chrome where examples exist. English has additional built-in commands. Other wording uses the planner. |
| Follow-ups | Six recent action or answer records in memory. Chat only restricts the model to answers, with no screen capture or desktop actions. |
| Privacy | Microphone and screen sharing start off. Server listens only on loopback. No built-in analytics, external dashboard hosting or account server. Speech, requests and optional images go to configured providers. |

[Voice, chat and privacy guide](docs/VOICE.md) · [Windows release guide](docs/PUBLISH.md)

## Start in three steps

1. Extract the ZIP into a permanent user-writable folder. Close any older ZENO. Double-click **install.bat** once. The installer uses Python 3.11 x64 and offers to install it with WinGet if missing. Keep the folder after installation.
2. Open **ZENO Relay** from the desktop or Start menu. **run.bat** also launches it with a console. Open **Keys** and add [Groq](https://console.groq.com/keys) for voice and text and [Gemini](https://aistudio.google.com/apikey) for visual tasks. Previously saved ZENO Online keys are reused.
3. Select your mic and click **Listen** once. Choose **Screen** only if you want to share window images with Gemini. Click your target app and speak. Leave a short pause between instructions. **F9** stops new actions, clears conversational context and mutes.

If you have a Windows app artifact from GitHub Actions, extract the entire artifact and double-click **ZENO-Relay.exe** instead of installing Python. Keep the companion folder beside it.

## What you can say

| Request | Behavior |
| --- | --- |
| Open YouTube → search for Doomsday → play the second video | Reuses the current tab, then looks for a visible link |
| Go back → open tab five → open the last tab | Browser navigation and tab selection |
| Search for WhatsApp and open it in a new tab | Goes directly to the known destination |
| Move the mouse to Search → click that | Moves the physical cursor, then acts at its position |
| Scroll down → a bit more | Repeats a recent scroll |
| Explain this error | Sends a window image to Gemini with Screen enabled |
| Open calculator → calculate 22 plus 2 | Local Windows keyboard actions |
| Type Hello in Notepad | For dictation focus Notepad first and say “Type Hello” |

## How it works

Local speech detection sends short clips for transcription. The command interpreter separates destinations, tab positions and follow-up actions before text search. More complex phrasing can use a JSON planner with the current app, last search and six recent action records. Context expires after five minutes of inactivity. Windows accessibility labels come before visual lookup. No training on your PC or continuous video upload.

**Limits.** English speech and visible controls work best with English Windows and Chrome. Ctrl+1 through Ctrl+8 require existing tabs. Ctrl+9 selects the last tab. Higher exact positions use the visible horizontal accessibility tab strip and may fail on vertical, grouped or hidden tabs. Tab activation, site loading and clicks cannot always be verified. A missing tab may leave the current page selected. Network conditions and service quotas affect latency. There is no general undo or guarantee of unrestricted automation.

**Safety.** Ordinary navigation, tab closing, supported dictation and recognized low-risk targets skip confirmation. Sensitive or unidentified clicks can still ask for F7. The app does not implement direct file deletion. Site content and control names can be misleading. Keep private and financial pages closed. Avoid other voices near the mic. F9 cannot reverse sent inputs or recall an upload. Screen sharing is separate from muting.

[Cloud setup and privacy](docs/PROVIDERS.md) · [Five-minute checks](docs/CHECKS.md) · [Publish a Windows build](docs/PUBLISH.md)

## License and maintainer

Maintained by **Mallela Shashi Kiran**. See the [MIT license](LICENSE) and [dependency notes](NOTICE.md).
