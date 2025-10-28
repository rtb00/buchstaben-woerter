import re
import requests
from pathlib import Path

def load_local_wordlist(filepath):
    """
    Lädt eine lokale Wortliste (eine Zeile pro Wort).
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f if line.strip()]
        print(f"✓ {len(words)} Wörter aus lokaler Datei geladen")
        return words
    except FileNotFoundError:
        print(f"Datei {filepath} nicht gefunden")
        return []


def filter_words_with_regex(words, pattern):
    """
    Filtert Wörter mit dem angegebenen Regex-Pattern.
    """
    regex = re.compile(pattern, re.IGNORECASE)
    # each row splitted with ;
    splitted_words = [word for word in words for word in word.split(';')]
    filtered = []
    for word in splitted_words:
        original = word.strip()
        # Option: entferne alle Klammer-Gruppen überall (z.B. "auf (die) Jahre gerechnet" -> "auf Jahre gerechnet")
        cleaned = re.sub(r"\s*\([^)]*\)", "", original)
        cleaned = cleaned.strip()
        # Entferne abschließende Satzzeichen/Kommas, die beim Matching stören könnten
        cleaned = re.sub(r"[,:;]+$", "", cleaned)
        # Prüfe das regex nur auf dem bereinigten Text (ohne Klammern)
        if regex.match(cleaned):
            filtered.append(original)
    return filtered


def main():
    # Nur diese Buchstaben erlaubt:
    pattern = r'(?=.*[f])[maoelusif]+$'
    # pattern = r'.*'
    
    print("=" * 60)
    print("Deutsche Wörter mit Regex-Filter")
    print("=" * 60)
    print(f"Pattern: {pattern}")
    
    # Wähle Datenquelle
    print("Wähle Datenquelle:")
    print("1 - Online-Download (OpenThesaurus)")
    print("2 - Lokale Datei")
    
    
    words = load_local_wordlist('/Users/robinbauer/development/find_matching_word/openthesaurus.txt')

    
    if not words:
        print("Keine Wörter geladen. Abbruch.")
        return
    
    # Filtere mit Regex
    print("\nFiltere Wörter...")
    filtered_words = filter_words_with_regex(words, pattern)
    
    # Sortiere alphabetisch
    filtered_words.sort()
    
    # Ergebnisse
    print("\n" + "=" * 60)
    print(f"ERGEBNIS: {len(filtered_words)} passende Wörter gefunden")
    print("=" * 60)
    
    # Zeige erste 50 Ergebnisse
    print("\nErste 50 Ergebnisse:")
    for i, word in enumerate(filtered_words, 1):
        print(f"{i:3d}. {word}")



main()