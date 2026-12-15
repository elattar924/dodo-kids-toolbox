# Video_Automation

كل ما يجمع الفيديو آليًا.

## الملفات
- `pipeline.yml`: وصف المشروع (الصوت، الترجمة، المقدمة، النهاية، القالب).
- `ffmpeg/add_subtitles.sh`: حرق الترجمة العربية على الفيديو.
- `ffmpeg/intro_outro.sh`: إضافة المقدمة والنهاية.
- `ffmpeg/vertical_9x16.sh`: نسخة عمودية للريلز وتيك توك.
- `ffmpeg/normalise.sh`: توحيد مستوى الصوت للفيديو النهائي.
- `subtitles/`: ملفات الترجمة.
- `output/`: الناتج (غير مرفوع إلى GitHub).

## التشغيل اليدوي
```
bash Video_Automation/ffmpeg/add_subtitles.sh input.mp4 subtitles/take.ar.srt output.mp4
```

## التشغيل من GitHub
Actions ثم **Render video**.
