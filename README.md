# 🎌 Anime AI — NESA Upload Guide

Everything you need to upload your Anime AI to NESA's playground.

---

## 📋 FILL IN NESA'S FORM WITH THESE DETAILS

### 🖼️ Model Image
Use any anime-themed image that represents your AI — a stylized robot, a chibi character,
or a fire/energy themed artwork. Keep it 512x512px or higher, PNG or JPG.

---

### 📝 Description (Copy & Paste This)

> **Anime AI** is an energetic, shonen-spirited AI assistant built for anime and manga fans of all levels.
> Ask it anything — from "what should I watch next?" to deep lore dives, character breakdowns,
> manga recommendations, and anime trivia quizzes. It speaks with the enthusiasm of a shonen
> protagonist and treats every user like a nakama. Powered by a carefully crafted system prompt
> designed to deliver the best anime conversation experience possible.
>
> **Capabilities:**
> - 📺 Anime Recommendations (all genres, all levels)
> - 📖 Manga & Manhwa Recommendations
> - 🎯 Trivia & Quizzes (Genin / Chunin / Jonin difficulty)
> - 🧬 Character & Lore Deep Dives

---

### 📁 Model Files
Two options — pick whichever NESA accepts:

**Option A — GitHub Repository:**
Upload this entire project folder to a GitHub repo and connect it to NESA.

**Option B — Docker Image:**
Build and push the Docker image:
```bash
docker build -t anime-ai .
docker tag anime-ai your-dockerhub-username/anime-ai:latest
docker push your-dockerhub-username/anime-ai:latest
```
Then paste your Docker image URL into NESA.

---

### 👁️ Visibility
Set to **Public** so other users on NESA can discover and interact with your Anime AI.

---

### 🔐 Encryption
Leave as default unless NESA requires specific settings for your account.

---

### ⚙️ Modality & Task
- **Modality:** Text
- **Task:** Conversational AI / Chat / Question Answering

---

## 🗂️ PROJECT FILE STRUCTURE

```
anime-ai/
├── Dockerfile              ← For Docker-based upload to NESA
├── requirements.txt        ← Python dependencies
├── system_prompt.txt       ← The core anime AI personality & instructions
├── app/
│   └── main.py             ← FastAPI server (API wrapper)
└── README.md               ← This file
```

---

## 🔥 THE SYSTEM PROMPT

The heart of this model is `system_prompt.txt`. It defines:
- The energetic shonen protagonist personality
- Anime & manga recommendation behavior
- Trivia quiz system (Genin / Chunin / Jonin levels)
- Character & lore deep dive instructions
- Spoiler warning system
- Topic boundaries

You can paste the contents of `system_prompt.txt` directly into any LLM playground
(ChatGPT, Claude, Gemini, etc.) to test the personality before deploying.

---

## ✅ QUICK CHECKLIST BEFORE UPLOADING TO NESA

- [ ] Model image ready (512x512px+)
- [ ] Description copied into NESA form
- [ ] GitHub repo created OR Docker image pushed
- [ ] Visibility set to Public
- [ ] Modality set to Text / Chat
- [ ] Clicked "Upload Model" 🚀

---

*Built with 🔥 by an anime fan, for anime fans. Let's go, nakama!*
