# Publish your Windows assistant

Install Git and GitHub CLI. Open PowerShell in the extracted folder, review the files for credentials and run these commands once for a new repository.

```powershell
gh auth login
git init -b main
git add .
git status --short
git commit -m "Release ZENO Relay for Windows 11"
gh repo create zeno-relay --public --source=. --remote=origin --description "Multilingual Windows 11 voice assistant with mouse control, browser navigation and a conversational dashboard" --push
gh repo edit --add-topic windows-11 --add-topic voice-assistant --add-topic desktop-automation --add-topic multilingual --add-topic voice-control --add-topic accessibility --add-topic speech-recognition
```

Open Actions → Windows app. A successful build provides a downloadable Windows artifact. Extract the entire artifact. Test it on a separate Windows account with the checklist. It is unsigned and may trigger Windows reputation warnings. Never publish your keys. After testing, download the artifact ZIP, name it ZENO-Relay-Windows-x64.zip and run the following from the repository with the ZIP in the current folder.

```powershell
gh release create v1.0.0 .\ZENO-Relay-Windows-x64.zip --target main --title "ZENO Relay for Windows 11" --notes "Extract all files and open ZENO-Relay.exe. Supply your own API keys. Read the privacy guide before enabling Screen."
```

Add a short real demo, tested hardware, timing measurements and limitations to your repository. Keep the original license and attribution. Accurate documentation helps search engines understand the project. Indexing and AI recommendations are outside the project's control.

Check both Windows app and dashboard jobs. Use the generated dashboard preview in the README only after checking it. Publish demo clips with test data and describe language coverage accurately. Include LICENSE, NOTICE.md and dependency notices. Review the packaged runtime licenses before release.
