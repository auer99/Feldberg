# FELDBERG – Die Erlebniswelt
Version 2.1 · Flache Dateistruktur · 01.01.2027

## Start vom USB-Stick
1. ZIP vollständig in einen einzigen Ordner entpacken (nicht aus dem Archiv starten). Keine Unterordner erforderlich.
2. Alle Dateien gemeinsam in dasselbe Verzeichnis auf dem USB-Stick kopieren. **index.html** im Browser öffnen.
3. Für verlässlichen dauerhaften Medienspeicher und Installierbarkeit auf einem PC: Python 3 vorausgesetzt, Start-Windows.bat oder Start-Mac-Linux.sh starten. Alternativ im Ordner `python3 start.py` ausführen. Die App läuft dann ausschließlich auf http://127.0.0.1:8765/ (nur auf diesem Gerät).
4. Für Smartphone/Tablet: GitHub Pages über HTTPS nutzen und die Seite einmal vollständig öffnen. Android: im Browsermenü „App installieren“ wählen. iPhone/iPad: in Safari „Teilen“ → „Zum Home-Bildschirm“. In der App gibt es eine Installationshilfe über die Schaltfläche oben rechts oder unter Offline. Der Offlinecache umfasst die App, alle Cover, zehn Soundtracks und drei EPUBs. Keine Datenbank, keine Anmeldung in der App.

Wichtig: Datei-URLs (file://) erlauben nicht in jedem Browser dauerhaften IndexedDB-Speicher oder Service Worker. Die mitgelieferten Inhalte bleiben ohne Internet nutzbar. Nutze hierfür lokal den Starter oder HTTPS. Der lokale Speicher gehört zum jeweiligen Browser und Ursprung. Ein Browserwechsel oder USB-Pfadwechsel kann einen neuen Speicher bedeuten. Unter Offline kann der Lese- und Hörfortschritt als JSON gesichert und auf einem anderen Gerät importiert werden.

## GitHub Pages
Die GitHub-Actions-Workflowdatei `.github/workflows/static.yml` stellt die App aus dem aktuellen Paket unter `.github/` zusammen und veröffentlicht sie auf GitHub Pages. Verwende diesen Workflow als Deployment-Quelle; der separate Jekyll-Workflow ist nicht erforderlich. Prüfe vor öffentlicher Freigabe, ob Texte, Musik und Medien für das Zielpublikum freigegeben werden sollen. Die privaten Drive-Berechtigungen wurden nicht geändert. GitHub Pages allein gewährt keinen Zugriff auf Drive-Dateien. Der Spoilerschutz ist eine Anzeigefunktion, keine Verschlüsselung oder Zugangskontrolle.

## Medien offline
1. Bei den verfügbaren Hörbüchern auf der Buchseite oder unter Medien „Streamen“ wählen. Die Google-Drive-Vorschau spielt die Datei im Browser, ohne sie in der App zu speichern. Zum Offlinehören die Drive-Datei herunterladen; Google kann bei großen Dateien eine Download-Bestätigung anzeigen.
2. Zur App zurückkehren und „Datei lokal importieren“ wählen. Datei auswählen. Die App kopiert sie in IndexedDB (Browser-Speicher) und bietet einen Audio-Player.
3. Unter Offline oder direkt in der Medienkarte „Lokale Kopie löschen“ wählen. Nur die importierte App-Kopie wird entfernt, nicht Drive, der separate Download-Ordner oder unveränderliche Dateien im USB-Paket.
4. Bei Speicherplatzmangel in einzelne kleinere Hörbuchdateien aufteilen und später ins Medienregister aufnehmen. Die aktuellen drei Hörbücher sind Gesamtaufnahmen, noch nicht nach Kapiteln geteilt.
5. EPUB/PDF werden an die Lese-App bzw. an den Browser übergeben; es gibt keinen integrierten EPUB-Reader. Der Lesestand wird über die globale Neun-Punkte-Leiste gesetzt. Audio-Wiedergabepositionen werden lokal gespeichert.
6. Zwei Podcast-Webfassungen liegen als podcast-01.mp3 und podcast-02.mp3 direkt neben index.html. Sie sind nicht Teil des PWA-Offlinecaches; über „Offline speichern“ im HTTP-/HTTPS-Modus oder lokales Importieren im USB-Dateimodus werden sie verfügbar.

## Datenpflege
Dateinamen: band-01-cover.webp bis band-09-cover.webp, band-01-soundtrack.mp3 bis band-09-soundtrack.mp3, band-XX-ebook.epub, feldberg-main.mp3 sowie podcast-XX.mp3. Alle lokalen Pfade sind einfache Dateinamen ohne Unterordner. Neue Medien im selben Verzeichnis ablegen und ihren Dateinamen in data.js ergänzen.
data.js enthält die öffentliche redaktionelle Buch-/Medienübersicht. Medien besitzen eindeutige ID, globale Bandnummer(n), optionalen Drive-Link, lokalen Pfad, Spoiler-Freischaltgrenze und Versionshinweis. Bei einem neuen Medium Datei im vorgesehenen Google-Drive-Ordner bereitstellen und den verifizierten Link in data.js ergänzen. Keine automatische Drive-Synchronisation. Vervollständigte Buchinfos ergänzen und bei sensiblen Details unlock passend setzen. Der in Vorbereitung befindliche Inhalt der späteren Bände ist als Vorschau gekennzeichnet. Bei Änderung der App die CACHE-Version und ggf. CORE-Liste in sw.js aktualisieren, damit bereits installierte Apps die neue Version übernehmen.

## Lieferumfang
Neun Cover, zehn instrumentale Original-Soundtracks in Webqualität, drei EPUBs (Band 1 ältere Testausgabe v0.2; Band 2 v2.18; Band 4 v1.6), zwei vollständige komprimierte Podcast-Webfassungen, verifizierte Drive-Verweise auf die übrigen Medien. PDF zu Band 3 v2.7 ist im Drive verfügbar. Drei lange Hörbücher und zwei weitere Podcasts werden nicht in dieses ZIP eingebettet, sondern über Drive bezogen und lokal importiert. Die beiden Gesangssong-Versionen wurden im Medienordner noch nicht gefunden: Coming soon. Fehlende Medien werden nicht erfunden.

Alle Inhalte des Pakets laufen lokal; externe Links erfordern Internet und gegebenenfalls Zugriff auf Drive. Die Website greift nicht direkt auf dein Google-Konto zu.

## Prüfergebnis dieser Version
Automatisch geprüft: JavaScript-Syntax, alle neun Buchseiten, sechs Universumsbereiche, Medienregister und lokale Dateipfade, Lesestand-Logik, Coming-soon-Anzeige, Import-/Löschlogik im Sitzungsspeicher, vollständige Offlinecache-Dateiliste und Integrität der drei EPUB-Archive. Ein echter Chromium-End-to-End-Test war in der Erstellungsumgebung nicht möglich (Browserprogramm fehlt); insbesondere dauerhafter IndexedDB-Speicher, Service Worker und Smartphone-Installation müssen noch auf Zielgeräten praktisch geprüft werden.
