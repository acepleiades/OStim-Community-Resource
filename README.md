# OStim Community Resource

[Download OCR and check plugin requirements](https://acepleiades.github.io/OStim-Community-Resource/) · [Build a Papyrus interaction](https://acepleiades.github.io/OStim-Community-Resource/#authors) · [Latest release](https://github.com/acepleiades/OStim-Community-Resource/releases/latest)

These are resources for streamlining the development and integrating OStim mods between themselves, including custom-voiced characters and gameplay mods. I want the license to be as open as possible, however I am not the author of some assets.<br>
The meshes and textures (files inside those respective folders) are used with permission of the authors and you need to consult the instructions on their webpages if you want to use it.<br>
.esp files have been created with the Creation Kit and are subject to its Terms of Service.<br>

# Meshes and Texture Credits
Novelyst – Reverie<br>
LogRaam or Gabriel Mailhot for Eyes of Beauty<br>
Kalilies - KS Hairdos SSE<br>
lthot - Brows SSE

## OStim Standalone 7.5.2a compatibility

The updated actions use [OStim Standalone's action definitions](https://github.com/VersuchDrei/OStimNG/tree/7.5.2a/data/SKSE/Plugins/OStim/actions), including role statistics and tags. The secondary actions have their own IDs. Only the native actions register shorthand aliases such as `kiss` and `fingering`.

- For two actors performing the same licking action, give the first actor `lickingpenis` and the second `3pp_lickingpenis` with the same explicit target. Set `muted` on the second action to prevent a second action sound. The secondary action still contributes stimulation, applies the tongue expression and establishes the partner.
- Add `audiblebreathing` on the secondary actor to request the regular voice channel. NEET Moan provides breathing for this condition. Stock voices can supply a normal moan. Additional actions with `muffled` still take precedence.
- Use `tonguepose` to keep the tongue expression and mouth requirements while allowing regular breathing. Keep `tongueout` when muffling is intentional. The opt-in `3pp_kissing_breathing` and `testicularlicking_breathing` variants preserve the recipient's normal behavior and allow the acting character to use `audiblebreathing`.
- `sleeping` and `teasing` are facial cues. They supply no stimulation or sounds.

Rebuild the derived definitions from a matching OStim checkout before regenerating NetFX. Run `python tools/sync_ostim_actions.py ../OStimNG/data` from the OCR root. Add `--check` to compare the generated data without writing. The generator preserves deliberate role-specific audio differences. OStim's [upstream license](https://github.com/VersuchDrei/OStimNG/blob/7.5.2a/LICENSE) accompanies its source.
