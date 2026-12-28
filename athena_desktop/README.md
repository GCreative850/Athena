# Athena Local

This optional interface uses OpenUltron's session store, file permissions and redaction utilities. The original Ultron launcher, HUD and Android app are unchanged.

1. Install Python 3.11–3.13 with SQLite. No pip packages required.
2. Run **Start Athena.command** on Mac or **Start Athena.cmd** on Windows. On Linux run `python3 athena_desktop/install.py`. Each launch refreshes the runtime under `~/.athena-local/runtime` and opens a loopback-only browser tab. Keep the launcher open, then choose Quit to stop it.
3. For local generation install [Ollama](https://ollama.com/download), open it and run `ollama pull qwen2.5:1.5b` once. Select Model → Refresh. The 3b and 7b variants are optional. No cloud model credentials are read. Before setup, notes and tasks work independently.
4. To personalize before installation, create an untracked `athena_desktop/personal.json` with e.g. `{"name":"friend","projects":{"Work":"Help me plan projects."}}`. After installation edit the copy in the runtime's athena_desktop folder and restart. The installer preserves the installed profile.

The app keeps the latest 20 messages per project and separate notes on this computer. Disk storage is not encrypted by the app. Avoid saving secrets. Recent messages and up to 1,600 characters of notes go to local Ollama. Clearing chat keeps notes. No timed alerts, background monitoring, remote access or device control. The local model can still generate heat. Uninstall by removing the runtime folder. Back up history.sqlite and notes.json before removing any user data.

Test with `python3 -S athena_desktop/test_app.py`. The tests stub inference.

## Optional NVIDIA cloud mode

Use **Model → Test & connect** with an NVIDIA Build key. This sends a small test prompt to NVIDIA and switches to hosted Llama 3.3 70B only on success. Ollama is optional. Usage limits and provider terms apply. The browser keeps the key in memory for this tab and sends it to the loopback process for each cloud request. The app does not save the key. Disconnect or reload to return to local mode.

By default the model receives Athena's generic instructions and your current question. Check project context to include the active profile, up to 1,600 characters of notes and six recent messages (up to 650 characters each). That option resets when switching projects. Local history can include both local and cloud messages. Avoid sending sensitive information. External model responses are plain text, never executed.
