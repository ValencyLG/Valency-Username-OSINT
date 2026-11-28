# Username Profile Checker

**A Multi-Platform Public Profile Availability Checker**

Username Profile Checker is a lightweight Python tool that checks whether a username returns a potentially available public profile page across multiple platforms.

It uses predefined profile URL patterns and concurrent HTTP requests to check multiple platforms efficiently.

## Features

- Checks 50 predefined platforms
- Concurrent requests using `ThreadPoolExecutor`
- Configurable request timeout
- URL-safe username handling
- HTTP status code reporting
- Network error handling
- Results displayed in a consistent platform order
- No external Python dependencies

## Supported Platforms

The tool currently checks platforms including:

- GitHub
- GitLab
- Reddit
- X
- Instagram
- TikTok
- YouTube
- Twitch
- Pinterest
- Medium
- DEV Community
- Hacker News
- Keybase
- Codeberg
- Replit
- SoundCloud
- Behance
- Dribbble
- Hugging Face
- Kaggle
- Docker Hub
- PyPI
- Telegram
- Steam Community
- Roblox
- Chess.com
- Letterboxd
- MyAnimeList
- Strava
- Bluesky

And additional platforms.

## Requirements

- Python 3.8 or newer
- Internet connection

All modules used by the project are included in the Python standard library.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Navigate to the project directory:

```bash
cd YOUR-REPOSITORY
```

## Usage

Run the script:

```bash
python username_checker.py
```

Enter the username when prompted.

To exit the program, enter:

```text
q
```

## Result Information

The tool displays different labels depending on the HTTP response.

| Result | Meaning |
|---|---|
| `POSSIBLE PROFILE` | The server returned an HTTP 2xx response |
| `RESPONSE` | The server returned another HTTP status code |
| `ERROR` | A network error or timeout occurred |

**Important:** An HTTP 200 response does not prove that a profile exists or belongs to the searched user. Some platforms return successful responses for missing profiles, redirects, login pages, or generic pages.

Results should always be verified manually.

## Technical Details

- HTTP requests are handled using Python's `urllib`.
- Concurrent execution is handled using `ThreadPoolExecutor`.
- Maximum worker count: `8`
- Request timeout: `12 seconds`
- Usernames are URL-encoded before being inserted into profile URLs.

## Limitations

- Platform URL structures may change.
- Some platforms may block automated requests.
- HTTP responses can produce false positives.
- Redirects may lead to generic or unrelated pages.
- The tool does not authenticate with platforms.
- The tool does not verify account ownership.
- Results depend on platform availability and network conditions.

## Responsible Use

This project is intended for educational purposes and authorized checks of your own usernames or usernames you have permission to check.

- Respect platform terms of service.
- Do not use the tool for harassment, stalking, impersonation, or unauthorized profiling.
- Avoid excessive requests.
- Do not treat results as verified personal identity information.

## Author

Valency
