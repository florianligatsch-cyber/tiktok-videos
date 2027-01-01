# Studio 3D: Storybot-Stil (Roblox-artige Blockfiguren, Kino-Licht)

Damit entstanden "60 seconds left to exist" (-Storybot-, `shots.js`) und "1 gegen 3" (`beispiel-kampf/`).
Alles in ein Arbeitsverzeichnis kopieren, dazu `mkdir v st`.

1. **Stimmen** (Speko `audio_synthesize`): jede Zeile ein eigener Aufruf, in Reihenfolge der Story. Die WAVs landen in /tmp/claude-tool-results/.
   Englisch, Anbieter `inworld`: **Storybot = `Alex` (immer gleich lassen)**, Baecker/Mann = `Edward`, Frau = `Ashley`, Maedchen = `Sarah`. Ein Video kostet rund 0,03 $.
2. **Zeitplan** (`prep.py`): Zeilen in `T`, Pausen nach Zeile in `gap`, Tonhoehe je Zeile in `af`. Nimmt die neuesten N WAV-Dateien (N oben bei `[-24:]` an die Zeilenzahl anpassen). Ergebnis `v/*.wav`, `tl.json`. `a(zeile,satzteil)` und `b(...)` liefern Start und Ende fuer Bild und Ton.
3. **Bild** (`shots.js`): je Einstellung ein `s(startzeit,(u,q)=>{...})`. Zuerst `cm(...)` (Kamera), dann `town()` oder `roof()`, dann Figuren: `B(...)` = Storybot, `h2/ch(...)` = Menschen, `kid(...)` = Emma, `fade(...)` = Aufloesen in Wuerfel. Kopfhoehe liegt bei y = 5. Gesichter: 9 frech, 10 froh, 12 traurig, 14 erschrocken (Bot); 1 froh, 2 neutral, 3 grinst, 'fShock' (Menschen).
4. **Pruefen**: `node run.js still all .6 && python3 sh.py 8`, Bilder ansehen: Gesichter frei, nichts verdeckt, Untertitel lesbar.
5. **Render**: zwei Haelften gleichzeitig im Hintergrund, `node run.js vid 0 H a.mp4` und `node run.js vid H N b.mp4` (N = Dauer * 30). Dauert 35 bis 45 Minuten.
6. **Ton**: `python3 audio.py` baut `mix.wav` (Musik und Geraeusche an die Zeiten der Story anpassen).
7. **Zusammensetzen**: concat, `-b:v 5600k -maxrate 9000k`, `loudnorm=I=-14:TP=-1.5`, unter 60 MB.

Regeln fuer -Storybot-: komplett Englisch (Stimme, Untertitel, Schilder, Caption, Hashtags). Storybot ist Erzaehler und Hauptfigur: weisser Blockroboter, Bildschirmgesicht, roter Hoodie, Antenne. Haken in den ersten 2 Sekunden, ueber 60 Sekunden, eine fertige Story mit Wendung, Ende laedt zum Kommentieren ein. Erstes Bild muss auch als Vorschaubild gut aussehen.
Keine bekannten Figuren, Marken oder echten Personen.

Schon verwendet auf -Storybot-: 60 seconds left to exist (Namen/verschwinden, Emma); I am worth exactly zero dollars (Preisschilder ueber den Koepfen, Zaehler laeuft ueber; `beispiel-preisschild/`); This clock takes me at midnight (Silvester-Uhr zeigt einen Namen, Kapuzenmann mit Box, Streichholz, Opa Otto ist der Uhrenwaechter; `beispiel-uhr/`); One more lie and my house is gone (Haus schrumpft bei jeder Luege, die Luege ist "I'm fine", Buergermeister im Briefkasten; `beispiel-haus/`); My shadow just ran away (Storybot jagt seinen Schatten bis Sonnenuntergang und ist selbst der Schatten; `beispiel-schatten/` mit eigener `engine.js`: Figuren ohne Schattenwurf); Every word costs me one (Zaehler faellt mit jedem gesprochenen Wort, Wal statt Pizza, Papagei, Emmas erstes Wort, Worte fuer andere sind gratis, "your shoe's untied"; `beispiel-worte/`); Tomorrow's newspaper says I'm gone (Zeitung von morgen, falsch gefaltet: "Storybot gone ... fishing", Kissenanzug, Paket zum Mond, Emma schreibt sie; `beispiel-zeitung/`).

## Neuer Stil seit 31.12.2026 (Wort-Untertitel, Fortschrittsbalken, Stempel)
Am besten `beispiel-uhr/` oder `beispiel-haus/` als Vorlage nehmen, plus `engine.js`, `chars.js`, `sh.py` von hier:
- `story.json`: Zeilen mit `*Schluesselwort*` (leuchtet im Untertitel), Sprecherdatei, Pause, Tempo, Tonhoehe.
- Stimmen in Bloecken je Sprecher erzeugen, als `raw/<name>.wav` ablegen; Wortzeiten mit Speko `audio_transcribe` (`word_timestamps`) als `raw/<name>.json`. `python3 prep.py story.json` schneidet und baut `tl.json`.
- `kit_a.js`, `kit_b.js`: Stadt, Untertitel, Balken, `stamp`, `emo`, `big`. `shots.js`: nur die Story, `w(zeile,wort)` gibt die Wortzeit.
- `audio.py` laedt `audio_a.py` und `audio_z.py`. `bash render.sh` rendert beide Haelften.

Gelernt aus den Zahlen bis 01.01.2027: Der groesste Teil springt in Sekunde 2 bis 5 ab (von 100 % auf rund 20 %), oft genau beim ersten Schnitt auf die Stadt-Totale. Deshalb die ersten 6 Sekunden bei Storybot und der Gefahr bleiben, keine Totale, Regel am eigenen Leib zeigen. Wer nach 10 Sekunden noch da ist, bleibt meist lange.

## Plan
`plan-storybot.json`: pro Video ein Eintrag mit `termin` ("JJJJ-MM-TT 09:00" oder "18:00", Berliner Zeit), `titel`, `status` ("bereit"), `video_url` (raw-Adresse mit Commit-Hash) und `caption`. Pro Termin hoechstens ein Eintrag.
