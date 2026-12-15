# كيف تصير الفيديو / How a video gets made

1. **الفكرة والسكربت**: نكتب الفكرة في `Scripts/` أو في ملف نصي، ونراجعها.
2. **التعليق الصوتي**: نسجل الصوت في Audacity، ونحفظ الملف في `Audio/voice/`.
3. **التنظيف**: `python Scripts/03_clean_audio.py Audio/voice/take.wav`
   - يوحّد مستوى الصوت ويقص الصمت.
4. **الترجمة**: `python Scripts/01_transcribe.py Audio/voice/take.wav`
   - يعطينا ملف `.srt`، ثم `python Scripts/02_translate_srt.py file.srt` يترجمه للعربية.
5. **الصورة المصغّرة**: `python Scripts/04_make_thumbnail.py --image Visuals/thumbnails/bg.png --title "عنوان الفيديو"`
6. **التجميع**:
   - يدويًا: Kdenlive أو Shotcut.
   - آليًا: عدّل `Video_Automation/pipeline.yml` ثم شغّل `Video_Automation/ffmpeg/*.sh` بالترتيب.
7. **الضغط والرفع**: HandBrake، ثم الرفع من YouTube Studio.

## الأتمتة على GitHub
- `02-make-subtitles.yml`: من صفحة Actions، اختر الملف الصوتي، واحصل على الترجمة.
- `03-render-video.yml`: من صفحة Actions، يبني الفيديو من `pipeline.yml` ويعطيك الملف.
