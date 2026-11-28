from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

SITES = [
    ("GitHub", "https://github.com/{}"), ("GitLab", "https://gitlab.com/{}"), ("Reddit", "https://www.reddit.com/user/{}"),
    ("X", "https://x.com/{}"), ("Instagram", "https://www.instagram.com/{}/"), ("TikTok", "https://www.tiktok.com/@{}"),
    ("YouTube", "https://www.youtube.com/@{}"), ("Twitch", "https://www.twitch.tv/{}"), ("Pinterest", "https://www.pinterest.com/{}/"),
    ("Medium", "https://medium.com/@{}"), ("DEV Community", "https://dev.to/{}"), ("Hacker News", "https://news.ycombinator.com/user?id={}"),
    ("Keybase", "https://keybase.io/{}"), ("Codeberg", "https://codeberg.org/{}"), ("Replit", "https://replit.com/@{}"),
    ("Flickr", "https://www.flickr.com/people/{}"), ("SoundCloud", "https://soundcloud.com/{}"), ("Behance", "https://www.behance.net/{}"),
    ("Dribbble", "https://dribbble.com/{}"), ("Vimeo", "https://vimeo.com/{}"), ("About.me", "https://about.me/{}"),
    ("Product Hunt", "https://www.producthunt.com/@{}"), ("Hugging Face", "https://huggingface.co/{}"), ("Kaggle", "https://www.kaggle.com/{}"),
    ("Docker Hub", "https://hub.docker.com/u/{}"), ("npm", "https://www.npmjs.com/~{}"), ("PyPI", "https://pypi.org/user/{}/"),
    ("WordPress", "https://wordpress.com/{}"), ("Tumblr", "https://{}.tumblr.com"), ("Patreon", "https://www.patreon.com/{}"),
    ("Ko-fi", "https://ko-fi.com/{}"), ("Buy Me a Coffee", "https://www.buymeacoffee.com/{}"), ("Mastodon.social", "https://mastodon.social/@{}"),
    ("Bluesky", "https://bsky.app/profile/{}.bsky.social"), ("Telegram", "https://t.me/{}"), ("Steam Community", "https://steamcommunity.com/id/{}"),
    ("Chess.com", "https://www.chess.com/member/{}"), ("Roblox", "https://www.roblox.com/user.aspx?username={}"), ("Last.fm", "https://www.last.fm/user/{}"),
    ("Letterboxd", "https://letterboxd.com/{}/"), ("Goodreads", "https://www.goodreads.com/{}"), ("MyAnimeList", "https://myanimelist.net/profile/{}"),
    ("Strava", "https://www.strava.com/athletes/{}"), ("Linktree", "https://linktr.ee/{}"), ("Gravatar", "https://gravatar.com/{}"),
    ("Instructables", "https://www.instructables.com/member/{}/"), ("Kik", "https://kik.me/{}"), ("Rumble", "https://rumble.com/user/{}"),
    ("Odysee", "https://odysee.com/@{}"), ("Gitee", "https://gitee.com/{}"), ("SourceHut", "https://sr.ht/~{}"),
]

TIMEOUT_SECONDS = 12

def check_site(site, template, username):
    url = template.format(quote(username, safe=""))
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; UsernameProfileChecker/1.0)"})
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return site, response.status, response.geturl(), None
    except HTTPError as error:
        return site, error.code, error.geturl(), None
    except (URLError, TimeoutError, OSError) as error:
        return site, None, url, str(getattr(error, "reason", error))

def main():
    print("Username Profile Check Tool (Only open-source sites)")
    while True:
        try:
            username = input("\nTarget username (for quit press q): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        if username.lower() in {"q", "quit", "exit"}:
            print("Exiting.")
            break
        if not username:
            print("Username wont be a empty.")
            continue
        print(f"\n{username!r} for {len(SITES)} site is being checking...\n")
        with ThreadPoolExecutor(max_workers=8) as pool:
            futures = [pool.submit(check_site, site, template, username) for site, template in SITES]
            results = [future.result() for future in as_completed(futures)]

        order = {name: index for index, (name, _) in enumerate(SITES)}
        results.sort(key=lambda result: order[result[0]])
        for site, status, url, error in results:
            if status is None:
                print(f"[ERROR] {site:<18} {error} | {url}")
            else:
                label = "POSSIBLE PROFILE" if 200 <= status < 300 else "RESPONSE"
                print(f"[{label} {status}] {site:<18} {url}")
        print("\nNote: An HTTP 200 status does not definitively prove that the profile belongs to this user; some sites may return a 200 status even for profiles that do not exist.")


if __name__ == "__main__":
    main()
