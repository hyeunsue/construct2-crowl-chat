#!/bin/bash
# Installs everything set up in earlier sessions. Each step is non-fatal.
export PATH="$HOME/.local/bin:$PATH"
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh || true; mkdir -p "$HOME/.claude/skills" "$HOME/.claude/instagram"
# pinned_copy URL COMMIT SUBDIR...: copy skill folders from a reviewed commit
pinned_copy() {
  local url=$1 commit=$2; shift 2; local t; t=$(mktemp -d)
  if git -C "$t" init -q r && git -C "$t/r" fetch -q --depth 1 "$url" "$commit" && git -C "$t/r" checkout -q FETCH_HEAD; then
    for s in "$@"; do rm -rf "$HOME/.claude/skills/$(basename "$s")"; cp -r "$t/r/$s" "$HOME/.claude/skills/"; done
  fi; rm -rf "$t"; }
# 1. Agent Reach v1.6.1 (pinned commit) + its Xiaoyuzhou channel
uv tool install --force "git+https://github.com/Panniantong/Agent-Reach@7a38047acf26a729cbb27851e3cb81639da86b29" || true
agent-reach setup >/dev/null 2>&1 || true; agent-reach add xiaoyuzhou >/dev/null 2>&1 || true
# 2. Instagram agent skills (13 x ig-*)
pinned_copy https://github.com/Jakeschincariol/instagram-agent-skill.git d03c56bb598be770c60b201f94237e5d1a4268a6 \
  skills/ig-audit skills/ig-caption skills/ig-carousel skills/ig-comment skills/ig-dm skills/ig-human skills/ig-plan \
  skills/ig-profile skills/ig-reel skills/ig-reply skills/ig-repurpose skills/ig-story skills/ig-viral
# 3. watch skill + yt-dlp 2026.12.06 (pinned commit; JS runtimes Deno 2.9.9 first, then Node), local engine
deno --version 2>/dev/null | grep -q '^deno 2.9.9 ' || { curl -fsSL -o /tmp/deno.zip https://dl.deno.land/release/v2.9.9/deno-x86_64-unknown-linux-gnu.zip \
  && echo "96da89ab0779d69b8448930e5ec04b0313577a0efc6a7ed401e3fb01c5e8cf15  /tmp/deno.zip" | sha256sum -c --quiet && unzip -oq /tmp/deno.zip deno -d "$HOME/.local/bin"; rm -f /tmp/deno.zip; } || true
uv tool install --force "yt-dlp[default] @ git+https://github.com/yt-dlp/yt-dlp@8e2116f51251506f0f041f089695a375b528ed4b" >/dev/null 2>&1 || true
mkdir -p "$HOME/.config/yt-dlp" && echo "--js-runtimes node" > "$HOME/.config/yt-dlp/config" || true
pinned_copy https://github.com/bradautomates/claude-video.git 03ceb42f7fa2c4439aca01752118044baabffb8f skills/watch
rm -f "$HOME/.claude/skills/watch/scripts/build-skill.sh" "$HOME/.claude/skills/watch/.skillignore" "$HOME/.claude/skills/watch/.gitattributes"
python3 "$HOME/.claude/skills/watch/scripts/setup.py" --engine local >/dev/null 2>&1 || true
# 3b. watch speech fallback: local WhisperX 3.8.6 with the large-v3 model, CPU torch/vision/audio, pinned local silero-vad
W="$HOME/.cache/watch/whisperx-venv"; V="$HOME/.cache/torch/hub/snakers4_silero-vad_master"; P="$HOME/.claude/skills/watch/scripts/setup.py"
if [ -f "$P" ] && [ ! -f "$W/.deps-ok" ]; then WATCH_WHISPERX_MODEL=large-v3 python3 "$P" --install-whisperx >/dev/null 2>&1
  [ -d "$V/.git" ] || { git init -q "$V" && git -C "$V" fetch -q --depth 1 https://github.com/snakers4/silero-vad \
    446da2ad95fc90d67a3b12e12ea3f5410b9b3ec4 && git -C "$V" checkout -q FETCH_HEAD; } || true
  uv pip install -q --python "$W/bin/python" torch==2.8.0+cpu torchvision==0.23.0+cpu torchaudio==2.8.0+cpu --index-url https://download.pytorch.org/whl/cpu || true
  sed -i "s|repo_or_dir='snakers4/silero-vad',|repo_or_dir='$V', source='local',|" "$W"/lib/python3.12/site-packages/whisperx/vads/silero.py || true
  echo 3.8.6 > "$W/.deps-ok"; WATCH_WHISPERX_MODEL=large-v3 python3 "$P" --backend whisperx --detail balanced >/dev/null 2>&1 || rm -f "$W/.deps-ok"; fi
# 4. earshot: skills, tool with all extras, listening models
pinned_copy https://github.com/Leonxlnx/earshot.git 7a7f7c5c70d4a763a1eca4b3666af7c77e313f97 skills/earshot skills/real-sound
uv tool install --force "earshot[all] @ git+https://github.com/Leonxlnx/earshot@7a7f7c5c70d4a763a1eca4b3666af7c77e313f97" || true; earshot doctor --fetch >/dev/null 2>&1 || true
# 5. Standing instruction: keep this script up to date with future installs
grep -q "AUTO-INSTALL RULE" "$HOME/.claude/CLAUDE.md" 2>/dev/null || printf '%s\n' "" "## AUTO-INSTALL RULE" \
 "When the user installs a new skill or tool in a cloud session, after reviewing and installing it," \
 "also add its install (pinned to the reviewed commit) to the Default environment's setup script," \
 "so it is installed automatically in every new session." >> "$HOME/.claude/CLAUDE.md"
# 6. OpenMontage (pinned to the reviewed commit), set up in the session folder
if [ ! -d OpenMontage ]; then
  git clone -q https://github.com/calesthio/OpenMontage.git OpenMontage \
    && git -C OpenMontage checkout -q ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745 \
    && (cd OpenMontage && make setup >/dev/null 2>&1) || true; fi
# 7. claude-illegal-codes: /crash-out and /aura-farming (pinned commit)
pinned_copy https://github.com/Jakeschincariol/claude-illegal-codes.git ae136db77f3271c2490dbd267be0efe00596d2ec crash-out aura-farming
# 8. Craft Anything v0.6.1 CLI (release tarball, checksum-verified) + Claude Code MCP + skill
if ! craft-anything-cli --version 2>/dev/null | grep -q " 0.6.1$"; then t=$(mktemp -d)
  curl -fsSL -o "$t/ca.tgz" https://github.com/storytold/craft-anything/releases/download/v0.6.1/craft-anything-0.6.1-linux-x86_64.tar.gz \
    && echo "83ec0730c9117f399122b315c63ed4c3a8d31ac55bddd74cb8b33cd2f76ef704  $t/ca.tgz" | sha256sum -c --quiet \
    && tar xzf "$t/ca.tgz" -C "$t" && mkdir -p "$HOME/.local/opt" "$HOME/.local/bin" \
    && rm -rf "$HOME/.local/opt/craft-anything" && mv "$t/craft-anything-0.6.1-linux-x86_64" "$HOME/.local/opt/craft-anything" \
    && ln -sf "$HOME/.local/opt/craft-anything/bin/craft-anything-cli" "$HOME/.local/bin/craft-anything-cli"
  rm -rf "$t"; fi
craft-anything-cli setup --client claude_code --yes >/dev/null 2>&1 || true
# 10. caveman v5.1.0 plugin (pinned commits), installed as Claude Code plugins
plugin_pin() {  # plugin_pin DIR URL COMMIT PLUGIN@MARKETPLACE
  local d="$HOME/.claude/plugin-src/$1"
  [ "$(git -C "$d" rev-parse HEAD 2>/dev/null)" = "$3" ] || { rm -rf "$d" && mkdir -p "$HOME/.claude/plugin-src" \
    && git clone -q "$2" "$d" && git -C "$d" checkout -q "$3" || true; }
  claude plugin marketplace add "$d" >/dev/null 2>&1; claude plugin install "$4" >/dev/null 2>&1 || true
}
plugin_pin caveman https://github.com/juliusbrussee/caveman c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97 caveman@caveman
# 9. superpowers removed by the user 2026-12-17: uninstall if present
claude plugin uninstall superpowers@superpowers-dev >/dev/null 2>&1
claude plugin marketplace remove superpowers-dev >/dev/null 2>&1; rm -rf "$HOME/.claude/plugin-src/superpowers"
# 11. Video production skills: AI film director, video-model prompting, YouTube creator (pinned commits)
pinned_copy https://github.com/smixs/visual-skills.git 1ec71a06ad3c650c70a65f7054b0ff4b59c760e3 video image
pinned_copy https://github.com/square-zero-labs/video-prompting-skill.git 79ecf65e696733670850cc3fe15e0c844e47bdeb video-prompting
pinned_copy https://github.com/AgriciDaniel/claude-youtube.git 84c3fa6805200632fadb4fe2795ef265511271c7 skills/claude-youtube
r="$HOME/.claude/CLAUDE.md"; touch "$r"  # 12+13. Standing rules the user set (added once each)
grep -q "STANDARD WORKFLOW" "$r" || printf '%s\n' "" "## THUMBNAIL + STANDARD WORKFLOW (2026-12-14)" "Thumbnail with stills, OK first. 5000years videos: follow 5000years/WORKFLOW.md." >> "$r"
grep -q "GURI & RIRI WATERMARK" "$r" || printf '%s\n' "" "## GURI & RIRI WATERMARK (fixed by the user 2026-12-08)" \
 "GURI & RIRI ONLY: never put this @riri_love_guri watermark on videos for any other channel (e.g. 오천년 비하인드)." \
 "Every Guri & Riri reel gets the anti-repost watermark \"@riri_love_guri\" before posting, always in the same spot:" \
 "top-right on 1080x1920, Montserrat Bold 32px, white at 78% opacity, soft shadow, even when it overlaps a character." \
 "drawtext: fontsize=32:fontcolor=white@0.78:shadowcolor=black@0.35:shadowx=2:shadowy=2:x=w-text_w-26:y=455 font: npm pack @expo-google-fonts/montserrat package/700Bold/Montserrat_700Bold.ttf" >> "$r"
grep -q "SAMPLE IMAGE BEFORE ANY VIDEO" "$r" || printf '%s\n' "" "## SAMPLE IMAGE BEFORE ANY VIDEO (user rule 2026-12-09, all channels since 2026-12-13)" \
 "Credits are limited. Before spending credits on any video, first make sample still images (cheapest or free model)," \
 "send it to the user and ask for approval. Generate the video only after the user says OK. Always ask, every time." >> "$r"
grep -q "USE EVERY FITTING SKILL" "$r" || printf '%s\n' "" "## USE EVERY FITTING SKILL WHEN MAKING VIDEOS (user rule 2026-12-10, all channels)" \
 "Unasked, use each fitting skill per stage: hook/script: youtube, ig-reel, ig-viral; directing: video;" \
 "prompts + character consistency: video-prompting, image; sound: earshot, real-sound; final check: watch;" \
 "captions: ig-caption, ig-human; thumbnails: aura-farming; analytics: ig-audit, youtube, Windsor." \
 "Voices need real emotion, intonation and tone; direct each scene for maximum immersion. Windsor free tier: 1 YouTube upload/day for the whole team (both channels), resets 17:00 KST." >> "$r"
grep -q "FRAME-BY-FRAME SOURCE" "$r" || printf '%s\n' "" "## FRAME-BY-FRAME SOURCE ANALYSIS (user rule 2026-12-10, all channels)" \
 "Reference-reel videos: first analyze frame by frame (fps=5 timestamped montage, read all on-screen lines, earshot audio timeline);" \
 "write a timestamped beat sheet (shot, actions, energy, sound); match each beat's energy and punchline. Never a sparse montage." >> "$r"
grep -q "LANGUAGE RULE" "$r" || printf '%s\n' "" "## LANGUAGE RULE (all sessions)" "Always reply to the user in Korean (한국어), every message. Code, commands, paths, errors stay as is." >> "$r"
grep -q "MODELS FIRST" "$r" || printf '%s\n' "" "## HIGGSFIELD: FREE (UNLIMITED) MODELS FIRST (user rule 2026-12-13, Ultra yearly)" \
 "Use unlimited models first (models_explore unlim:true, use_unlim true). Credits only if none fits; say so first." >> "$r"
# 14+15. ffmpeg 8.1 static (BtbN autobuild-2026-12-13-12-49, checksum-verified), lemo-opuscar 439b98a (sparse, pinned) + all tiers
F=ffmpeg-n8.1.4-18-g22b33bc196-linux64-gpl-8.1; ffmpeg -version 2>/dev/null | grep -q 'n8.1.4-18' || { mkdir -p "$HOME/.local/opt" && curl -fsSL -o /tmp/ff.txz \
  https://github.com/BtbN/FFmpeg-Builds/releases/download/autobuild-2026-12-13-12-49/$F.tar.xz && echo "db777d0d59ae0b68627346f05a978a926bfa74b17d7695b2656bf3e6bad5159f  /tmp/ff.txz" \
  | sha256sum -c --quiet && tar xJf /tmp/ff.txz -C "$HOME/.local/opt" && ln -sf "$HOME/.local/opt/$F/bin/ffmpeg" "$HOME/.local/opt/$F/bin/ffprobe" "$HOME/.local/bin/"; rm -f /tmp/ff.txz; }
L="$HOME/lemo-opuscar"; [ -d "$L/.git" ] || { git init -q "$L" && git -C "$L" remote add origin https://github.com/lemomo-ai/lemo-opuscar.git \
  && git -C "$L" sparse-checkout set --no-cone '/*' '!/styles/*/demo/' '!/styleboard/' '!/docs/readme/' '!/docs/cover.jpg' '!/styles/*/poster.jpg' \
  && git -C "$L" fetch -q --depth 1 --filter=blob:none origin 439b98af08b04400f8fd8a8dd19cd773c0c96532 && git -C "$L" checkout -q FETCH_HEAD; } || true
claude plugin marketplace add "$L" >/dev/null 2>&1; claude plugin install lemo-opuscar@lemolab >/dev/null 2>&1
sh "$L/plugin/skills/lemo-opuscar/scripts/setup.sh" deps voice music >/dev/null 2>&1 || true
