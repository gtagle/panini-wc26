# Panini WC26 Tracker

A fast, offline-capable tracker for the Panini FIFA World Cup 2026 sticker album (980 stickers, 48 teams). Track owned stickers, spares for trading, and generate WhatsApp-ready missing/spares lists.

**Live app:** https://gtagle.github.io/panini-wc26/

- All data stays on your device (localStorage + IndexedDB, with automatic recovery).
- Move progress between devices with Backup → Import (Trade & Sync tab).
- Installable: open on your phone → Share → *Add to Home Screen*.

## Development

`index.html` is generated — edit `src_template.html` (app) or `appdata.json` (sticker checklist), then:

```
python3 build.py
```

Checklist data sourced from the official Panini WC26 album structure (00 + FWC1–19 specials, 48 teams × 20 stickers; slots 1–2 foil badges, 13 team photo).
