# 🚀 Wort-Filter auf GitHub Pages deployen

Diese Anleitung zeigt dir, wie du die Wort-Filter-App auf GitHub Pages veröffentlichst, damit andere sie im Browser nutzen können.

## 📋 Was du brauchst

- Einen GitHub-Account
- Git installiert auf deinem Computer
- Die Dateien in diesem Repository

## 🎯 Schritt-für-Schritt Anleitung

### 1️⃣ Repository auf GitHub erstellen

1. Gehe zu [GitHub](https://github.com) und melde dich an
2. Klicke auf das **+** oben rechts → **New repository**
3. Wähle einen Namen, z.B. `word-filter` oder `wort-regex-filter`
4. Setze das Repository auf **Public** (wichtig für GitHub Pages!)
5. Klicke **Create repository**

### 2️⃣ Code hochladen

Öffne ein Terminal in diesem Ordner und führe folgende Befehle aus:

```bash
# Git initialisieren (falls noch nicht geschehen)
git init

# Alle Dateien hinzufügen
git add index.html app.py pyscript.json openthesaurus.txt README_DEPLOY.md

# Commit erstellen
git commit -m "Initial commit: Wort-Filter Web App"

# GitHub Repository als Remote hinzufügen
# ERSETZE <dein-username> und <repo-name> mit deinen Werten!
git remote add origin https://github.com/<dein-username>/<repo-name>.git

# Hauptbranch umbenennen (optional, aber empfohlen)
git branch -M main

# Code hochladen
git push -u origin main
```

**Beispiel:**
```bash
git remote add origin https://github.com/maxmustermann/word-filter.git
```

### 3️⃣ GitHub Pages aktivieren

1. Gehe zu deinem Repository auf GitHub
2. Klicke auf **Settings** (oben rechts)
3. Scrolle im linken Menü zu **Pages**
4. Bei **Source** wähle: **Deploy from a branch**
5. Bei **Branch** wähle: **main** und **/ (root)**
6. Klicke **Save**

### 4️⃣ Fertig! 🎉

Nach 1-2 Minuten ist deine App live unter:

```
https://<dein-username>.github.io/<repo-name>/
```

**Beispiel:**
```
https://maxmustermann.github.io/word-filter/
```

## 📁 Benötigte Dateien

Stelle sicher, dass diese Dateien im Repository sind:

- ✅ `index.html` - Die Haupt-HTML-Seite
- ✅ `app.py` - Python-Logik (läuft im Browser via PyScript)
- ✅ `pyscript.json` - PyScript-Konfiguration
- ✅ `openthesaurus.txt` - (Optional) Vorinstallierte Wortliste
- ✅ `README_DEPLOY.md` - Diese Anleitung

## 🔧 App lokal testen

Du kannst die App auch lokal testen, bevor du sie hochlädst:

```bash
# Einfacher HTTP-Server (Python 3)
python3 -m http.server 8000

# Dann öffne im Browser:
# http://localhost:8000
```

**Wichtig:** PyScript braucht einen HTTP-Server. Du kannst die `index.html` nicht direkt mit `file://` öffnen!

## 📝 Wie die App funktioniert

1. **PyScript** lädt Python im Browser (via WebAssembly)
2. Benutzer kann eine Wortliste hochladen oder direkt einfügen
3. Python-Code filtert Wörter basierend auf Regex
4. Ergebnisse werden live im Browser angezeigt
5. **Kein Server nötig** - alles läuft clientseitig!

## 🎨 Anpassungen

### Design ändern

Bearbeite die `<style>` Section in `index.html` (Zeilen 7-170).

### Regex-Beispiele hinzufügen

Bearbeite die `.example` Section in `index.html` (Zeilen 55-60).

### Python-Logik anpassen

Bearbeite `app.py`, besonders die `filter_words_with_regex()` Funktion.

## 🐛 Troubleshooting

### "Page not found" Fehler

- Warte 2-3 Minuten nach dem Aktivieren von GitHub Pages
- Prüfe, ob `index.html` im Root-Ordner liegt
- Prüfe GitHub Actions (Tab "Actions" in deinem Repo)

### App lädt nicht richtig

- Öffne Browser DevTools (F12)
- Schaue in die Console nach Fehlern
- PyScript braucht beim ersten Laden ~10-20 Sekunden

### Wortliste zu groß

- GitHub Pages hat ein 100 MB Limit pro Repository
- Bei sehr großen Dateien (>10 MB) können Ladezeiten lang sein
- Alternative: Wortliste extern hosten (z.B. GitHub Raw URL)

## 🔗 Nützliche Links

- [PyScript Dokumentation](https://docs.pyscript.net/)
- [GitHub Pages Dokumentation](https://docs.github.com/en/pages)
- [Regex Tutorial (Deutsch)](https://regex101.com/)

## 📧 Updates veröffentlichen

Nach Änderungen am Code:

```bash
git add .
git commit -m "Beschreibung der Änderungen"
git push
```

GitHub Pages aktualisiert die Live-Site automatisch nach jedem Push!

## 🎓 Nächste Schritte (Optional)

- [ ] Custom Domain hinzufügen (Settings → Pages → Custom domain)
- [ ] `README.md` für Benutzer schreiben
- [ ] Google Analytics einbinden
- [ ] PWA (Progressive Web App) Features hinzufügen
- [ ] Weitere Regex-Beispiele und Tutorials integrieren

---

**Viel Erfolg! 🚀**

Bei Fragen oder Problemen erstelle ein Issue im Repository.
