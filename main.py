import yt_dlp
import os
import re

def to_camel_case(text: str) -> str:
    words = text.split(" ")
    return " ".join(word[:1].upper() + word[1:].lower() if word else "" for word in words)

def sanitize_filename(name: str) -> str:
    """Hilangkan karakter yang tidak valid untuk nama folder/file."""
    return re.sub(r'[<>:"/\\|?*]', '', name)

def youtube_to_mp3(url, base_output="downloads"):
    with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
        info = ydl.extract_info(url, download=False)  # hanya ambil info dulu

    title = info.get("title", "output")
    artist = info.get("artist") or info.get("uploader") or info.get("channel") or "Unknown"

    # Rapikan nama artis
    artist = sanitize_filename(artist)

    # Buat folder per artis
    output_path = os.path.join(base_output, artist)
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    # Konfigurasi yt-dlp
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'ffmpeg_location': r"C:\\ffmpeg\\bin",
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    # Download & convert
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "output")
        camel_title = to_camel_case(title)

        old_file = os.path.join(output_path, f"{title}.mp3")
        new_file = os.path.join(output_path, f"{camel_title}.mp3")

        if os.path.exists(old_file):
            os.rename(old_file, new_file)
            print(f"File berhasil disimpan: {new_file}")
        else:
            print("File tidak ditemukan untuk di-rename!")

if __name__ == "__main__":
    url = input("Masukkan link YouTube: ")
    youtube_to_mp3(url)
