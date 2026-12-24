---
id: 4411956075027
title: "Clean install OptiSigns on Raspberry Pi/Linux"
url: https://support.optisigns.com/hc/en-us/articles/4411956075027-Clean-install-OptiSigns-on-Raspberry-Pi-Linux
category: "Troubleshooting"
section: "Raspberry Pi / Linux"
updated_at: 2026-11-25T17:53:58Z
---

# Clean install OptiSigns on Raspberry Pi/Linux

**Article URL:** https://support.optisigns.com/hc/en-us/articles/4411956075027-Clean-install-OptiSigns-on-Raspberry-Pi-Linux

## Metadata
- **Category:** Troubleshooting
- **Section:** Raspberry Pi / Linux

---

To completely clean out old installation of OptiSigns on Linux or Raspberry Pi

Please run:

rm -rf ~/.config/OptiSigns  
rm ~/.config/autostart/'OptiSigns Digital Signage.desktop'

Also delete the long string text on this ~/.config folder

Then install the new AppImage download from [https://www.optisigns.com/download](https://www.optisigns.com/download)
