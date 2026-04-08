# Release Notes: Photo Upload v2.0

**Launch Date:** March 27, 2026

Hey team,

We're finally rolling out the v2.0 update for the photo upload flow today! A lot of work went into rewriting the pipeline, so here's a quick rundown of what's going live:

### What Changed
- **New AI Compression:** Switched out the old image cruncher for a new ML-based compression algo. It should drastically lower file sizes before they hit the wire.
- **Faster Uploads:** Thanks to the new compression and some backend tweaks, uploads should feel significantly snappier overall.
- **New Filters:** We sneaked in a few new camera filters as requested by the marketing team. 

### Known Risks & Watchouts
Just a heads up on a few things we're keeping an eye on as we launch this:
- **Higher memory footprint:** The new AI upload pipeline takes up more RAM locally. Older phones might feel it.
- **Scale testing:** While we tested the new compression algorithm pretty extensively internally, we haven't tested it at massive scale in the wild yet. Let's watch our backend latency metrics closely.
- **Low RAM devices:** We're anticipating possible slowness on devices with <2GB RAM. If support tickets spike around this, we might need to push a hotfix to disable the AI compression on lower-end devices.

Let's monitor the rollout over the next few days and sync if we see any spikes in crash rates or tickets.
