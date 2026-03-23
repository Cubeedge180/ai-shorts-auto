# Watermark Research — AI Image & Video Generation

## Nano Banana Pro (Image Generation)

**Provider**: Google DeepMind (Gemini 3 Pro Image)
**Access via**: Kie.ai API (`https://api.kie.ai/api/v1/jobs/createTask`)

### Two types of watermarks:
1. **Visible "Gemini Sparkle" watermark**: Logo in bottom corner
   - Applied to: FREE tier Gemini app users and Google AI Pro subscribers
   - **NOT applied to API users** — Kie.ai API outputs are clean
   - Can be removed by upgrading to Gemini Ultra ($34.99/mo) or using API

2. **Invisible SynthID watermark**: Embedded at pixel level during generation
   - Applied to: ALL images regardless of tier
   - Cannot be removed without degrading image quality
   - Invisible to human eye — only detectable by Google's SynthID tools
   - Does NOT restrict commercial use

### Conclusion for our workflow:
**No action needed.** Kie.ai API gives us watermark-free images (no visible Gemini sparkle). SynthID is invisible and harmless.

---

## Veo 3.1 (Video Generation)

**Provider**: Google DeepMind
**Access via**: Kie.ai API (`https://api.kie.ai/api/v1/veo/generate`)

### Watermark behavior:
1. **Visible watermark**: Corner watermark applied by default in Gemini app
   - Cannot be disabled on free tier
   - Google Flow Ultra ($249.99/mo) can toggle it off
   - **Kie.ai paid API**: Likely NO visible watermark (third-party API proxy)
   - NEEDS TESTING with our API key

2. **Invisible SynthID**: Applied to ALL videos
   - Survives compression, cropping, filtering, frame rate changes
   - Research shows 79% bypass rate (IEEE S&P 2025) but complex
   - Invisible to humans — not an issue for YouTube

3. **Custom watermark parameter**: Kie.ai API has `"watermark"` field
   - Used for adding YOUR OWN brand watermark text
   - We leave this empty/omitted

### Input image SynthID:
When feeding a Nano Banana Pro image (with SynthID) into Veo 3.1:
- SynthID is invisible, so it won't affect video quality
- Veo processes the image as-is — no watermark "removal" happens
- The output video gets its own SynthID watermark

### Conclusion for our workflow:
**Test the Kie.ai paid API output.** If no visible watermark → no action needed. If visible watermark present → use Kie.ai's watermark remover or a third-party tool.

---

## Shotstack (Video Rendering/Stitching)

**Sandbox endpoint**: `https://api.shotstack.io/stage/render`
**Production endpoint**: `https://api.shotstack.io/v1/render`

### Sandbox behavior:
- Adds Shotstack watermark to all rendered videos
- Free to use for testing
- Same API, different URL path

### Production behavior:
- No watermark
- Pay-per-render pricing

### Our approach:
- **Phase 1 (current)**: Use sandbox → export to Google Drive (watermarked, for testing)
- **Phase 2 (production)**: Switch to `v1` endpoint → no watermark → auto-upload to YouTube

---

## Sources
- https://www.aifreeapi.com/en/posts/nano-banana-pro-watermark-removal
- https://www.aifreeapi.com/en/posts/nano-banana-pro-watermark-commercial-use
- https://www.aifreeapi.com/en/posts/veo-3-1-watermarks-synthid
- https://docs.kie.ai/veo3-api/generate-veo-3-video
- https://shotstack.io/docs/api/
