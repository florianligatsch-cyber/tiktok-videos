# TikTok-Studio: so entsteht ein Video

Hochformat 1080x1920, 30 fps, mindestens 62 Sekunden, Deutsch, eine abgeschlossene Story pro Video.

1. **Story**: 850-950 Zeichen, kurze Saetze. Haken im ersten Satz, Wendung am Schluss, letzte Zeile ist eine Frage an die Zuschauer. Nichts aus `themen.md` wiederholen, danach dort eintragen.
2. **Stimmen** (Speko `audio_synthesize`): ganze Erzaehlung in EINEM Aufruf, Figuren einzeln. Guenstig und natuerlich: Anbieter `inworld`, Stimmen `Reinhard` (m) und `Annika` (w), rund 0,02 $ je Video. Fuer Figuren sparsam `minimax` (`German_SweetLady`, `English_ReservedYoungMan`) oder `cartesia` (`b7187e84-fe22-4344-ba4a-bc013fcb533e` m, `38aabb6a-f52b-4fb0-a3d1-988518f4dc06` w). Die WAV-Dateien landen unter /tmp/claude-tool-results/.
3. **Wortzeiten**: `audio_transcribe` mit `synthesis_id`, `language: de`, `word_timestamps: true`, `_save_result_to_file: true`.
4. **Ton** (`audio.py`, Beispiele fuer sechs Stories): Text nach Saetzen mit `|` trennen, Figurenzeile als `@datei:Name:Text`. Woerterbuch `S` (Text), `TR` (Endung der Transkript-Datei), `GAP` (Pausen nach Zeile), `FX` (Geraeusch, Zeile, Versatz), Musik in `music()`. WAVs vorher als `a/<name>.wav` (mono, 48 kHz) ablegen. Ergebnis: `a/<k>_mix.wav` und `a/<k>.json`. Alte Stories aus den Woerterbuechern nehmen, wenn ihre WAVs fehlen.
5. **Bild**: neue Datei `s_<k>.js` mit `SC.<k>={draw(){...},over(){hook(...);caps({...})}}`. Helfer in `lib.js`: `bt(i,j)` = zwischen Zeile i und j, `P(i,dauer,versatz)` = Fortschritt ab Zeile i, `talk('Name')` = Mundbewegung. Untertitel bei y 1420-1580, rechts unten ist TikToks Knopfleiste.
6. **Pruefen**: `python3 render.py <k> sheet` baut `sh_<k>.jpg` mit einem Bild pro Satz. Ansehen und korrigieren, dann `python3 render.py <k> go` (rund 2 Minuten).
7. Unter 45 MB halten (`-b:v 6500k`, falls groesser), nach `videos/` legen, pushen. Oeffentliche Adresse: `https://raw.githubusercontent.com/florianligatsch-cyber/tiktok-videos/studio/videos/<name>.mp4`

Stile abwechseln: Strichmaennchen (z), Frucht-/Geraete-Drama (f, k), Ueberwachungskamera (i), Weltraum (s), Regel-Grusel (r) und neue.
Keine bekannten Figuren, Marken oder echten Personen.
