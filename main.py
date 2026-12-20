from pathlib import Path

from yt_dlp import YoutubeDL
import whisper

# НАСТРОЙКИ
# Указать URL на видео
URLS = ['https://vkvideo.ru/video-229066653_456240021']
# Выбрать модель для расшифровки:
# tiny - быстро. Нужен 1Гб видеокарты
# base - медленнее tiny, но лучше расшифровывает. Нужен 1Гб видеокарты
# small - медленнее base, но лучше расшифровывает. Нужно 2Гб видеокарты
# medium - медленнее small, но ещё лучше расшифровывает. Нужно 5Гб видеокарты
model = whisper.load_model("medium")


ydl_opts = {
    'format': 'm4a/bestaudio/best',
    # ℹ️ See help(yt_dlp.postprocessor) for a list of available Postprocessors and their arguments
    'postprocessors': [{  # Extract audio using ffmpeg
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'm4a',
    }]
}

with YoutubeDL(ydl_opts) as ydl:
    for url in URLS:
        info = ydl.extract_info(url, download=True)

        # После FFmpegExtractAudio расширение будет .m4a
        audio_path = Path(ydl.prepare_filename(info)).with_suffix(".m4a")
        print(audio_path) # [Diodand] Мемуары Игоря Стрелкова О Войне В Чечне [-229066653_456240021].m4a
        print(type(audio_path)) # <class 'pathlib.PosixPath'>

        result = model.transcribe(str(audio_path), fp16=False) # audio_path надо передать в str()
        print(result["text"])

        audio_path.with_suffix(".txt").write_text(result["text"], encoding="utf-8")
