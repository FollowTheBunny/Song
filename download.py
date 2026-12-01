import os
import yt_dlp

def download_audio(url, out_dir='.', playlist=False):
    opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '0',
        }],
        'outtmpl': os.path.join(out_dir, '%(id)s.%(ext)s'),
        'noplaylist': not playlist,
        'quiet': True,
        'no_warnings': True,
    }
    if os.path.exists('cookies.txt'):
        opts['cookiefile'] = 'cookies.txt'

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return f"{info['id']}.mp3"
