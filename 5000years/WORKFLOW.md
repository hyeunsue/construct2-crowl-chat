# 오천년 비하인드: 표준 제작 방식 (2026-12-14, 4편 v3에서 확정)

The user approved this as the standard for every video ("앞으로 이렇게 영상 무조건 만들자").
It is the method that made episode 4 v3. Follow every step in order. Also read RULES.md.

## 1. Script and facts
1. Get the primary source (for example 『사기』 on zh.wikisource) and save it.
2. Write the script as a table with these columns: #, seconds, sound (N narration / dialogue), name or info caption, staging, source quote.
3. Check each line against the source quote. Fix or drop anything the source does not support (dates, durations, who did what, titles, "that night").
   Dialogue may be dramatized only where the source is silent. Mark it "(대사는 각색)".
4. Narration links every scene. A viewer must follow the story with no prior knowledge.
5. Caption each character's name and role the first time they appear. Add date and place captions.
6. Hook in the first 1–3 s. Keep each scene 5–8 s. End on an image that echoes the source's verdict.

## 2. Stills, thumbnail, approval
1. Make face refs for each character and one still per scene (gpt_image_2_6, 9:16).
2. Make 2–3 curiosity thumbnails (aura-farming direction, thumb.py overlay).
3. Send the scene sheet and thumbnails to the user. Wait for OK before any video.

## 3. Voice
1. Narration: elevenlabs_v4, Brooks voice c2acff45-84b2-4974-892d-89fa2d4e5598, few tags.
   Long "[잠시 멈췄다가]" style tags caused repeated words. Use short or no tags.
2. Dialogue: seed_audio with the character's face as image_reference, speech_rate about -12, "습니다" endings.
3. Run whisper on every file (tr.py / trw.py). Re-make any take with repeats or wrong words.
4. Send the user one joined narration file plus dialogue takes. Whisper is not proof of pronunciation: the user listens.

## 4. Video: Happy Wan 720p
1. Use model happy_wan, 720p, 9:16, generate_audio true, use_unlim false. Cost is 2 credits per second. Tell the user the cost first.
2. Inputs:
   - image_references = [face ref(s), scene still]
   - audio_references = approved dialogue audio, for dialogue scenes only
3. Each prompt follows this pattern:
   - Opening: "Korean historical drama film, <place>, <year>, photorealistic, 35mm film grain."
   - Give each image an explicit role: "Image 1 defines the X's face only", "Image N defines the setting, costume and staging".
   - Write one camera move, the physical action beat by beat, and the final image.
   - Fights: every fighter looks at his opponent, nobody looks at the camera. End with "no blood, no red on any blade".
   - Dialogue: "saying exactly the Korean line in the reference audio with his lips in sync".
   - Non-dialogue: describe the ambient sound, then "No speech, no music, no on-screen text."
4. Submit all scenes in one batch. Durations: dialogue clip ≥ audio length; narration clip ≈ narration + 0.5 s.

## 5. Check every clip (no skipping)
1. Run hw/get.sh to download each clip and make a 2 fps contact sheet. Look at every sheet. Check:
   - face matches the ref
   - eye-lines (in fights, at the opponent)
   - motion
   - red blades or blood
   - text artifacts
2. Extract frames at full size wherever anything looks doubtful.
3. Check clip audio with whisper plus VAD. "구독과 좋아요" with no VAD speech is a whisper hallucination, not real speech.
4. Re-generate any failed clip with a fixed prompt. Never ship a flawed frame.

## 6. Assemble
1. Assemble with ep4_assemble_v3.py, used as a template. It supports:
   - per-scene segments (clip, start, end, slow factor), for gentle slow-mo to fit narration
   - N/D kinds and narration offsets
   - KO+EN subtitles timed from trw.py word timings
   - top info captions (thick outline)
   - title, END card with drum, loudnorm -14 LUFS
2. Final check:
   - 1 fps contact sheet of the whole cut
   - read every subtitle and caption against the script
   - caption readability on bright skies
   - LUFS about -14, peak below -1 dB. One-pass loudnorm can overshoot at the start (+3 dB spike in s2ep1):
     use a static gain to -14 LUFS measured on joined.mp4 plus alimiter, as s2ep1_assemble.py does.
   - Join picture and sound separately, as s3ep3_assemble.py does. Copying the parts together (`concat -c copy` with AAC)
     let the sound slip about 0.02 s per scene: 0.6 s behind the subtitles and 0.3 s behind the lips after 24 scenes.
     Use s3ep3_assemble.py as the template from now on.
   - Clip audio: whisper often "hears" words in ambience. Check with VAD; no VAD speech means no real speech.

## 7. Deliver
1. Send the final mp4 and the thumbnail to the user.
2. Upload only after the user OKs it. Use the 오천년 accounts only, with AI-made labels.
3. Commit the script, rules and assembly script to the repo.
