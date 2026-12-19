# ZENO Relay · Voice control for Windows 11

**[Download ZENO for Windows x64 ↓](https://github.com/shashikiranmallela/ZENO/releases/download/v1.0.0-beta.1/ZENO-Relay-Windows-x64.zip)** · 29.2 MB · [Beta release notes](https://github.com/shashikiranmallela/ZENO/releases/tag/v1.0.0-beta.1) · [Report a bug](https://github.com/shashikiranmallela/ZENO/issues/new)

ZENO is an open-source desktop assistant for Windows 11. Speak or type a request, then follow up in the same conversation. ZENO can navigate your existing browser, move the mouse, and explain a visible window when you enable screen sharing.

> **You** — Open YouTube.  
> **You** — Search for Doomsday.  
> **You** — Play the second video.  
> **You** — Go back.

Try these one at a time with Chrome focused. Wait for the results to load before selecting a video. Press **F9** to stop pending actions and mute the microphone.

## Get started

1. Download the Windows ZIP above and choose **Extract All**. Keep the extracted files together.
2. Open **ZENO-Relay.exe**. The packaged app includes Python.
3. Open **Keys**. Add a personal [Groq key](https://console.groq.com/keys) for speech and text. Add a [Gemini key](https://aistudio.google.com/apikey) for screen questions and visual targeting.
4. Choose **Assistant**, click **Listen** once and say “Open Calculator.” You can also type into the floating bar.

The beta is unsigned. AI features require internet access. Free-tier limits vary by provider. [Read about costs, fallback and privacy](docs/PROVIDERS.md).

## What to try

| Goal | Say or type |
| --- | --- |
| Switch tabs | “Open the fifth tab” with five tabs open |
| Open a site | “In a new tab, search WhatsApp and open it” |
| Move the pointer | “Move the mouse to the center” |
| Continue scrolling | “Scroll down” followed by “A bit more” |
| Understand an error | Enable **Screen** and ask “What does this error mean?” |
| Try Telugu | Choose Telugu under **Dashboard → Voice** and say “కాలిక్యులేటర్ తెరువు” |
| Ask a follow-up | In **Chat only**, ask “Why is the sky blue?” then “Explain it in Telugu” |

**Chat only** disables desktop actions and returns text replies. Switching modes resets conversation context and mutes the microphone. Press Listen again to resume.

## Is ZENO a Skydive alternative for Windows?

ZENO is an independent, MIT-licensed option for people who want voice and text control on Windows 11. It works with personal cloud API keys and has no affiliation with OpenAI. This beta supports a limited set of desktop actions. Recognition, response time and visual targeting depend on the provider, language and application.

## How ZENO handles your data

- **Voice** sends short speech clips to configured providers while listening. Nearby voices can trigger commands.
- **Screen** allows ZENO to send a window image to Gemini when needed. Overlapping content can be visible. Close private windows first.
- **Conversation** keeps six recent action or answer records for follow-ups. The planner can receive this context. Clear the visible history from **Activity → Clear session**.
- **Control** uses shortcuts and Windows accessibility information for routine actions. Check uncertain targets before approving. F9 cannot undo completed actions or recall uploads.

## Build and contribute

For source installation, use Python 3.11 x64 on Windows 11. Run `install.bat` once, then launch the desktop shortcut or `run.bat`.

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_online test_relay test_studio
```

If a command fails, include the exact phrase, selected language, active app, expected result and what happened. Remove private information and API keys before posting.

[Voice guide](docs/VOICE.md) · [Windows test checklist](docs/CHECKS.md) · [Build workflow](.github/workflows/windows.yml) · [MIT license](LICENSE) · [Dependency notices](NOTICE.md)

Maintained by [Mallela Shashi Kiran](https://github.com/shashikiranmallela).
