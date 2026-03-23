# 🎬 AI Shorts Auto — Automated YouTube Shorts Pipeline

> **Fully automated AI pipeline** that transforms a single-word topic into a polished 25-second YouTube Short — from ideation to upload — with zero human intervention.

[![n8n](https://img.shields.io/badge/n8n-Workflow%20Automation-FF6D5A?logo=n8n&logoColor=white)](https://n8n.io)
[![GPT-5.2](https://img.shields.io/badge/OpenAI-GPT--5.2-412991?logo=openai&logoColor=white)](https://openai.com)
[![Google Drive](https://img.shields.io/badge/Google%20Drive-Backup-4285F4?logo=googledrive&logoColor=white)](https://drive.google.com)
[![Shotstack](https://img.shields.io/badge/Shotstack-Video%20Rendering-3B82F6)](https://shotstack.io)

---

## 🧠 What It Does

**Input:** One word (e.g., `hot sauce`) in a Google Sheets cell.  
**Output:** A 25-second animated YouTube Short featuring 5 Pixar-style talking objects, with generated dialogue, AI images, AI video clips, and stitched final render — all uploaded to Google Drive automatically.

### The "How Life Works" Concept
Everyday objects (hot sauce, milk carton, paper towel) become Pixar-style 3D characters that explain themselves in first person with dry humor and real science facts. Each Short features 5 related characters telling their story.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A["📋 Google Sheets<br/>(Topic: 'hot sauce')"] --> B["🤖 GPT-5.2<br/>Object Talk Ideation"]
    B --> C["🎨 Nano Banana Pro<br/>5× Pixar-style Images"]
    C --> D["📁 Google Drive<br/>Image Backup"]
    C --> E["🎬 Kling 2.6<br/>5× 5s Video Clips"]
    E --> F["📁 Google Drive<br/>Video Backup"]
    E --> G["🎞️ Shotstack<br/>Stitch → 25s Final"]
    G --> H["📁 Google Drive<br/>Final Video"]
    G --> I["📧 Email<br/>Notification"]

    style A fill:#34A853,color:#fff
    style B fill:#412991,color:#fff
    style C fill:#FF6D5A,color:#fff
    style E fill:#7C3AED,color:#fff
    style G fill:#3B82F6,color:#fff
    style D fill:#4285F4,color:#fff
    style F fill:#4285F4,color:#fff
    style H fill:#4285F4,color:#fff
    style I fill:#EA4335,color:#fff
```

### Smart Image Reuse
The pipeline checks if 5 unused images already exist for a topic before generating new ones — saving API costs and generation time.

```mermaid
flowchart TD
    A["Get Topic"] --> B{"5 Ready images<br/>in Images tab?"}
    B -- YES --> C["Load existing URLs<br/>Skip to video"]
    B -- NO --> D["GPT-5.2 → 5 characters<br/>Nano Banana Pro → 5 images<br/>Save to Sheet + Drive"]
    C --> E["Generate 5 video clips"]
    D --> E
```

---

## ⚡ Key Features

| Feature | Description |
|---------|-------------|
| **🔄 Fully Automated** | Topic in → YouTube Short out. Zero manual steps. |
| **🧠 AI Creative Direction** | GPT-5.2 generates character concepts, personalities, and scripts |
| **🎨 Pixar-Quality Images** | Nano Banana Pro creates consistent 3D-style character renders |
| **🎬 AI Video Generation** | Kling 2.6 image-to-video with sound for each character |
| **✂️ Auto-Stitching** | Shotstack combines 5 clips into one polished 25s Short |
| **♻️ Smart Image Reuse** | Skips regeneration if images already exist for a topic |
| **🛡️ Error Resilience** | Error trigger, email alerts, spreadsheet status tracking |
| **☁️ Cloud Backup** | All images, clips, and finals backed up to Google Drive |
| **📊 Status Tracking** | Google Sheets tracks every step: Ready → Processing → Finished |

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Orchestration** | [n8n](https://n8n.io) (40-node workflow) | Workflow automation & scheduling |
| **AI Ideation** | OpenAI GPT-5.2 | Character concept & script generation |
| **Image Generation** | Kie.ai Nano Banana Pro | Pixar-style 3D character images |
| **Video Generation** | Kie.ai Kling 2.6 | Image-to-video with sound (5s clips) |
| **Video Rendering** | Shotstack API | Clip stitching & final render |
| **Data Store** | Google Sheets | Topic tracking & image status management |
| **Storage** | Google Drive | Permanent backup for all generated assets |
| **Notifications** | Email (SMTP) | Completion & error alerts |

---

## 📁 Project Structure

```
ai-shorts-auto/
├── AGENTS.md               # Agentic AI assistant configuration & workflow spec
├── CLAUDE.md               # Claude AI assistant context (mirror of AGENTS.md)
├── prompt.txt              # Sample creative prompt (Object Talk format)
├── .env.example            # Required environment variables template
├── .gitignore              # Git exclusions
│
├── execution/
│   └── gen_life_tips_workflow.py  # Python script to generate n8n workflow JSON
│
└── knowledge/
    ├── api-reference.md    # Complete API docs for all services
    ├── shotstack-setup.md  # Shotstack configuration guide
    └── watermarks-research.md  # Research on AI watermarks & commercial use
```

---

## 🚀 Getting Started

### Prerequisites

- [n8n](https://n8n.io) cloud or self-hosted instance
- API keys for: Kie.ai, Shotstack, OpenAI
- Google Cloud credentials (Drive + Sheets API)

### Setup

1. **Clone the repo:**
   ```bash
   git clone https://github.com/lucianianus/ai-shorts-auto.git
   cd ai-shorts-auto
   ```

2. **Configure credentials:**
   ```bash
   cp .env.example .env
   # Fill in your API keys
   ```

3. **Import the n8n workflow:**
   - Open your n8n instance
   - Import the workflow using the architecture described in `AGENTS.md`
   - Configure credentials in n8n's credential manager

4. **Set up Google Sheets:**
   - Create a spreadsheet with "Life Tips" and "Images" tabs
   - Add column headers as described in `AGENTS.md`

5. **Add a topic and run:**
   - Enter a topic word in the "Topic" column with status "Ready"
   - Execute the workflow manually or let the schedule trigger handle it

---

## 📊 Workflow Status Flow

```
Topic Entry → Ready → Processing → Finished ✅
                                  → Error ❌ (with email alert)
```

Each image tracks its own lifecycle:
```
Generated → Ready → Used → (Available for reuse if topic repeats)
                  → Failed / Expired
```

---

## 🔬 Research & Documentation

- [`knowledge/api-reference.md`](knowledge/api-reference.md) — Full API documentation for Kie.ai, Shotstack, OpenAI, and Gemini
- [`knowledge/watermarks-research.md`](knowledge/watermarks-research.md) — Deep dive into AI-generated content watermarks (SynthID, visible vs invisible)
- [`knowledge/shotstack-setup.md`](knowledge/shotstack-setup.md) — Shotstack integration setup & production migration plan

---

## 🗺️ Roadmap

- [x] Core pipeline: topic → images → video → stitch → Drive
- [x] Smart image reuse (skip regeneration)
- [x] Error handling with email alerts
- [x] Google Drive backup for all assets
- [ ] Production Shotstack (no watermark)
- [ ] Direct YouTube upload via API
- [ ] Subtitle overlay generation
- [ ] Batch processing (multiple topics per run)
- [ ] Analytics dashboard

---

## 📄 License

This project is for portfolio/demonstration purposes.

---

<p align="center">
  <i>Built with ❤️ by <a href="https://github.com/lucianianus">Lucian</a> — powered by n8n, GPT-5.2, and a lot of AI magic</i>
</p>
