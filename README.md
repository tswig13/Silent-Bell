# The Silent Bell

A dark side-scrolling platformer RPG that plays in the browser, upright or sideways, and works offline once installed.

**Play:** https://tswig13.github.io/Silent-Bell/

## Underbell

The same world told another way, as an isometric action RPG: generated floors, loot, skills and eight bosses. It is a separate game with its own save.

The old well in the village starts the long fall, a roguelite mode: 12 floors on one life with a fresh hero, a boon on every floor, a choice of three ways after each boss, and echoes to spend on lasting upgrades. The campaign hero is kept safe while a run is going.

**Play:** https://tswig13.github.io/Silent-Bell/underbell/

## Install on a phone

- **iPhone:** open the link in Safari, tap Share, then Add to Home Screen. Open it once from the new icon while online.
- **Android:** open the link in Chrome, then choose Install app or Add to Home screen from the menu.

The two games install separately, each from its own link.

Progress is kept on the device. To move it, use Bag, then Save code (in Underbell: Bag, Menu, Save code).

## Changing the game

Edit `source/game.html` (The Silent Bell) or `source/underbell.html` (Underbell), then run `python3 source/build.py`. That rebuilds `index.html`, `sw.js` and the manifest, at the top of the repository and in `underbell/`.
