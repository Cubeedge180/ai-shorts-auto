# API Reference — Life Tips Auto Shorts

## Kie.ai — Nano Banana Pro (Image Generation)

### Generate Image
```
POST https://api.kie.ai/api/v1/jobs/createTask
Authorization: Bearer <API_KEY>
Content-Type: application/json

{
  "model": "nano-banana-pro",
  "input": {
    "prompt": "Pixar-style 3D render of...",
    "aspect_ratio": "9:16",
    "resolution": "1K",
    "output_format": "png"
  }
}
```

**Response:**
```json
{"code": 200, "msg": "success", "data": {"taskId": "task_nano-banana-pro_1765178625768"}}
```

### Poll Image Status
```
GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=<taskId>
Authorization: Bearer <API_KEY>
```

**Response (success):**
```json
{
  "code": 200, "message": "success",
  "data": {
    "taskId": "task_12345678",
    "model": "nano-banana-pro",
    "state": "success",
    "resultJson": "{\"resultUrls\":[\"https://example.com/image.png\"]}"
  }
}
```

**States:** `waiting` → `queuing` → `generating` → `success` | `fail`
**Note:** `resultJson` is a JSON STRING that needs parsing. URLs expire after 24 hours.

### Parameters
| Parameter | Type | Required | Notes |
|-----------|------|----------|-------|
| model | string | Yes | `nano-banana-pro` |
| input.prompt | string | Yes | Max 10,000 chars |
| input.aspect_ratio | string | No | `1:1`, `9:16`, `16:9`, etc. Default: `1:1` |
| input.resolution | string | No | `1K`, `2K`, `4K`. Default: `1K` |
| input.output_format | string | No | `png`, `jpg`. Default: `png` |
| input.image_input | array | No | Up to 8 reference images for editing |

---

## Kie.ai — Veo 3.1 (Video Generation)

### Generate Video (Text-to-Video)
```
POST https://api.kie.ai/api/v1/veo/generate
Authorization: Bearer <API_KEY>
Content-Type: application/json

{
  "prompt": "Pixar-style 3D render of...",
  "model": "veo3",
  "aspectRatio": "9:16",
  "enableTranslation": true
}
```

### Generate Video (Image-to-Video)
```json
{
  "prompt": "Animated scene description with voiceover...",
  "imageUrls": ["https://example.com/character.png"],
  "generationType": "FIRST_AND_LAST_FRAMES_2_VIDEO",
  "model": "veo3",
  "aspectRatio": "9:16",
  "enableTranslation": true
}
```

**Generation types:**
- `FIRST_AND_LAST_FRAMES_2_VIDEO` — 1-2 images as start/end frames
- `REFERENCE_2_VIDEO` — 1-3 reference images (veo3_fast only, 16:9 only)

### Poll Video Status
```
GET https://api.kie.ai/api/v1/veo/record-info?taskId=<taskId>
Authorization: Bearer <API_KEY>
```

**Response (processing):**
```json
{"code": 200, "msg": "success", "data": null}
```

**Response (done):**
```json
{
  "code": 200, "msg": "success",
  "data": {
    "successFlag": 1,
    "resultUrls": "[\"https://example.com/video.mp4\"]"
  }
}
```

**successFlag values:** `0` = processing, `1` = done, `2` = failed, `3` = failed
**Note:** `data` can be `null` while processing. `resultUrls` may be a JSON string.

### Parameters
| Parameter | Type | Required | Notes |
|-----------|------|----------|-------|
| prompt | string | Yes | Video description |
| model | string | No | `veo3` (quality) or `veo3_fast` (speed) |
| aspectRatio | string | No | `16:9`, `9:16`, `Auto`. Default: `16:9` |
| imageUrls | array | No | 1-2 images for image-to-video |
| generationType | string | No | See generation types above |
| seeds | integer | No | 10000-99999 for reproducibility |
| enableTranslation | boolean | No | Auto-translate to English |
| watermark | string | No | Custom brand watermark text |

---

## Shotstack (Video Rendering/Stitching)

### Render Video
```
POST https://api.shotstack.io/stage/render
x-api-key: <API_KEY>
Content-Type: application/json
```

**Body (stitch 5 clips):**
```json
{
  "timeline": {
    "tracks": [{
      "clips": [
        {"asset": {"type": "video", "src": "url1"}, "start": 0, "length": 8},
        {"asset": {"type": "video", "src": "url2"}, "start": 8, "length": 8},
        {"asset": {"type": "video", "src": "url3"}, "start": 16, "length": 8},
        {"asset": {"type": "video", "src": "url4"}, "start": 24, "length": 8},
        {"asset": {"type": "video", "src": "url5"}, "start": 32, "length": 8}
      ]
    }]
  },
  "output": {
    "format": "mp4",
    "resolution": "hd",
    "aspectRatio": "9:16",
    "destinations": [{
      "provider": "google-drive",
      "options": {"folderId": "<DRIVE_FOLDER_ID>"}
    }]
  }
}
```

### Poll Render Status
```
GET https://api.shotstack.io/stage/render/<render_id>
x-api-key: <API_KEY>
```

**Response (done):**
```json
{
  "response": {
    "id": "084f4fa1-...",
    "status": "done",
    "url": "https://shotstack-api-stage-output.s3-ap-southeast-2.amazonaws.com/.../video.mp4"
  }
}
```

**Statuses:** `queued` → `rendering` → `done` | `failed`

### Endpoints
- **Sandbox**: `https://api.shotstack.io/stage/render` (adds watermark)
- **Production**: `https://api.shotstack.io/v1/render` (no watermark)

### Google Drive Destination
```json
"destinations": [{
  "provider": "google-drive",
  "options": {
    "filename": "custom-name",
    "folderId": "2t-eTY12LO8tzQLAwMug-..."
  }
}]
```
**Setup**: Shotstack Dashboard → Integrations → Google Drive → Connect (OAuth)

---

## OpenAI — GPT-5.2

### Via n8n LangChain Agent
- Model: `gpt-5.2`
- Temperature: 0.8
- Used for Object Talk GPT system prompt
- Outputs structured JSON with 5 character descriptions

---

## Google Gemini API (Alternative for Nano Banana Pro)

If ever needed to bypass Kie.ai:
```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image-preview:generateContent
x-goog-api-key: <GEMINI_API_KEY>
Content-Type: application/json

{
  "contents": [{"parts": [{"text": "prompt"}]}],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {"aspectRatio": "9:16", "imageSize": "1K"}
  }
}
```
**Note:** Returns base64-encoded image data, NOT a URL. More complex to use in n8n.
