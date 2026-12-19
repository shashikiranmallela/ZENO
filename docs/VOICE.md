# Using voice and conversation

1. Open ZENO Relay and choose Dashboard. Use Voice to pick a language. The choice persists locally. The text interface remains English.
2. In Chat only, press Listen once. Ask “Why does the sky look blue?” followed by “Explain that to a child” and “Say that in Telugu.” The model receives recent requests and replies. It cannot issue desktop tools in this mode. If voice is unavailable, type into the dashboard.
3. In Assistant mode, click the target window and say “Open YouTube”, “Search for Doomsday”, “Play the second video”. Keep the target visible. Use the floating bar for desktop tasks when the dashboard obscures the intended tab.
4. In Telugu, try “కాలిక్యులేటర్ తెరువు” and “కిందికి స్క్రోల్ చేయి”. To use mixed Hindi and English choose Hinglish. The planner is asked to answer in Roman letters. Local status messages are English.
5. Press F9 to stop. Activity → Clear session removes the visible session history and resets the next conversation. Closing the app ends the loopback dashboard. Saved API keys and language preferences remain.

## Limits

Voice is segmented on short pauses. The current model is not a live two-way audio stream. There is no synthesized voice reply, background training, long-term personal memory or guarantee that every language is understood. Change languages between utterances. Speak in short turns. Screen sharing is on demand and never required for text chat. Be careful around private content. Speech can be uploaded before any text-based privacy filter runs.

## Developer checks

Run `python -m unittest test_online test_relay test_studio` with dependencies installed. The separate dashboard workflow uses Playwright and Chromium to check submission, navigation, language selection and layout widths. These development dependencies are not installed by the desktop setup.

## Local speech shortcuts

After transcription, exact examples can bypass AI planning in English, Telugu, Roman Telugu, Hindi, Hinglish, Tamil, Kannada, Spanish, French, German, Portuguese, Japanese, Chinese, Italian, Russian and Arabic. Other wordings may need a model. Language options are preferences, not verified provider capabilities.
