"""Collect every built .cs3 into repo/ and generate plugins.json + repo.json.

To add another plugin: create its folder (with build.gradle.kts), then add an
entry to PLUGINS below. To publish an update, bump that entry's "version".
A plugin with a "file" key is shipped PREBUILT: the .cs3 is committed as-is
(no build.gradle.kts in its folder, so gradle never builds it).
"""
import json
import os
import shutil

REPO = "kararriyadh6/cs-ar"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/repo"

PLUGINS = [
    {
        "internalName": "ShabakatyCinemana",
        "name": "Shabakaty Cinemana",
        "iconUrl": "https://pbs.twimg.com/profile_images/1555882172178907136/jismNIAg_400x400.jpg",
        "version": 5,
        "tvTypes": ["Movie", "TvSeries", "Anime"],
        "language": "ar",
    },
    {
        "internalName": "CinemaBox",
        "name": "Cinema Box",
        "iconUrl": "https://cinema.albox.co/_next/image?url=%2Ficons%2Fapple-touch-icon.png&w=96&q=75",
        "version": 2,
        "tvTypes": ["Movie", "TvSeries", "Anime", "Cartoon"],
        "language": "ar",
    },
    {
        "internalName": "MeowTv",
        "name": "MeowTV",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icons/MeowTv.png",
        "version": 4,
        "tvTypes": ["Movie", "TvSeries", "Anime", "Cartoon"],
        "language": "en",
    },
    {
        "internalName": "Krmzy",
        "name": "قرمزي",
        "iconUrl": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRwTnAJOvyri3uHzHxjkEdlaBBKs8MAvIuJtFmCoo9u5qYiuFpHZjcl6tDi&s=10",
        "version": 1,
        "tvTypes": ["TvSeries", "Movie"],
        "language": "ar",
    },
    {
        "internalName": "Animewitcher",
        "name": "AnimeWitcher",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icon-lady.png",
        "version": 3,
        "tvTypes": ["Anime"],
        "language": "ar",
    },
    {
        "internalName": "CinemaPlus",
        "name": "Cinema Plus",
        "iconUrl": "https://play-lh.googleusercontent.com/45Zr4KXlCZ6N3wAMKa8xPvZ0u-x27a78QRW4l7FRxaegfBQ6qAocdXU8l9QYb5EpM3vSUpDU3yHMQCNzpSXBWw",
        "version": 4,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AnimeMovie"],
        "language": "ar",
    },
    {
        "internalName": "CartoonDub",
        "name": "كرتون مدبلج",
        "iconUrl": "https://play-lh.googleusercontent.com/kuFOkLUbmgW0_XMmdMSFvHAvxpzOLbn2OrvYATSnCusFyNgQp76UAW5hyWfGA4Oqo2u8IjQujmNkbncMf0avNYw=w480-h960-rw",
        "version": 7,
        "tvTypes": ["TvSeries", "Movie", "Anime", "Cartoon"],
        "language": "ar",
    },
    {
        "internalName": "CimaCloud",
        "name": "Cima Cloud",
        "iconUrl": "https://cima-cloud.com/images/logo.png",
        "version": 2,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AnimeMovie"],
        "language": "ar",
    },
    {
        "internalName": "MovieBoxProvider",
        "name": "MovieBox",
        "iconUrl": "https://img.utdstc.com/icon/dc7/59a/dc759aeb96e27c35acb29d74236106db8181ee6c6730c67002d710f1e54c2a1d:200",
        "version": 52,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "hi",
        "file": "MovieBox/MovieBoxProvider.cs3",
    },
    {
        "internalName": "Egydead",
        "name": "EgyDead",
        "iconUrl": "https://yt3.googleusercontent.com/ytc/AIdro_kgVTM6DJtx3tcS4gkPOOPnwFXKNhsrFyMRigWOlWomuQ=s900-c-k-c0x00ffffff-no-rj",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AsianDrama"],
        "language": "ar",
    },
    {
        "internalName": "Anim3rb",
        "name": "Anime3rb",
        "iconUrl": "https://images.anime3rb.com/favicon/apple-touch-icon.png",
        "version": 1,
        "tvTypes": ["TvSeries", "Anime"],
        "language": "ar",
    },
    {
        "internalName": "Anime-Phoenix",
        "name": "Anime Phoenix",
        "iconUrl": "https://yt3.googleusercontent.com/mBIIR5cqQC4Y-o7HaxbkJfs305X6tbHLSNPk6MRMCDJsH8xP0SfGhK-CBDpSmH95wSff9z99sg=s900-c-k-c0x00ffffff-no-rj",
        "version": 1,
        "tvTypes": ["TvSeries", "Anime", "Movie"],
        "language": "ar",
    },
    {
        "internalName": "Topcinema",
        "name": "Top Cinema",
        "iconUrl": "https://web8.topcinema.cam/wp-content/uploads/2023/05/cropped-icon-32x32.png",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "StarDima",
        "name": "ستارديما",
        "iconUrl": "https://stardima.app/logo.png",
        "version": 15,
        "tvTypes": ["Movie", "TvSeries", "Anime", "Cartoon", "AnimeMovie"],
        "language": "ar",
    },
    {
        "internalName": "Yacintv",
        "name": "Yacine TV",
        "iconUrl": "https://yt3.googleusercontent.com/ulm35tweg3do5istps0TgCjMmJSVczGUL2NIrXMwI1DDRi5ty29BIzQSUHVgqZN5CSo1PHhiA6M=s900-c-k-c0x00ffffff-no-rj",
        "version": 1,
        "tvTypes": ["TvSeries", "Live", "Movie"],
        "language": "ar",
    },
    {
        "internalName": "OhLive",
        "name": "OhLIVE",
        "iconUrl": "https://logo.twoapistack.work/img/topics/hot_now.png",
        "version": 1,
        "tvTypes": ["Live"],
        "language": "ar",
    },
    {
        "internalName": "Vodu",
        "name": "VODU",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icons/Vodu.png",
        "version": 2,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "AnimeSlayer",
        "name": "أنمي سلاير",
        "iconUrl": "https://imgs.search.brave.com/HEQ0yh4UMc8dkTZOs7RRAz7s0pOVz2QlPCK5IZPWQvI/rs:fit:32:32:1:0/g:ce/aHR0cDovL2Zhdmlj/b25zLnNlYXJjaC5i/cmF2ZS5jb20vaWNv/bnMvMGRiZTMwOWQw/YmFkMjg2NGM0YmE0/MWNiMzYzMzhjZmVk/Nzc4MTNkZTRkYjg3/ODU1MTM5NDM3Yjlh/NmMzZDNjMS9hbmlt/ZS1zbGF5ZXIubmV0/Lw",
        "version": 3,
        "tvTypes": ["TvSeries", "Anime", "Movie"],
        "language": "ar",
    },
    {
        "internalName": "ArabSeed",
        "name": "عرب سيد",
        "iconUrl": "https://imgs.search.brave.com/2yK7USwCO2MiQEiKCHFGOeQ4xzP3W1tf7-sgiiu-irc/rs:fit:32:32:1:0/g:ce/aHR0cDovL2Zhdmlj/b25zLnNlYXJjaC5i/cmF2ZS5jb20vaWNv/bnMvMDM4ZTE3ZDUw/YTQ3ZTkzNDBlZWQ5/YWU4MDU4OWY0YjM4/NDI1OTk1OGYwNDVk/YWZiNThhYjFiOGI0/MTlhY2UwYi9hcmFi/c2VlZC5jb2xsZWdl/Lw",
        "version": 3,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AsianDrama"],
        "language": "ar",
    },
    {
        "internalName": "Wecima",
        "name": "Wecima",
        "iconUrl": None,
        "version": 3,
        "tvTypes": ["Movie", "TvSeries", "Anime"],
        "language": "ar",
    },
    {
        "internalName": "OscarTv",
        "name": "Oscar TV",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icons/OscarTv.png",
        "version": 3,
        "tvTypes": ["Movie", "TvSeries", "Anime", "TvChannel"],
        "language": "ar",
    },
    {
        "internalName": "Faselhd",
        "name": "FaselHD",
        "iconUrl": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ03aoQBNDy_Hkm5MUGGvluPvK7To7BdGiSnzQn7WJ3fQ&s=10",
        "version": 3,
        "tvTypes": ["TvSeries", "Movie"],
        "language": "ar",
    },
    {
        "internalName": "MyCimaProvider",
        "name": "MyCima",
        "iconUrl": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTxoF3lscri32oVf0iQlhbjFEoUn2xg3OmQIx4wYdDmqw&s",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AsianDrama"],
        "language": "ar",
    },
    {
        "internalName": "Aflaam",
        "name": "Aflaam",
        "iconUrl": "https://aflaam.com/style/assets/images/logo.png",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "3isk",
        "name": "قصة عشق",
        "iconUrl": "https://3esk.onl/wp-content/uploads/2021/01/3isk-logo.png",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "Akwam",
        "name": "Akwam",
        "iconUrl": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ2vuGLv4zY3XpoN2jza2unCQ95xFfypfe-h3k3xteMbGxl7taw-ziXyNg&s=10",
        "version": 3,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "Alooytv",
        "name": "AlooyTv",
        "iconUrl": "https://fitnur.com/uploads/avatars/c5ae8dadf88bcea9549657ec451a1563.jpg",
        "version": 1,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "VioLa",
        "name": "Vio-La",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icons/VioLa.png",
        "version": 2,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "Cee",
        "name": "Cee",
        "iconUrl": None,
        "version": 1,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "StreamPlay",
        "name": "StreamPlay",
        "iconUrl": None,
        "version": 687,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "en",
        "file": "StreamPlay/StreamPlay.cs3",
    },
    {
        "internalName": "AnimeDay",
        "name": "أنمي داي",
        "iconUrl": "https://www.anime-day.com/favicon.ico",
        "version": 25,
        "tvTypes": ["Anime", "TvSeries", "Movie", "Cartoon"],
        "language": "ar",
    },
    {
        "internalName": "AnimeRift",
        "name": "أنمي رِفت (AnimeRift)",
        "iconUrl": "https://www.anime-rift.com/logo.png",
        "version": 4,
        "tvTypes": ["Anime", "AnimeMovie", "OVA", "TvSeries", "Movie", "Cartoon"],
        "language": "ar",
    },
    {
        "internalName": "WitAnime",
        "name": "ويت أنمي (WitAnime)",
        "iconUrl": "https://witanime.site/favicon.ico",
        "version": 23,
        "tvTypes": ["Anime", "AnimeMovie", "OVA", "TvSeries", "Movie", "Cartoon"],
        "language": "ar",
    },
    {
        "internalName": "DramaWorld",
        "name": "DramaWorld",
        "iconUrl": "https://github.com/mehdigm4life/mehdigm-stream/raw/refs/heads/main/build/DramaWorld.png",
        "version": 3,
        "tvTypes": ["Movie", "TvSeries"],
        "language": "ar",
    },
    {
        "internalName": "Egywatch",
        "name": "إيجي واتش",
        "iconUrl": "https://raw.githubusercontent.com/kararriyadh6/cs-ar/main/repo/icons/Egywatch.png",
        "version": 2,
        "tvTypes": ["Movie", "TvSeries", "Anime", "AnimeMovie", "Live"],
        "language": "ar",
    },
    {
        "internalName": "Carateen",
        "name": "كراتين",
        "iconUrl": "https://carateen.tv/assets/img/favicons/apple-touch-icon.png",
        "version": 3,
        "tvTypes": ["Movie", "TvSeries", "Anime", "Cartoon", "Live"],
        "language": "ar",
    },
]

os.makedirs("repo", exist_ok=True)
entries = []
for p in PLUGINS:
    built = p.get("file") or f"{p['internalName']}/build/{p['internalName']}.cs3"
    if not os.path.exists(built):
        raise SystemExit(f"missing build output: {built}")
    shutil.copy(built, "repo/")
    entries.append({
        "iconUrl": p["iconUrl"],
        "apiVersion": 1,
        "repositoryUrl": f"https://github.com/{REPO}",
        "fileSize": os.path.getsize(built),
        "status": 1,
        "language": p["language"],
        "authors": ["kararriyadh6"],
        "tvTypes": p["tvTypes"],
        "version": p["version"],
        "internalName": p["internalName"],
        "url": f"{RAW}/{p['internalName']}.cs3",
        "name": p["name"],
    })

with open("repo/plugins.json", "w", encoding="utf-8") as f:
    json.dump(entries, f, indent=2, ensure_ascii=False)

with open("repo/repo.json", "w", encoding="utf-8") as f:
    json.dump({
        "name": "ليدي",
        "description": "إضافات عربية لكلاود ستريم من ليدي",
        "iconUrl": f"{RAW}/icon-lady.png",
        "manifestVersion": 1,
        "pluginLists": [f"{RAW}/plugins.json"],
    }, f, indent=2, ensure_ascii=False)

print(f"repo/ ready with {len(entries)} plugins")


# Lady repository icon (embedded so builds keep it)
import base64 as _b64
_ICON_B64 = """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
Df8bErRH0fdR0CIAAAAASUVORK5CYII="""
with open("repo/icon-lady.png", "wb") as _f:
    _f.write(_b64.b64decode(_ICON_B64))
print("repo/icon-lady.png written")
