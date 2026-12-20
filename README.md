# SlateOS ISO

> **SlateOS is a fork of [Raye Linux](https://github.com/Raye-Linux) 2.0.** This repository comes from [Raye-Linux/iso](https://github.com/Raye-Linux/iso), renamed and restyled for SlateOS (grey accent, SlateOS logo). Raye Linux's copyright notices and licences are kept as they were; SlateOS's own changes are under the same licences.

The build of the SlateOS live image, and the packages that turn a plain
Ubuntu base into Slate (`packages/`): the archive keyring, the base system
settings, the desktop, gaming and Windows-apps sets, and the tuning.

- `build.sh` builds the packages and the image
- `config/` what goes into the image
- `boot/` the boot menu
- `packages/` the Slate base packages
- `tools/` release and test tools
- `VERSION` the release number, which every other repo mirrors

## Build

On a Debian or Ubuntu machine (a VM is fine; the build needs real mounts):

    sudo apt install --no-install-recommends mmdebstrap ubuntu-keyring aptly \
        squashfs-tools xorriso mtools dosfstools debhelper build-essential \
        apt-cacher-ng nginx-light
    git clone https://github.com/Slate-Inside/iso
    git clone https://github.com/Slate-Inside/theme
    git clone https://github.com/Slate-Inside/installer
    cd iso && sudo ./build.sh

`./build.sh packages` rebuilds only the Slate packages, `./build.sh iso`
redoes the image. The image boots on UEFI, with Secure Boot on or off.

## Test

    tools/slate-tests              # every test suite of the repos found next to this one
    tools/slate-tests list         # what it would run

## Publishing

`tools/publishing.md` explains the release tools. Settings are in
`tools/release.conf`; the values for one machine go in
`tools/release.local.conf`, which is not in git.

## License

GPL-3.0-or-later (`LICENSE`).

## Links

- Website: https://slateinside.com
- Discord: https://www.slateinside.com/discord (questions, bug reports, news)
