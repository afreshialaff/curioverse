#!/usr/bin/env python3
"""Upload satu paket social/<tanggal>/<slug> ke YouTube (publik). python scripts/youtube/upload.py <dir>

Pakai youtube.json (judul, deskripsi, tag), youtube_thumb.jpg, reel.mp4. Hasil: youtube_upload.json.
Berhenti kalau data/youtube-aktif.json belum "aktif", secret belum ada, sudah pernah diunggah,
atau judul yang sama sudah ada di kanal.
"""
import datetime as dt, json, os, sys
D = sys.argv[1].rstrip("/")
def muat(p): return json.load(open(p, encoding="utf-8"))
if not muat("data/youtube-aktif.json")["aktif"]:
    print("::notice::Jalur YouTube curioverse belum aktif (masih lewat titi-world)"); sys.exit(0)
K = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]
if [k for k in K if not os.environ.get(k)]:
    sys.exit("Secret YouTube belum lengkap: " + ", ".join(k for k in K if not os.environ.get(k)))
if os.path.exists(f"{D}/youtube_upload.json"):
    print("sudah pernah diunggah"); sys.exit(0)
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
yt = build("youtube", "v3", cache_discovery=False, credentials=Credentials(
    None, refresh_token=os.environ[K[2]], token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ[K[0]], client_secret=os.environ[K[1]],
    scopes=["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube"]))
m = muat(f"{D}/youtube.json"); judul = m["judul"][:100]
up = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
for i in yt.playlistItems().list(part="snippet", playlistId=up, maxResults=50).execute()["items"]:
    if i["snippet"]["title"].strip().lower() == judul.strip().lower():
        print("judul ini sudah ada di kanal, berhenti"); sys.exit(0)
req = yt.videos().insert(part="snippet,status", body={
    "snippet": {"title": judul, "description": m["deskripsi"][:4900], "tags": m.get("tag", [])[:15],
                "categoryId": "27", "defaultLanguage": "id", "defaultAudioLanguage": "id"},
    "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": m.get("audiens") == "made_for_kids",
               "containsSyntheticMedia": True, "embeddable": True}},
    media_body=MediaFileUpload(f"{D}/reel.mp4", chunksize=8 << 20, resumable=True))
r = None
while r is None: _, r = req.next_chunk()
out = {"video_id": r["id"], "url": "https://youtu.be/" + r["id"], "diunggah": dt.datetime.now(dt.timezone.utc).isoformat()}
try:
    yt.thumbnails().set(videoId=r["id"], media_body=MediaFileUpload(f"{D}/youtube_thumb.jpg")).execute(); out["thumbnail"] = True
except Exception as e: out["thumbnail"] = False; print("thumbnail gagal:", type(e).__name__)
json.dump(out, open(f"{D}/youtube_upload.json", "w"), indent=1); print(out)
