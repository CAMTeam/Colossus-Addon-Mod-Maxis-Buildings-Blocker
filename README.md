<div align="center">

# Colossus Addon Mod — Maxis Buildings Blocker

**Readable source of the Colossus Addon Mod (CAM) Maxis Buildings Blocker for SimCity 4**

[![License: LGPL v2.1](https://img.shields.io/badge/License-LGPL_v2.1-blue.svg)](LICENSE)
[![Game: SimCity 4](https://img.shields.io/badge/Game-SimCity%204-orange.svg)](#requirements)
[![Version: 1.1.641](https://img.shields.io/badge/SC4-1.1.641%20(digital)-green.svg)](#requirements)
[![Release](https://img.shields.io/github/v/release/CAMTeam/Colossus-Addon-Mod-Maxis-Buildings-Blocker?label=Release)](../../releases/latest)
[![Build](https://github.com/CAMTeam/Colossus-Addon-Mod-Maxis-Buildings-Blocker/actions/workflows/build.yml/badge.svg)](../../actions/workflows/build.yml)

</div>

---

## Table of contents

- [About](#about)
- [How it works](#how-it-works)
- [Package](#package)
- [Blocked buildings](#blocked-buildings)
- [Repository structure](#repository-structure)
- [File format](#file-format)
- [Building the .dat file](#building-the-dat-file)
- [Releases](#releases)
- [Changelog](CHANGELOG.md)
- [Requirements](#requirements)
- [Installation](#installation)
- [Uninstallation](#uninstallation)
- [Contributing](#contributing)
- [Credits](#credits)
- [License](#license)

## About

The **Colossus Addon Mod (CAM)** replaces many Maxis civic, park, reward, utility and power buildings with its own versions. Without a blocker, the original Maxis buildings stay in the build menus next to the CAM ones, and players end up plopping the wrong building.

The **Maxis Buildings Blocker** removes **67 Maxis buildings** from the build menus, so only the CAM version of each building is left. It also disables two Maxis lots, the **Casino** and the **Opera House**, that would otherwise still show a second copy of a building.

Buildings already in your cities are not affected: existing Maxis buildings stay where they are and keep working. The blocker only changes what you can build from now on.

This version replaces the `CAM_Maxis_Buildings_Blocker.dat` included in **SC4 System Integration Module (SIM) 4.0.1**, which still left several Maxis buildings, the power plants among them, visible in the menus.

The player and modder documentation is online at **[camteam.github.io](https://camteam.github.io/docs/feature-guides/maxis-buildings-blocker/)**; the readme in the release archive opens it.

This repository stores the content of the mod's `.dat` file as **plain text**, so every change can be reviewed, compared and tracked with Git instead of being hidden inside a binary package. The release archive is built automatically from these sources, with the same layout as the hand-made archive.

## How it works

Each blocked building keeps every other value unchanged; the blocker only removes the three properties that place it in a menu:

| Property | ID | Effect of removing it |
|---|---|---|
| Item Icon | `0x8A2602B8` | No button in the menu. |
| Item Order | `0x8A2602B9` | No position in the menu. |
| Lot Resource Key | `0xEA260589` | The Maxis building no longer points to its Maxis lot, so the lot cannot appear in the menus either. |

The Casino (`0x6A482105`) and Opera House (`0x2A4946FB`) lot exemplars are replaced by empty exemplars, which disables those lots.

The `.dat` file is installed in `900-overrides`, so it loads after the Maxis files and after SIM.

## Package

| Package | `.dat` file | Entries | Description |
|---|---|:---:|---|
| [Maxis Buildings Blocker](CAM_Maxis_Buildings_Blocker) | `900-overrides/CAM/1 Blocker/CAM_Maxis_Buildings_Blocker.dat` | 69 | 67 Maxis building exemplars without menu properties and 2 disabled Maxis lot exemplars. |

## Blocked buildings

Each Maxis building below is replaced in the menus by the CAM building with the ID in the last column.

<details>
<summary><b>Civic (education, health, police, fire, jail) (17)</b></summary>

| Maxis building | Maxis ID | CAM building ID |
|---|---|---|
| `CV10x24_SmallLibrary_0319` | `0x03190000` | `0xD3841676` |
| `CV12x14_2engineStationHouse_0310` | `0x03100000` | `0x640875EE` |
| `CV12x14_urgentcareclinic_0311` | `0x03110000` | `0x073D7BE2` |
| `CV19x15_DeluxeFireStation_038E` | `0x038E0000` | `0xA3DB5600` |
| `CV24x22_ScienceHistoryArtMuseum_031D` | `0x031D0000` | `0x835C93DA` |
| `CV24X24_4carLocalPrecinct_030C` | `0x030C0000` | `0xD1CE0B65` |
| `CV28x28_K-8SmallSchool_0314` | `0x03140000` | `0x6440BC0C` |
| `CV32x28_36carLocalPrecinct_030F` | `0x030F0000` | `0x468FD65F` |
| `CV32x32_4engineStationHouse_030B` | `0x030B0000` | `0xD7C564C4` |
| `CV38x48_Jail_0337` | `0x03370000` | `0xA2B88DC7` |
| `CV40x36_DeluxePrecinct_0386` | `0x03860000` | `0xACCCDC74` |
| `CV44x44_CityCollege_031C` | `0x031C0000` | `0xE51F11DC` |
| `CV44x44_LargeMedicalCenter_0313` | `0x03130000` | `0xBAF82E52` |
| `CV48x48_larger_elementary_school_0385` | `0x03850000` | `0x7E728AD1` |
| `CV56x28_9-12LargeSchool_0317` | `0x03170000` | `0x5DA1D007` |
| `CV67x95_large-high-school_0389` | `0x03890000` | `0xC4B4329F` |
| `CV9X7_PoliceKiosk_0388` | `0x03880000` | `0x5D621FE4` |

</details>

<details>
<summary><b>Parks (25)</b></summary>

| Maxis building | Maxis ID | CAM building ID |
|---|---|---|
| `PZ11x9x11_Gazebo_1DDE` | `0x6A636337` | `0xED71D0A0` |
| `PZ16x32x2_tennis-court_298F` | `0x298F0000` | `0x8ED460E1` |
| `PZ17x9x15_RangerStation_1F34` | `0x1F340000` | `0xB7F078C3` |
| `PZ1x1_Cement_4ab05a12` | `0x4AB05A12` | `0x420C6C28` |
| `PZ1x1_Grass_4ab05a13` | `0x4AB05A13` | `0x213374F7` |
| `PZ1x1_ParkBasketball1_8a635ad0` | `0x8A635AD0` | `0x04B40498` |
| `PZ1x1_ParkFlowerGarden1_2a635ab0` | `0x2A635AB0` | `0x03A60593` |
| `PZ1x1_ParkFlowerGarden2_2a635acf` | `0xEA8756CF` | `0x07C65B47` |
| `PZ1x1_ParkFlowerGarden3_2a635ad0` | `0xEA8756D0` | `0x2A97E8B4` |
| `PZ1x1_ParkGreens1_4a635a8a` | `0x4A635A8A` | `0xA48695F9` |
| `PZ1x1_ParkGreens2_4a635a8b` | `0x4A635A8B` | `0x34DC0527` |
| `PZ1x1_ParkGreens3_4a635a8c` | `0x4A635A8C` | `0x182F41EB` |
| `PZ1x1_ParkPlayground1_6a636333` | `0x6A636333` | `0xB47406A3` |
| `PZ1x1_ParkVictoryGarden1_0a635a90` | `0x0A635A90` | `0x18161EF7` |
| `PZ1x1_ParkVictoryGarden2_0a635a91` | `0x0A635A91` | `0x4FB0D650` |
| `PZ1x1_ParkVictoryGarden3_0a635a92` | `0x0A635A92` | `0xA3153319` |
| `PZ1x1_ParkVictoryGarden4_0a635a93` | `0x0A635A93` | `0x3A563CED` |
| `PZ1x1_Playground2_6a636334` | `0x6A636334` | `0xA615C441` |
| `PZ1x1_Plaza1` | `0x4A635AD2` | `0x70BC7180` |
| `PZ1x1_Plaza2` | `0x4A635AD3` | `0x9DE24D07` |
| `PZ1x1_Plaza3` | `0x4A635AD4` | `0xCD68BB2E` |
| `PZBaseball16x16x11_Backstop_1DBE` | `0x1DBE0000` | `0xCEBC4526` |
| `PZPark3x6x5_Lifeguardtower_1DDD` | `0x1DDD0000` | `0x6387BEB8` |
| `Pzskate1x1_skateboardpark1` | `0x6A636339` | `0x49B1163D` |
| `Pzsoc3x8x3_goalpost_1E17` | `0x1E170000` | `0x7D4F6A2A` |

</details>

<details>
<summary><b>Rewards and landmarks (12)</b></summary>

| Maxis building | Maxis ID | CAM building ID |
|---|---|---|
| `RW112x128_MnrLgStadium` | `0x03440000` | `0xA3B039BF` |
| `RW144x128_MjrLgStadium` | `0x03280000` | `0xE227200C` |
| `RW24x30_PrivateSchool2_0379` | `0x03790000` | `0x7234A17A` |
| `RW24x30_PrivateSchool3_037A` | `0x037A0000` | `0x9267E7BE` |
| `RW24x30_PrivateSchool_0318` | `0x03180000` | `0x4DFF21E0` |
| `RW30x44_MainCityLibrary_031B` | `0x031B0000` | `0xE56B15D9` |
| `RW36x50_DiseaseCtr_033F` | `0x033F0000` | `0xB2C16571` |
| `RW42x38_MajorArtMuseum_033C` | `0x033C0000` | `0x6B4F4B2B` |
| `RW44x28_UnivAdminTower_033D` | `0x033D0000` | `0xBAFDAF2C` |
| `RW44x50_OperaHouse_032B` | `0x032B0000` | `0x12383A55` |
| `RW64x64_Casino_033A` | `0x033A0000` | `0x6D0F1CD1` |
| `RW64x64_Prison_0338` | `0x03380000` | `0x21483528` |

</details>

<details>
<summary><b>Power and recycling (9)</b></summary>

| Maxis building | Maxis ID | CAM building ID |
|---|---|---|
| `Up26x8_WindPower_1F45` | `0x1F450000` | `0x024059E9` |
| `Up44x32_Recycling Center_0368` | `0x03680000` | `0x9BAAB398` |
| `Up64x64_CoalPowerPlant_1F4D` | `0x1F4D0000` | `0xE0C896CC` |
| `Up64x64_NaturalGasPowerPlant_1F43` | `0x1F430000` | `0xC9FBC2CD` |
| `Up64x64_OilPowerPlant_1F42` | `0x1F420000` | `0x46DF0D2F` |
| `Up64x64_WastetoEnergy_1F47` | `0x1F470000` | `0x97F38E39` |
| `Up64x80_NuclearPowerPlant_1F3F` | `0x1F3F0000` | `0x055D65AE` |
| `Up80x80_HydrogenPowerPlant_1F46` | `0x1F460000` | `0x78A0F71A` |
| `Up94x94_SolarPowerPlant_1F44` | `0x1F440000` | `0xB031EC3E` |

</details>

<details>
<summary><b>Water (4)</b></summary>

| Maxis building | Maxis ID | CAM building ID |
|---|---|---|
| `Uw14x14_WaterPumpingStation_1F49` | `0x1F490000` | `0x45593173` |
| `Uw15x15_WaterTower_1F4A` | `0x1F4A0000` | `0xFBAFF7CA` |
| `Uw32x14_LargeWaterPumpingStation_0387` | `0x03870000` | `0x80903CE7` |
| `Uw32x18_WaterPurificationPlant1_1F4B` | `0x1F4B0000` | `0x1083AE23` |

</details>

Not blocked on purpose:

- the landmarks and reward buildings that the CAM overrides directly, with the same ID: there is nothing to block, only the CAM version exists;
- the transportation buildings and the marina, which have no CAM copy.

## Repository structure

The `.dat` file is stored as a folder with the same name, with one subfolder per entry type. [`package/`](package) holds the files shipped as-is in the release archive, and [`tools/`](tools) contains the build scripts.

```text
.
├── CAM_Maxis_Buildings_Blocker/        → 900-overrides/CAM/1 Blocker/CAM_Maxis_Buildings_Blocker.dat
│   ├── Exemplar/                         building and lot exemplars
│   └── dbpf_index.txt                    header dates and entry order of the released file
├── package/                            → copied unchanged into the release archive
│   └── readme_Colossus_Addon_Mod_-_Maxis_Buildings_Blocker.html   opens the online documentation
├── tools/
│   ├── build_dat.py                    builds the .dat file
│   └── make_package.py                 assembles the release folder
├── VERSION                             release version (MAJOR.MINOR.PATCH)
└── .github/
    ├── workflows/                      build, release and sc4pac workflows
    └── dependabot.yml
```

Entry files are named `<Exemplar Name> (0xGROUP-0xINSTANCE).txt`, for example `CV10x24_SmallLibrary_0319 (0x07BDDF1C-0x03190000).txt`.

## File format

### Exemplars

Exemplars are stored as SC4 **text exemplars** (`EQZT1###`), the format used by Reader and iLive's Reader:

```text
EQZT1###
ParentCohort=Key:{0x00000000,0x00000000,0x00000000}
PropCount=0x00000001
0x00000020:{"Exemplar Name"}=String:1:{"RW5x4_Casino_033a-invalidated-for-MZ"}
```

`ParentCohort=Key:{...}` gives the parent cohort in **Group, Instance, Type** order, as Reader writes it (the binary exemplar stores it as Type, Group, Instance). The build script converts between the two and stops with an error if a file uses the Type, Group, Instance order.

Each property line follows the pattern `0xPROPERTYID:{"Name"}=Type:Reps:{values}`, where `Reps` is `0` for a single value and the number of values for a list.

- Property names come from [New_Properties.xml-patches](https://github.com/UlisseWolf/New_Properties.xml-patches).
- All values are written losslessly: converting a text file back to binary gives exactly the original entry, byte for byte.

### TGI files

Next to every entry there is a `.TGI` file with three lines: the **Type**, **Group** and **Instance** IDs of the entry inside the `.dat` package.

```text
6534284A
07BDDF1C
03190000
```

### DBPF index

[`dbpf_index.txt`](CAM_Maxis_Buildings_Blocker/dbpf_index.txt) keeps the header dates and the entry order of the released `.dat` file. The build script writes the entries in that order with those dates, so the file built from the unmodified sources is **identical, byte for byte**, to the released `CAM_Maxis_Buildings_Blocker.dat`. New entries that are not listed there are added after the listed ones, in TGI order.

## Building the .dat file

### With the build script (recommended)

The [`tools/build_dat.py`](tools/build_dat.py) script assembles the `.dat` package from the text sources. It needs only **Python 3.8+** and no extra modules.

```bash
# Build the .dat into ./build
python tools/build_dat.py

# Build the .dat to a custom path
python tools/build_dat.py "CAM_Maxis_Buildings_Blocker" -o "out/CAM_Maxis_Buildings_Blocker.dat"
```

The output goes to `build/900-overrides/CAM/1 Blocker/CAM_Maxis_Buildings_Blocker.dat`, the same layout as the release archive, so the `900-overrides` folder can be copied straight into the Plugins folder.

To assemble the complete release folder (`900-overrides` plus the files of `package/`) in `release-package/`, run:

```bash
python tools/make_package.py
```

The script checks every file while building: a malformed line, a wrong `PropCount`, a value count that does not match `Reps` or a duplicate TGI stops the build with the file name and line number.

### Manually with Reader

1. Open **Reader** (or **iLive's Reader**) and create a new, empty file.
2. Right-click in the entry list and choose **Import File**.
3. Select an entry `.txt` file and give it the Type, Group and Instance listed in the matching `.TGI` file.
4. Repeat for every entry in the `.dat` folder.
5. Save the package as `CAM_Maxis_Buildings_Blocker.dat`.

## Releases

The workflows in `.github/workflows` run only for the `master` branch:

- `build.yml` builds the `.dat` file and the release folder with `tools/make_package.py` on every push to `master`
  and every pull request into `master`, and keeps the folder as a workflow artifact. Work on `staging` is built when
  it is merged or proposed into `master`.
- `release.yml` runs for a `vMAJOR.MINOR.PATCH` tag (or `v1.1.0-rc.1` for a prerelease). It refuses tags on commits
  that are not in `master`, tags that do not match the [`VERSION`](VERSION) file and a release readme that does not
  show the same version. Then the reusable workflow of [sc4-dll-actions](https://github.com/memo33/sc4-dll-actions)
  builds `Colossus_Addon_Mod_-_Maxis_Buildings_Blocker_V_<version>.zip`, with the same layout as the hand-made
  archive (`Colossus Addon Mod - Maxis Buildings Blocker (V <version>)/` with `900-overrides/` and the readme),
  attests the zip and the `.dat` file, and leaves them in a draft release.

To release, bump `VERSION` and the version in `package/readme_Colossus_Addon_Mod_-_Maxis_Buildings_Blocker.html`,
merge `staging` into `master`, then tag the merge commit and push the tag:

```sh
git checkout master && git merge staging && git push origin master
git tag v4.0.0 && git push origin v4.0.0
```

Anyone can check a download:

```sh
gh attestation verify Colossus_Addon_Mod_-_Maxis_Buildings_Blocker_V_4.0.0.zip \
  --repo CAMTeam/Colossus-Addon-Mod-Maxis-Buildings-Blocker \
  --deny-self-hosted-runners --signer-repo memo33/sc4-dll-actions \
  --signer-digest c7aa3d2d748a9bd52a573a79f1f6ba78dde6f25f
```

Publishing the draft starts `sc4pac.yml`, which updates the package in an
[sc4pac](https://memo33.github.io/sc4pac/) channel with
[sc4pac-release-action](https://github.com/caspervg/sc4pac-release-action). It skips prereleases and is off until:

1. a fork of the channel exists (default `sebamarynissen/simtropolis-channel`),
2. the environment `sc4pac` (tags `v*` only) has the secret `SC4PAC_FORK_TOKEN`, a fine-grained token with
   *Contents: Read and write* on that fork,
3. the repository variable `SC4PAC_ASSET_ID` names the release zip's asset in the channel (`SC4PAC_CHANNEL` for
   another channel).

Dependabot proposes updates of the actions to `master` once a month.

## Requirements

> [!WARNING]
> From version 2.5 onward, Colossus Addon Mod works **only with the digital version (1.1.641) of SimCity 4** on Microsoft Windows and Linux. On other systems the mod may malfunction and no support is provided.

| Dependency | Purpose |
|---|---|
| [SC4 System Integration Module (SIM)](https://community.simtropolis.com/files/file/36978-sc4-system-integration-module-sim/) 4.0.1 or later | Provides the CAM copies of the blocked buildings |

> [!IMPORTANT]
> Without SIM the blocked buildings cannot be built at all, so install the blocker only together with SIM.

No DLL is required.

## Installation

1. Download the latest archive from [Releases](../../releases/latest), or build the files with `python tools/make_package.py` (see [Building the .dat file](#building-the-dat-file)).
2. Extract (or copy) the `900-overrides` folder into `Documents\SimCity 4\Plugins` (or the equivalent folder if you use a custom Plugins location).
3. The blocker is installed as `Plugins\900-overrides\CAM\1 Blocker\CAM_Maxis_Buildings_Blocker.dat`, replacing the older file shipped with SIM 4.0.1.

## Uninstallation

Delete the `Plugins\900-overrides\CAM\1 Blocker` folder. The Maxis buildings come back in the menus the next time you start the game.

## Contributing

Bug reports and suggestions are welcome through [Issues](../../issues). For changes:

1. Fork the repository and create a branch from `staging`.
2. Edit the text exemplars, keeping the `EQZT1###` format and the matching `.TGI` files. When you add or remove a building, update the tables of this README and of the [online documentation](https://github.com/CAMTeam/camteam.github.io) too.
3. Run `python tools/build_dat.py` to make sure everything still builds, and test the result in game.
4. Open a pull request against `staging` that describes what changes in the game and why.

## Credits

Colossus Addon Mod is developed by the **CAM Team**. The following SimCity 4 community members contributed models, textures and modding support:

Ulisse Wolf · Tyberius06 · Cyclone Boom · CorinaMarie · InvisiChem · Indisguise · BarbyW · Wouanagaine · JMyers2043 · Shoreman905 · Rayden · MAS71 · Jplumbley · Andreas · Callagrafx · Tropod · RippleJet · Tag one · Memo33 · Dragonsteincole · xBlaze89x · paeng · Pegasus

Package assembled by **Ulisse Wolf**. Special thanks to the staff of SC4Evermore, Simtropolis and SC4 Devotion, to the SimCity 4 community and to Maxis.

## License

This project is licensed under the **GNU Lesser General Public License v2.1** — see the [LICENSE](LICENSE) file for details.

SimCity 4 is a trademark of Electronic Arts Inc. This project is not affiliated with or endorsed by Electronic Arts or Maxis.
