import yt_dlp
import os

def to_camel_case(text: str) -> str:
    words = text.split(" ")
    return " ".join(word[:1].upper() + word[1:].lower() if word else "" for word in words)

def youtube_to_mp3(url, output_path="downloads"):
    if not os.path.exists(output_path):
        os.makedirs(output_path)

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

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "output")
        camel_title = to_camel_case(title)
        old_file = os.path.join(output_path, f"{title}.mp3")
        new_file = os.path.join(output_path, f"{camel_title}.mp3")

        if os.path.exists(old_file):
            os.rename(old_file, new_file)
            print(f"File berhasil diubah: {new_file}")
        else:
            print("File tidak ditemukan untuk di-rename!")

if __name__ == "__main__":
    url = input("Masukkan link YouTube: ")
    youtube_to_mp3(url)
