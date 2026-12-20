# Audio Downloader

Скачивает аудио из видео через `yt-dlp` и делает текстовую расшифровку с помощью Whisper.

## Установка

Понадобятся Git, Python 3.12, [uv](https://docs.astral.sh/uv/getting-started/installation/) и FFmpeg.

Установи FFmpeg:

```bash
# macOS (Homebrew)
brew install ffmpeg

# Ubuntu / Debian
sudo apt update
sudo apt install ffmpeg
```

Склонируй репозиторий и установи зависимости (замени URL на адрес своего репозитория):

```bash
git clone https://github.com/Konstantin-Erohin/audio_downloader_transcribe.git
cd audio_downloader
uv sync
```

# Либо ручная установка FFmpeg, ffprobe

Готовые бинарники для поддерживаемых платформ можно скачать здесь:

**Google Drive:**  
`https://drive.google.com/drive/folders/1NIN4KmOYF3LU_Nzp808dwdH6PUnt6LSj?usp=share_link`

Доступны два комплекта:

```text
macOS Apple Silicon (ARM64)
Windows x64
```

Необходимо скачать комплект для нужной операционной системы и поместить файлы в папку `bin/`.

## macOS Apple Silicon

В `bin/` должны находиться:

```text
bin/
├── ffmpeg
├── ffprobe
└── deno
```

После копирования необходимо дать бинарникам право на выполнение:

```bash
chmod +x bin/ffmpeg bin/ffprobe bin/deno
```

Проверка:

```bash
./bin/ffmpeg -version
./bin/ffprobe -version
./bin/deno --version
```

## Windows x64

В `bin/` должны находиться:

```text
bin/
├── ffmpeg.exe
├── ffprobe.exe
└── deno.exe
```

Дополнительный `chmod` на Windows не требуется.

Проверка из PowerShell:

```powershell
.\bin\ffmpeg.exe -version
.\bin\ffprobe.exe -version
.\bin\deno.exe --version
```

## Использование

1. В `main.py` укажи одну или несколько ссылок в `URLS`:

   ```python
   URLS = [
       "https://vkvideo.ru/video-229066653_456240021",
   ]
   ```

2. Выбери модель Whisper в строке `whisper.load_model("medium")`. Для быстрого запуска попробуй `"tiny"`; `"base"`, `"small"` и `"medium"` требуют больше ресурсов, но обычно дают более точную расшифровку. Whisper может работать на CPU — видеокарта не обязательна.

3. Запусти из папки проекта:

   ```bash
   uv run main.py
   ```

   Либо активируй виртуальное окружение, созданное командой `uv sync`, и запусти через Python.

   **macOS / Linux:**

   ```bash
   source .venv/bin/activate
   python main.py
   ```

   **Windows (PowerShell):**

   ```powershell
   .\.venv\Scripts\Activate.ps1
   python main.py
   ```

   Для выхода из окружения после работы выполни `deactivate`.

При первом запуске выбранная модель скачивается автоматически — нужен интернет. В папке проекта появятся аудиофайл `.m4a` и расшифровка `.txt` с таким же названием. Текст также выводится в терминал.

Если отдельный аудиопоток недоступен, программа скачает видео, извлечёт звук и удалит исходный видеофайл.
