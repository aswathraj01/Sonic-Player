# 🎧 Sonic Player

A Flutter music-player project for Android and the web, with a dark interface, YouTube IFrame playback, playlists, queue management and local storage.

## ✨ Project overview

- YouTube Data API integration and embedded IFrame playback.
- Riverpod state management and GoRouter navigation.
- SQLite-backed local data; the web build uses the SQLite WASM worker.
- Audio-service integration and media controls; platform playback behavior depends on the browser and Android environment.

## 🛠️ Tech stack

| Area | Technology |
| --- | --- |
| Application | Flutter / Dart (SDK constraint: ^3.8.0) |
| State and routing | Riverpod, GoRouter |
| Playback | YouTube IFrame player |
| Persistence | SQLite, shared preferences, Supabase client |
| Web hosting configuration | Firebase Hosting |

## 🚀 Local setup

Install Flutter with a compatible Dart SDK; for Android, install Android Studio/SDK and configure a device or emulator. For the web target, have Chrome available. Check your environment with `flutter doctor`.

```bash
git clone https://github.com/aswathraj01/Sonic-Player.git
cd Sonic-Player
python3 tools/init_env.py
```

On Windows, use `py -3 tools/init_env.py` instead if Python is installed. Alternatively, manually copy `.env.example` to `.env` **only if the destination does not already exist**. The optional helper uses only Python's standard library, never overwrites an existing configuration, and prints no configuration values.

Edit your local `.env` with your own client configuration:

| Variable | Purpose |
| --- | --- |
| YOUTUBE_API_KEY | Restricted YouTube Data API key |
| SUPABASE_URL | Your own Supabase project URL |
| SUPABASE_ANON_KEY | Public/anonymous client key, protected by appropriately configured row-level security |

**Important:** Flutter bundles `.env` as an asset. Client applications cannot conceal secrets from users. Never enter a service-role key, unrestricted private API credential or other server-side secret. The local file is gitignored; keep the example free of real credentials. Use only media you have the right to play through the supported player.

### Run

```bash
flutter pub get
flutter devices
flutter run -d chrome
# Or select your Android device/emulator from flutter devices:
flutter run -d <device-id>
```

For a release web build, use `flutter build web`. The repository includes Firebase Hosting configuration for the COOP/COEP headers required by the SQLite web worker; check equivalent headers when serving the build elsewhere. Building locally does not deploy anything.

## 🧪 Checks and testing

```bash
flutter analyze
flutter test
```

The Flutter test suite and real device playback should be checked in a configured Flutter environment. The environment setup helper has been tested with synthetic fixtures for creation, POSIX file permissions, missing template, preserving an existing file, dangling symlinks and invocation from another working directory. No live YouTube, Supabase, Firebase or playback tests were performed for this maintenance change.

## 📁 Source layout

```text
lib/core/          Theme and router
lib/domain/        Application entities
lib/presentation/  Screens and widgets
lib/services/      Service implementations
lib/main.dart      App initialization
test/              Flutter tests
tools/init_env.py  Optional local environment bootstrap
web/               Web entry point and assets
android/           Android configuration
```

This is a development project; platform capabilities and API access should be verified on your own target device before release.
