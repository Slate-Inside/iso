# SlateOS 1.0

SlateOS 1.0 is our first release, December 2026. It is a complete desktop
built on Ubuntu, with its own Slate desktop, Store, Settings and File
Explorer, Windows programs and games through Slate WinLayer and Slate
Proton, and updates that install by themselves.

Français : https://dl.slateinside.com/iso/1.0/release-notes-1.0.fr.md

## Install

Download the image from https://slateinside.com/en/download/, check it, and
write it to a USB stick of 8 GB or more with Rufus (DD Image mode),
balenaEtcher or Ventoy. Start the computer from the stick (often F12, F11,
F8 or Esc at power on), try SlateOS, then click Install.

Once installed, Slate Update keeps SlateOS current: you never need a new
download to get fixes.

## What you get

- **Three desktops.** Slate, Slate on Hyprland, and KDE Plasma as KDE makes
  it. Switch in Settings > Personalization > Desktop environment.
- **Windows programs and games.** Install them from the Store or open a
  `.exe`: Slate WinLayer runs programs, Slate Proton runs Steam games. Where
  Vulkan is missing (older Intel graphics), Direct3D is drawn with OpenGL.
- **Games.** Game mode puts the game scheduler on performance for the whole
  game, and Slate Update waits for the end of your game before it
  downloads, installs or restarts.
- **Slate account.** Sign in to keep your settings and profile.
- **Store.** Linux apps, Flatpaks and Windows programs in one place; a
  removal that would take the desktop with it is refused.
- **Slate kernel 7.3.8** with BBRv3 for faster networking.

## Known issues

- The boot menu and installer of this image say "2.0". It is SlateOS 1.0:
  after you install, the first update makes the system say 1.0 everywhere.
- Russian is not complete yet in Settings and the Store.
- In the light theme, the small folder icons in File Explorer are black.

## Report a problem

Write to bonjour@slateinside.com. Say what computer you have, what you did,
what you expected and what happened. A photo of the screen helps.

SlateOS is built from Raye Linux 2.0 and based on Ubuntu. It is not
affiliated with or endorsed by Canonical Ltd.
