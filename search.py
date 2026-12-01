import yt_dlp

def youtube_search(query):
    opts = {
        "quiet": True,
        "extract_flat": True,
    }

    with yt_dlp.YoutubeDL(opts) as ydl:
        results = ydl.extract_info(
            f"ytsearch1:{query}",
            download=False
        )

    video = results["entries"][0]

    return f"https://www.youtube.com/watch?v={video['id']}"

#print(youtube_search("roki vulović"))
