# PostPet DS: English translation

A fan-made English translation of **PostPet DS: Yumemiru Momo to Fushigi no Pen**
("Dreaming Momo and the Mystery Pen"), a Japan-only Nintendo DS game from 2009.

| Petting | Bath time | Feeding a snack |
|:---:|:---:|:---:|
| ![Petting Momo on the care screen](images/petting.png) | ![Washing Momo in the bath](images/bath.png) | ![Giving Momo a Caesar Salad](images/snack.png) |
| **Talking to Tetsu** | **Shopping at Fashion D&G** | **Decorating your room** |
| ![Tetsu, the patisserie owner, talking](images/tetsu.png) | ![The clothes shop and its item list](images/shop.png) | ![A room with pink furniture](images/room.png) |
| **Title screen** | **Story** | **Name entry** |
| ![Title screen](images/title.png) | ![Prologue](images/prologue.png) | ![English name keyboard](images/name.png) |

## What is translated

- **Text:** the story, dialogue, items, mail and help text.
- **Graphics:** most menus, buttons, labels and badges that are drawn as pictures.
- **Keyboard:** the name keyboard opens on English letters.

The title logo is left in Japanese on purpose.

## How to play

You need your own copy of the Japanese game. **No ROM is included here, so please don't ask for one.**

| Original ROM | |
|---|---|
| Size | 67,108,864 bytes |
| CRC32 | `0F22B399` |
| SHA-1 | `d73a853815fea8e954a32f1c1a1832909b5556c6` |

1. Download the `.bps` file from the [latest release](../../releases/latest).
2. Open a BPS patcher, such as [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) in your browser or Floating IPS.
3. Choose your original ROM and the patch, then apply it.
4. Play the new ROM in a DS emulator or on a real DS with a flashcart. Most testing was done in DeSmuME.

If you have Python 3, you can use the included script instead:

    python3 apply_bps.py "PostPet DS (Japan).nds" patch/postpet-ds-english-v1.4.bps "PostPet DS (English).nds"

The patched ROM should be 58,125,000 bytes with CRC32 `F5F02D4F`. It is smaller than the original because the empty space at the end is left out.

## Known issues

- A few signs drawn into the scenery may still be in Japanese.
- The whole game has not been played through in English yet, so later parts may have problems. Save often.
- Savestates only work with the version they were made in.

Found a bug or some leftover Japanese? Please open an [issue](../../issues) and say where you were in the game. A screenshot helps a lot.

## Changes

- **v1.4:** Fixed PicMemo request titles being cut off, and dialogue that left stray words on their own line or page. Some lines were reworded slightly to fit.
- **v1.3:** Fixed letters from characters being cut off at the bottom of the page after PicMemo requests. Some were reworded slightly to fit.
- **v1.2:** Translated the leftover Japanese graphics: PicMemo camera, album and trade menus, pet status labels, prompts, and the pictures in the help guide. Fixed trade messages that ran out of their box. Fixed a graphics loading fault in v1.0 and v1.1 that could leave some screens black.
- **v1.1:** Fixed text running past its box on the registration screen.
- **v1.0:** First release.

## Credits

- **fursoftware:** project
- **Claude (Anthropic):** translation, programming and testing
- **M PLUS Rounded 1c** (SIL Open Font License), used for lettering in the graphics
- **DeSmuME**, used for testing

This is an unofficial, non-commercial fan project. It is not affiliated with or endorsed by So-net, Marvelous or AlphaDream.
PostPet and the original game belong to their respective owners.
