# Cronch Recovery

An unofficial OrangeFox 12.1 fork. It targets the Ceres tablet first and uses the separate Ceres device tree. This is development source, **not a flashable build**. No device testing or releases during this QEMU-only phase.

- A new left status badge uses original artwork. About keeps the real OrangeFox build ID and credits.
- Advanced → Cronch tools → Live recovery log uses the native scrollable console. It follows the bottom and lets you scroll back.
- Rescue Check reads the active slot reported by recovery and the current storage statistic. It does not mount, switch slots, or assume the inactive slot is usable.
- The Coop is a lore-only menu with no partition or shell actions.

The UI parser check is `python3 cronch/check_theme.py`. For an Android build, sync the pinned OrangeFox 12.1 minimal manifest, use this repository as `bootable/recovery`, and use the Ceres device tree separately. Firmware dumps, device keys and build outputs do not belong in this repository.

Still to verify: rendering in a rebuilt OrangeFox guest, navigation, later physical display and USB. Still to implement: confirmed log export, backup preflight and a new splash animation. Keep all upstream notices and license terms intact. The art starts from `cronch/chicken.svg` and does not include a vendor emoji.
