<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/flaxg73/dlna-MusikAuswahl/main/custom_components/dlna_musikauswahl/brand/dark_logo@2x.png">
    <img src="https://raw.githubusercontent.com/flaxg73/dlna-MusikAuswahl/main/custom_components/dlna_musikauswahl/brand/logo@2x.png" alt="Linn" width="300">
  </picture>
</p>

# DLNA Musikauswahl für Home Assistant (Linn-Playlist)

Eine Custom Integration für Home Assistant. Du durchsuchst damit einen oder mehrere
**DLNA/UPnP-Musikserver** (z. B. *MinimServer*, *Asset UPnP*, *Linn/Kazoo Server*,
Twonky, Synology …) direkt im Medienbrowser von Home Assistant. Ausgewählte Titel,
Alben, Ordner oder Playlists landen in der **internen Playlist deines Linn Selekt DSM**
(oder jedes anderen Linn DS/DSM bzw. OpenHome-Players) und werden dort abgespielt.

Die Musik streamt dabei direkt vom Server zum Linn. Home Assistant füllt nur die
Playlist, so wie Linn Kazoo oder BubbleUPnP es auch tun. Die Playlist bleibt deshalb
auf dem Linn erhalten und lässt sich ebenso mit Kazoo, der Linn App oder dem Gerät
selbst steuern.

## Funktionen

- **Medienbrowser**: Du navigierst durch die Ordnerstruktur aller eingerichteten Server
  mit Albumcovern. Bei mehreren Servern erscheint zuerst eine Serverliste. Große Ordner
  werden in Seiten zu 250 Einträgen aufgeteilt („Weitere …“).
- **Laden in die Linn-Playlist** mit allen Modi des Medienbrowsers:
  - *Abspielen* → Playlist ersetzen und starten
  - *Als Nächstes abspielen* → hinter dem aktuellen Titel einfügen
  - *Zur Warteschlange hinzufügen* → hinten anhängen
  - Ordner und Alben werden rekursiv geladen (Coverbilder und andere Nicht-Audio-Dateien
    werden übersprungen).
- Die **vollständigen DIDL-Metadaten** des Servers gehen an den Linn: Titel, Interpret,
  Album, Cover, Dauer, Samplerate und Bittiefe erscheinen auf Display und in der App.
- **Suche** über die Suchfunktion des Medienbrowsers (UPnP-Search, z. B. bei MinimServer
  und Asset).
- **Vollwertiger Media Player**: Play/Pause/Stop, Vor/Zurück, Spulen, Zufall/Wiederholen,
  Lautstärke/Stumm (falls der Linn die Lautstärke regelt), Quellenwahl, Standby ein/aus,
  Anzeige des aktuellen Titels mit Cover.
- Der Linn wird beim Laden automatisch aus dem Standby geweckt und auf die Quelle
  *Playlist* umgeschaltet.
- **Playlist-Karte fürs Dashboard** (`custom:linn-playlist-card`): Sie zeigt die Linn-Playlist
  mit Cover, Interpret, Album und Dauer, der laufende Titel ist markiert. Per Klick spielst du
  einen Titel ab, „Als Nächstes“ schiebt ihn hinter den aktuellen. Im Bearbeiten-Modus
  verschiebst du Titel (ziehen oder ▲/▼), entfernst einzelne oder mehrere und leerst die
  Playlist.
- **Bibliothek-Karte fürs Dashboard** (`custom:linn-library-card`): Musikauswahl im gleichen
  Stil. Du blätterst durch die Server mit Zurück-Pfad, Alben erscheinen als Cover-Raster, Titel
  als Liste. Die Albumansicht hat einen Kopf mit „Abspielen / Als Nächstes / Hinzufügen“.
  Dazu kommen Suche und ein Menü pro Eintrag. Die Karte zeigt, wie viele Titel geladen wurden,
  und merkt sich, wo du zuletzt warst.
- **Ordner „Aktuelle Linn-Playlist“** im Medienbrowser.
- **Dienste** `load_media`, `play_track`, `move_track`, `remove_tracks` für Automationen
  und Skripte.
- **Automatische Erkennung** per SSDP. Ändert sich die IP-Adresse eines Geräts, wird es
  über seine UDN wiedergefunden.

## Installation

### HACS (empfohlen)
1. HACS → Integrationen → ⋮ → *Benutzerdefinierte Repositories*.
2. Repository `https://github.com/flaxg73/dlna-MusikAuswahl`, Kategorie *Integration*.
3. „DLNA Musikauswahl“ installieren und Home Assistant neu starten.

### Manuell
Kopiere den Ordner `custom_components/dlna_musikauswahl` nach
`<config>/custom_components/` und starte Home Assistant neu.

## Einrichtung

1. *Einstellungen → Geräte & Dienste → Integration hinzufügen → „DLNA Musikauswahl“*.
   Erkennt Home Assistant den Linn bereits, erscheint er auch direkt als „Entdeckt“.
2. **Player wählen**: Den Linn aus der Liste wählen oder die URL seiner
   Gerätebeschreibung angeben (z. B. `http://192.168.1.50:55178/Ds/device.xml`. Die
   genaue Adresse liefert z. B. ein UPnP-Tool wie „UPnP Inspector“).
3. **Musikserver wählen**: Alle im Netz gefundenen DLNA-Server werden angeboten. Nicht
   gefundene Server kannst du über die URL ihrer Gerätebeschreibung ergänzen (mehrere
   durch Komma getrennt).

Später lassen sich unter *Konfigurieren* die Server ändern und die maximale Zahl an
Titeln pro Ladevorgang festlegen (Standard 500; der Linn fasst 1000 Titel).

Pro Linn-Player legst du einen Eintrag an. Hast du mehrere Linn-Geräte, richtest du die
Integration einfach mehrfach ein.

## Benutzung

### Player-Karte (alles in einer Karte)

```yaml
type: custom:linn-player-card
entity: media_player.wohnzimmer
radio_count: 8            # Anzahl Senderkacheln (0 = ausblenden)
radio_source: auto        # auto (Meine Sender, sonst TuneIn) | mine | tunein
show_library_button: true # Button zur Vollbild-Musikauswahl
show_playlist: true
playlist_height: 360px
sources: [server, qobuz, radio]   # optional, für die Musikauswahl
```

Von oben nach unten:
- **Player:** Cover und aktueller Titel, Ein/Aus, Quellenwahl, Zurück / Play-Pause / Vor,
  Lautstärke-Regler mit −/+ und Stumm.
- **Radio-Favoriten:** die ersten TuneIn-Favoriten als kleine Sender-Kacheln. Ein Tipp spielt
  den Sender auf der Radio-Quelle des Linn, der laufende Sender ist markiert. Dafür muss in den
  Optionen der TuneIn-Benutzername eingetragen sein.
- **„Musik auswählen“:** öffnet die Musikauswahl im Vollbild (Musik-Server, Qobuz, Radio).
  Zurück geht es mit ✕.
- **Playlist** des Linn mit dem laufenden Titel, inklusive Speichern und Laden (siehe unten).

**Vollbild „Läuft gerade“:** Ein Tipp auf Cover oder Titel oben in der Karte öffnet eine
bildschirmfüllende Ansicht. Sie zeigt das große Cover vor unscharfem Cover-Hintergrund, Titel,
Interpret und Album, die **Stream-Qualität** (z. B. „FLAC · 24 Bit / 96 kHz · 4.608 kbit/s ·
verlustfrei“), einen Fortschrittsbalken (antippen springt an die Stelle), Zurück / Play-Pause /
Vor, die Lautstärke und den **vorherigen und nächsten Titel** der Playlist. Ein Tipp darauf
spielt den Titel. Hochkant ist alles untereinander angeordnet, quer steht das Cover links.
Schließen mit ✕.

Die Stream-Qualität fragt die Integration beim Linn ab (OpenHome `Info.Details`). Sie steht
auch als Attribute `media_codec`, `media_bit_rate` (kbit/s), `media_sample_rate` (Hz),
`media_bit_depth` und `media_lossless` an der Entität. Liefert der Player keine Details, werden
die Angaben des Musikservers verwendet.

Die Karte passt sich ihrer Breite an:
- **schmal** (Handy): alles untereinander, die Senderkacheln lassen sich seitlich wischen
- **mittel** (Tablet hochkant): Wiedergabe-Knöpfe und Lautstärke nebeneinander, Sender in Reihen
- **breit** (Tablet quer, PC): zwei Spalten. Links Player, Sender und Musikauswahl, rechts die
  Playlist in gleicher Höhe.

In einer Ansicht vom Typ „Abschnitte“ nimmt die Karte standardmäßig die volle Breite ein. Du
kannst sie dort auch schmaler ziehen, die Anordnung folgt automatisch.

### Playlists speichern und laden

Der Linn hält nur eine Playlist. Mit 💾 in der Playlist-Anzeige (Player- und Playlist-Karte)
speicherst du die aktuelle Playlist unter einem Namen. Mit ★ öffnest du die gespeicherten
Playlists: ▶ lädt eine Playlist (ersetzt die aktuelle und startet sie), + hängt sie hinten an,
🗑 löscht sie.

Die Playlists liegen in Home Assistant (`.storage/dlna_musikauswahl.playlists.*`) und sind
damit auch im Backup enthalten. Für Automationen gibt es die Dienste:

```yaml
action: dlna_musikauswahl.load_playlist
target: { entity_id: media_player.wohnzimmer }
data: { name: Sonntagmorgen, mode: replace }   # außerdem: save_playlist, delete_playlist
```

Tipp: Liegen die Titel auf deinem Musikserver, bleiben gespeicherte Playlists gültig, solange
sich die Adressen der Dateien nicht ändern. Qobuz-Titel laufen über den Brückenserver und
brauchen ihn beim Abspielen.

### Playlist-Karte

Die Karte wird automatisch mitgeladen, du musst keine Ressource von Hand eintragen. Im
Dashboard: *Bearbeiten → Karte hinzufügen → „Linn Playlist“* (unter „Benutzerdefiniert“),
oder in YAML:

```yaml
type: custom:linn-playlist-card
entity: media_player.wohnzimmer
title: Playlist          # optional
show_header: true        # optional: aktueller Titel mit Play/Pause/Vor/Zurück
max_height: 480px        # optional: Höhe der Liste
```

- Klick auf einen Titel: abspielen. Das Symbol ⤒ (beim Überfahren) reiht den Titel als
  nächsten ein.
- ✎ öffnet den Bearbeiten-Modus. Dort Titel antippen oder ankreuzen, um sie auszuwählen
  und gemeinsam zu entfernen. Verschieben geht mit ▲/▼ oder über den Griff ≡ am rechten
  Rand. Mit ⌫ leerst du die ganze Playlist.
- Hinweis: OpenHome kennt kein „Verschieben“. Der Titel wird entfernt und neu eingefügt.
  Verschiebst du den laufenden Titel, beginnt er von vorn.

Falls die Karte nach einem Update nicht erscheint, lade die Seite einmal neu
(Browser-Cache).

### Bibliothek-Karte

Oben in der Karte wählst du mit drei Buttons die Quelle:

- **Musik-Server**: deine DLNA-Server (MinimServer, Asset, Linn/Kazoo Server …).
- **Qobuz**: Qobuz über einen DLNA-Brückenserver, z. B. **upmpdcli** mit Qobuz-Plugin oder
  **BubbleUPnP Server** (beide z. B. als Docker-Container). Den Server fügst du in der
  Integration wie jeden anderen Musikserver hinzu. Die Karte erkennt ihn automatisch (Name
  enthält „Qobuz“, „UpMpd“ oder „BubbleUPnP“), oder du wählst ihn unter *Konfigurieren →
  Qobuz-Server*. Bietet die Brücke mehrere Dienste an, öffnet die Karte direkt deren
  Qobuz-Ordner. Titel und Alben lädst du wie gewohnt in die Linn-Playlist.
- **Radio**: Das TuneIn-Verzeichnis (lokale Sender, Musik, Nachrichten, Sprachen …) mit
  Suche und, mit TuneIn-Benutzernamen, deinen TuneIn-Favoriten. Ein Sender wird auf der
  **Radio-Quelle** des Linn gespielt, deine Playlist bleibt dabei unverändert.

**TuneIn-Favoriten:** Trag unter *Konfigurieren → TuneIn-Benutzername* deinen
TuneIn-Benutzernamen ein. Ein Passwort ist nicht nötig. Im Radio-Bereich erscheint dann ganz oben
„Meine TuneIn-Favoriten“. Den Benutzernamen findest du auf tunein.com unter *Profil /
Einstellungen*. Hast du dich bei TuneIn nur über Google oder Apple angemeldet, lege dort zuerst
einen Benutzernamen fest.

**Meine Sender:** Ganz oben im Radio-Bereich steht deine eigene Senderliste. Sie liegt in Home
Assistant (also auch im Backup) und funktioniert ohne TuneIn:
- **Aus TuneIn importieren** übernimmt deine TuneIn-Favoriten mit Name, Logo und der aufgelösten
  Stream-Adresse. Schon vorhandene Sender werden übersprungen.
- **Sender hinzufügen:** Name, Stream-Adresse (`http…`) und optional ein Logo eintragen, z. B.
  den FLAC- oder 320-kbit-Stream direkt vom Sender.
- **☆** an jedem TuneIn-Sender übernimmt ihn in deine Liste.
- ✎ öffnet den Bearbeiten-Modus: ändern, sortieren (▲▼) und löschen. Mit ⇪ exportierst du die
  Liste als M3U-Datei.
- Manche TuneIn-Adressen sind kurzlebig (Sitzungs-Kennungen, markiert mit „↻ TuneIn“). Für diese
  holt die Integration beim Abspielen über TuneIn eine frische Adresse und nimmt die gespeicherte,
  falls TuneIn nicht antwortet.
- Die Player-Karte zeigt als Senderkacheln „Meine Sender“, sobald die Liste nicht leer ist, sonst
  die TuneIn-Favoriten. Umstellbar mit `radio_source: auto | mine | tunein`.

Die Stream-Adressen sind für deinen privaten Gebrauch gedacht. Bitte gib exportierte Listen nicht
öffentlich weiter.

Mit `sources: [server, radio]` blendest du einzelne Buttons aus.

```yaml
type: custom:linn-library-card
entity: media_player.wohnzimmer
title: Musik             # optional
track_action: play       # Klick auf einen Titel: play | next | add | replace
view: auto               # auto | grid | list
sources: [server, qobuz, radio]  # optional: angezeigte Quellen
max_height: 520px        # optional
```

**Als Button mit Vollbild-Auswahl:** Mit `display: button` zeigt die Karte im Dashboard nur eine
kompakte Kachel „Musik auswählen“ mit dem aktuellen Titel. Ein Tipp darauf öffnet die
Musikauswahl über den ganzen Bildschirm. Zurück zum Dashboard geht es nur mit ✕ oben links.
Auf breiten Bildschirmen (ab 1000 px) steht rechts daneben die Linn-Playlist; das lässt sich
mit `playlist_panel: false` abschalten.

```yaml
type: custom:linn-library-card
entity: media_player.wohnzimmer
display: button
button_name: Musik auswählen        # optional
button_icon: mdi:music-box-multiple # optional
playlist_panel: true                # optional
```

- Ein Klick auf Ordner, Interpret oder Album öffnet es. ← geht zurück, ⌂ springt zum Anfang.
  Bei nur einem Server startet die Karte direkt in dessen Hauptordner.
- Albumansicht: **Abspielen** ersetzt die Playlist. ⤒ reiht das Album als nächstes ein,
  + hängt es hinten an.
- Ein Klick auf einen Titel führt `track_action` aus. Standard ist *Jetzt abspielen*: Der
  Titel wird hinter dem laufenden eingefügt und gespielt, die Playlist bleibt erhalten.
- ⋮ (oder Rechtsklick) öffnet das Menü: Jetzt abspielen, Als Nächstes, Hinzufügen,
  Playlist ersetzen.
- 🔍 sucht im aktuellen Server bzw. Ordner nach Titel, Album oder Interpret.
- Große Ordner laden beim Scrollen automatisch nach.

Tipp: Lege Bibliothek- und Playlist-Karte nebeneinander (z. B. in einer Ansicht vom Typ
„Abschnitte“ oder in einem `horizontal-stack`).

### Zufalls-Playlist 🎲

In der Bibliothek-Karte (Musik-Server und Qobuz) erstellt der Würfel 🎲 oben in der Kopfzeile
eine Zufalls-Playlist **aus dem gerade geöffneten Ordner**. Du wählst die Anzahl (25 / 50 / 100 /
200, Standard 100) und ob die Playlist ersetzt und gestartet oder hinten angehängt wird.

- Auf der Startseite eines Servers kommen die Titel aus der **ganzen Sammlung**.
- Zum **Eingrenzen** öffnest du vorher den passenden Ordner, z. B. *Genre → Jazz* oder einen
  **Interpreten** (MinimServer, Asset und Qobuz bieten solche Ordner an). Alternativ wählst du im
  ⋮-Menü eines Ordners **„Zufalls-Playlist hieraus“**, direkt in der Genre- oder
  Interpretenliste.

Kann der Server suchen (MinimServer, Asset …), holt die Integration gezielt zufällige Titel aus
dem ganzen Ordnerbaum. Sonst (z. B. Qobuz über upmpdcli) durchstreift sie die Unterordner in
zufälliger Reihenfolge, höchstens 150 Ordner bzw. 25 Sekunden lang, und wählt daraus zufällig aus.

Für Automationen:

```yaml
action: dlna_musikauswahl.random_playlist
target: { entity_id: media_player.wohnzimmer }
data:
  count: 100
  media_content_id: "dlnamusik://…"   # optional: Server oder Ordner, leer = ganze Sammlung
  mode: replace
```

### Medienbrowser

**Medienbrowser**: In der Seitenleiste *Medien* öffnen, unten rechts den Linn als Player
wählen, Server → Album/Ordner/Titel auswählen. Mit ▶ wird abgespielt. Das Menü (⋮ bzw.
„+“) bietet *Als Nächstes* und *Zur Warteschlange hinzufügen*.

Auch die Medien-Player-Karte im Dashboard hat einen „Medien durchsuchen“-Knopf.

**Automationen** (die Medien-ID steht im Medienbrowser bzw. in den Entwicklerwerkzeugen):

```yaml
action: dlna_musikauswahl.load_media
target:
  entity_id: media_player.wohnzimmer
data:
  media_content_id: "dlnamusik://uuid%3A1234-abcd/0%24albums%24a123"
  mode: replace     # replace | add | next | play
  play: true        # optional
```

Weitere Dienste zum Bearbeiten der Playlist (die Titel-IDs liefert die Karte bzw. das Attribut
`current_track_id`):

```yaml
action: dlna_musikauswahl.move_track      # Titel an Position 1 verschieben
target: { entity_id: media_player.wohnzimmer }
data: { track_id: 42, position: 1 }
---
action: dlna_musikauswahl.remove_tracks
target: { entity_id: media_player.wohnzimmer }
data: { track_ids: [42, 43] }
---
action: dlna_musikauswahl.play_track
target: { entity_id: media_player.wohnzimmer }
data: { track_id: 42 }
```

Die Entität hat zusätzlich die Attribute `playlist_length`, `playlist_position` und
`current_track_id`.

`media_player.play_media` funktioniert ebenfalls, inklusive `enqueue: add|next|play|replace`.
Neben `dlnamusik://`-IDs nimmt der Dienst auch `media-source://`-IDs (z. B. vom
Home-Assistant-Medienordner oder der Core-Integration *DLNA Digital Media Server*) und
direkte HTTP-URLs an. Diese werden als einzelner Titel eingefügt.

## Hinweise

- Das Linn-Logo dient nur zur Kennzeichnung der unterstützten Geräte. Linn ist eine Marke
  von Linn Products Ltd.; dieses Projekt ist kein offizielles Linn-Produkt und steht in keiner
  Verbindung zu Linn.

- Home Assistant muss Linn und Musikserver per Multicast (SSDP) erreichen, sonst klappt
  die automatische Erkennung nicht. Läuft HA in Docker, ist dafür `network_mode: host`
  nötig. Alternativ trägst du die URLs manuell ein.
- Die Integration verträgt sich mit der Core-Integration *OpenHome*. Du bekommst dann zwei
  Player-Entitäten für denselben Linn.
- Der Status wird alle 5 Sekunden abgefragt.

## Entwicklung / Tests

Die Tests starten einen simulierten Linn-Player (OpenHome Playlist/Product/Volume/Info/Time)
und einen simulierten DLNA-Server und prüfen die Integration in einer echten
Home-Assistant-Testinstanz:

```bash
pip install -r requirements_test.txt
pytest
```
