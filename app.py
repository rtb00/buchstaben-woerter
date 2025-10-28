import re
from pyscript import document, display, when
from js import console, fetch
import asyncio

# Global variable to store filtered results
filtered_results = []
openthesaurus_data = None


async def load_openthesaurus():
    """
    Lädt die Wortliste.
    """
    global openthesaurus_data
    
    console.log("📥 Lade Wortliste...")
    
    try:
        # Lade lokale Datei
        url = "./openthesaurus.txt"
        
        response = await fetch(url)
        if response.ok:
            text = await response.text()
            # Parse lines
            lines = [line.strip() for line in text.split('\n') if line.strip() and not line.startswith('#')]
            openthesaurus_data = lines
            console.log(f"✅ {len(lines)} Wörter geladen")
            
            # Update UI
            show_loading_status(f"✅ {len(lines)} Wörter geladen – jetzt kannst du suchen!")
        else:
            console.error(f"Fehler beim Laden: {response.status}")
            show_loading_status("❌ Fehler beim Laden der Wortliste. Bitte Seite neu laden.")
            openthesaurus_data = []
    except Exception as e:
        console.error(f"Fehler: {e}")
        show_loading_status(f"❌ Fehler beim Laden. Bitte Seite neu laden.")
        openthesaurus_data = []


def show_loading_status(message):
    """
    Zeigt Ladestatus in der UI.
    """
    output_div = document.getElementById("output")
    result_header = document.getElementById("resultHeader")
    result_list = document.getElementById("resultList")
    
    result_header.innerHTML = message
    result_list.innerHTML = ""
    output_div.classList.add("visible")


def build_regex_pattern(required_letters, allowed_letters):
    """
    Baut ein Regex-Pattern aus den Eingaben.
    
    Args:
        required_letters: Buchstaben, die vorkommen müssen (z.B. "f" oder "fm")
        allowed_letters: Buchstaben, die vorkommen dürfen (z.B. "maoelusif")
    
    Returns:
        Regex-Pattern-String
    """
    # Escape special regex characters
    import re as regex_module
    
    required = required_letters.lower().strip()
    allowed = allowed_letters.lower().strip()
    
    if not required or not allowed:
        return None
    
    # Build positive lookaheads for each required letter
    lookaheads = ''.join([f'(?=.*[{regex_module.escape(char)}])' for char in required])
    
    # Build character class for allowed letters
    allowed_class = regex_module.escape(allowed)
    
    # Final pattern: lookaheads + only allowed letters + end of string
    pattern = f'^{lookaheads}[{allowed_class}]+$'
    
    return pattern

def filter_words_with_regex(words, pattern):
    """
    Filtert Wörter mit dem angegebenen Regex-Pattern.
    Entfernt Klammer-Annotationen vor dem Matching.
    """
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error as e:
        return None, f"Regex-Fehler: {e}"
    
    # Split by semicolons
    splitted_words = []
    for word in words:
        for part in word.split(';'):
            if part.strip():
                splitted_words.append(part.strip())
    
    filtered = []
    for word in splitted_words:
        original = word.strip()
        # Entferne alle Klammer-Gruppen
        cleaned = re.sub(r"\s*\([^)]*\)", "", original)
        cleaned = cleaned.strip()
        # Entferne abschließende Satzzeichen
        cleaned = re.sub(r"[,:;]+$", "", cleaned)
        
        # Prüfe das regex nur auf dem bereinigten Text
        if regex.match(cleaned):
            filtered.append(original)
    
    return filtered, None


def run_filter(event):
    """
    Hauptfunktion: Liest Input, baut Regex, filtert Wörter und zeigt Ergebnisse an.
    """
    global filtered_results, openthesaurus_data
    
    # Check if data is loaded
    if openthesaurus_data is None:
        show_output("⏳ Einen Moment noch...", ["Die Wortliste wird noch geladen. Bitte warte einen Moment und versuche es nochmal."])
        return
    
    if not openthesaurus_data:
        show_output("Fehler", ["Wortliste konnte nicht geladen werden. Bitte lade die Seite neu."])
        return
    
    # Get inputs
    required_letters = document.getElementById("requiredLetters").value.strip()
    allowed_letters = document.getElementById("allowedLetters").value.strip()
    
    # Validate inputs
    if not required_letters:
        show_output("Fehler", ["Bitte gib mindestens einen Pflicht-Buchstaben ein."])
        return
    
    if not allowed_letters:
        show_output("Fehler", ["Bitte gib die erlaubten Buchstaben ein."])
        return
    
    # Build regex pattern
    pattern = build_regex_pattern(required_letters, allowed_letters)
    
    if not pattern:
        show_output("Fehler", ["Konnte kein Regex-Pattern erstellen."])
        return
    
    console.log(f"📝 Generiertes Pattern: {pattern}")
    console.log(f"📝 Pflicht-Buchstaben: {required_letters}")
    console.log(f"📝 Erlaubte Buchstaben: {allowed_letters}")
    
    # Filter words
    filtered, error = filter_words_with_regex(openthesaurus_data, pattern)
    
    if error:
        show_output("Fehler", [error])
        return
    
    # Remove duplicates (case-insensitive comparison, keep first occurrence)
    seen = set()
    unique_filtered = []
    for word in filtered:
        word_lower = word.lower()
        if word_lower not in seen:
            seen.add(word_lower)
            unique_filtered.append(word)
    
    # Sort alphabetically (case-insensitive)
    unique_filtered.sort(key=lambda x: x.lower())
    filtered_results = unique_filtered
    
    # Show results
    result_count = len(filtered_results)
    header = f"🎉 {result_count} Wörter gefunden (mit {required_letters} aus {allowed_letters})"
    
    if result_count == 0:
        show_output(header, ["Keine Wörter gefunden. Versuche andere Buchstaben-Kombinationen!"])
    else:
        show_output(header, filtered_results)
    
    # Show download button if results exist
    download_btn = document.getElementById("downloadBtn")
    if result_count > 0:
        download_btn.style.display = "block"
    else:
        download_btn.style.display = "none"


def show_output(header, items):
    """
    Zeigt Ergebnisse in der UI an.
    """
    output_div = document.getElementById("output")
    result_header = document.getElementById("resultHeader")
    result_list = document.getElementById("resultList")
    
    # Set header
    result_header.innerHTML = header
    
    # Clear previous results
    result_list.innerHTML = ""
    
    # Add items
    for i, item in enumerate(items, 1):
        li = document.createElement("li")
        li.innerHTML = f"<strong>{i}.</strong> {item}"
        result_list.appendChild(li)
    
    # Show output
    output_div.classList.add("visible")


def download_results(event):
    """
    Lädt die gefilterten Ergebnisse als Text-Datei herunter.
    """
    global filtered_results
    
    if not filtered_results:
        return
    
    from js import Blob, URL, document as js_doc
    
    # Create content
    content = '\n'.join(filtered_results)
    
    # Create blob
    blob = Blob.new([content], {"type": "text/plain;charset=utf-8"})
    url = URL.createObjectURL(blob)
    
    # Create download link
    a = js_doc.createElement("a")
    a.href = url
    a.download = "gefilterte_woerter.txt"
    a.click()
    
    # Clean up
    URL.revokeObjectURL(url)


def initialize():
    """
    Initialisiert die App nach dem DOM-Load.
    """
    console.log("🚀 Initialisiere App...")
    
    # Load OpenThesaurus data
    show_loading_status("⏳ Wortliste wird geladen... einen Moment bitte!")
    asyncio.ensure_future(load_openthesaurus())
    console.log("✅ App bereit!")


# Use @when decorator for event binding (PyScript way)
@when("click", "#filterBtn")
def on_filter_click(event):
    """Event handler für Filter-Button"""
    console.log("🔍 Filter-Button geklickt")
    run_filter(event)


@when("click", "#downloadBtn")
def on_download_click(event):
    """Event handler für Download-Button"""
    console.log("💾 Download-Button geklickt")
    download_results(event)


# Start initialization
console.log("📦 Lade PyScript Module...")
initialize()
