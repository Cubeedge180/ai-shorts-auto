# Shotstack Setup Guide

## API Key
- **Sandbox**: `$SHOTSTACK_API_KEY`
- **Production**: (to be obtained after sandbox testing)

## Endpoints
- **Sandbox**: `https://api.shotstack.io/stage/render` — adds watermark
- **Production**: `https://api.shotstack.io/v1/render` — no watermark

## Google Drive Integration Setup

1. Go to https://dashboard.shotstack.io/integrations
2. Find "Google Drive" option
3. Click "Configure"
4. Click "Connect to Google Drive"
5. Complete OAuth authorization flow
6. This grants Shotstack permission to upload files to your Drive

## Google Drive Folder ID

To find your folder ID:
1. Open Google Drive
2. Navigate to the target folder
3. Copy the ID from the URL: `https://drive.google.com/drive/folders/<FOLDER_ID>`

## Switching to Production

When ready to go live:
1. Change ALL Shotstack API calls from `stage` to `v1` in the URL
2. The API key may remain the same (check Shotstack dashboard)
3. Remove the Google Drive destination (or keep for backup)
4. Re-enable YouTube upload node
5. Test once with production endpoint before enabling schedule

## Pricing
- Sandbox: Free (watermarked output)
- Production: ~$0.05 per render for basic video stitching
- HD resolution renders may cost more

## Render Capabilities
- Stitch multiple video clips sequentially
- Add text overlays (HTML/CSS)
- Crossfade transitions between clips
- Export to Google Drive, S3, or Shotstack hosting
- Output formats: mp4, gif, mp3
- Resolutions: sd, hd (1080p)
- Aspect ratios: 16:9, 9:16, 1:1, 4:5, 4:3
