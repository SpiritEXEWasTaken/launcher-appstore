# CleanMyVR launcher app store

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Mostly coded by Claude Code](https://img.shields.io/badge/mostly%20coded%20by-Claude%20Code-D97757)
![Last commit](https://img.shields.io/github/last-commit/SpiritEXEWasTaken/launcher-appstore)

> [!WARNING]
> **Mostly coded by Claude Code.** This project was written mostly by an AI coding assistant and only lightly reviewed by a human. The CleanMyVR launcher downloads and installs apps from this list, so check each entry before you trust it.

The list of recommended apps in the [CleanMyVR](https://github.com/SpiritEXEWasTaken/CleanMyVR)
launcher's **Store** tab. The launcher downloads `catalog.json` from here (at most once a day), so a
change here reaches every launcher without a new launcher release. If the download fails, the launcher
uses the copy it was built with.

The Store installs and updates each app straight from its own releases, like Obtainium. Nothing is
hosted here; this repo is just the list.

## Suggest an app

Open an issue or a pull request that adds an entry to `catalog.json`. A good pick:

- works on Meta Quest (say how you tested it)
- is free, and its APKs are published as GitHub/GitLab/Codeberg releases, on F-Droid, or at a stable
  "latest APK" link
- **doesn't download or link to pirated games, ROMs or other copyrighted content**

## Entry format

```json
{
  "url": "https://github.com/redphx/better-xcloud-android",
  "name": "Better xCloud",
  "description": "One line that tells people what it's for",
  "hint": "quest",
  "pkg": "com.redphx.betterxc"
}
```

| Field | Required | What it does |
| --- | --- | --- |
| `url` | yes | A GitHub/GitLab/Codeberg/Gitea repo, an `f-droid.org/packages/<app>` page, or a direct "latest APK" link |
| `direct` | no | A link that always downloads the latest APK; then `url` can be the app's normal web page. Updates show when the link points at a new file |
| `name` | yes | Shown on the Store card |
| `description` | yes | One line under the name |
| `hint` | no | Text that's in the right APK's file name, for projects that publish several APKs per release |
| `pkg` | no | The Android package name, so the Store can show "Installed" / "Update" before you install through it |

Every push and pull request runs `scripts/validate.py`, which checks the JSON and each entry.
