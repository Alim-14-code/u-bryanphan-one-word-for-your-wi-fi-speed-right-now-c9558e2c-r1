#!/usr/bin/env python3
"""Write the competition entry to entry.txt in the output directory."""

import os
import sys

# The chosen entry (improved: Pigeonlag is punchier; "face freezes" is more visual than "freeze-frame arrives")
ENTRY = "Pigeonlag: your Zoom face freezes three meetings late"

def main():
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    
    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Verify entry constraints
    assert 1 <= len(ENTRY) <= 180, f"Entry length {len(ENTRY)} not in 1-180"
    assert '\n' not in ENTRY, "Entry contains newline"
    assert not ENTRY.isspace(), "Entry is only whitespace"
    
    # Verify coined word + note structure
    parts = ENTRY.split(' ', 1)
    assert len(parts) == 2, "Entry must have coined word and note"
    coined_word, note = parts
    assert ' ' not in coined_word, "Coined word must be one word"
    note_words = note.split()
    assert len(note_words) <= 8, f"Note has {len(note_words)} words (>8)"
    assert len(note) <= 100, f"Note has {len(note)} chars (>100)"
    
    # Write entry with trailing newline
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    
    print(f"Written to {output_path}")
    print(f"Entry: {ENTRY}")
    print(f"Total chars: {len(ENTRY)}")
    print(f"Coined word: {coined_word}")
    print(f"Note words: {len(note_words)}")
    print(f"Note chars: {len(note)}")

if __name__ == "__main__":
    main()