# Changelog

## 4.0.0

### Changed

- The `.dat` file is the same as in 1.0.1, byte for byte.
- `ParentCohort` in the text exemplars is now written in Group, Instance, Type order, the order Reader uses (for example
  `{0x07BDDF1C,0x00000001,0x05342861}`), instead of Type, Group, Instance. `tools/build_dat.py` reads that order,
  writes Type, Group, Instance into the binary exemplar as before, and stops with an error on a file in the old order.

## 1.0.1

First release built from this repository by GitHub Actions.

### Changed

- The release archive is built from the text sources and attested by GitHub Actions; the `.dat` file is the same as in 1.0.0, byte for byte.
- The readme in the archive is now a short page that opens the online documentation at
  [camteam.github.io](https://camteam.github.io/docs/feature-guides/maxis-buildings-blocker/); `readme.css` is no longer included.

## 1.0.0

First version imported into this repository, identical in content to the released `Colossus Addon Mod - Maxis Buildings Blocker (V 1.0.0)` archive.

### Added

- 67 Maxis building exemplars without Item Icon, Item Order and Lot Resource Key, so only the CAM copies of those buildings appear in the build menus.
- 2 empty exemplars that disable the Maxis Casino and Opera House lots.
- The source is kept as text on GitHub, and releases are built and attested by GitHub Actions.
