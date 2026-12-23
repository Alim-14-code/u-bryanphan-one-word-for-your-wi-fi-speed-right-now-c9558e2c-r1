#!/usr/bin/env python3
"""Draft and verify 5 candidate entries for the competition."""

candidates = [
    # Candidate 1 - Zoom freeze frame via pigeon
    "Pigeonlatency: your Zoom freeze-frame arrives three meetings late",
    # Candidate 2 - selfie upload via handwritten letter
    "Postalpixel: that selfie uploads via smudged handwritten letter",
    # Candidate 3 - breakup text via pigeon
    "Letterlag: the breakup text arrives by pigeon after you've moved on",
    # Candidate 4 - 4K stream buffers one feather at a time
    "Quillbandwidth: your 4K stream buffers one feather at a time",
    # Candidate 5 - urgent reply via pigeon with worm guts
    "Airmailag: the urgent reply reaches you via pigeon, worm-guts stained",
]

def verify_entry(entry):
    """Verify entry meets all constraints."""
    # Total chars 1-180
    total_chars = len(entry)
    if total_chars < 1 or total_chars > 180:
        return False, f"Total chars {total_chars} not in 1-180"
    
    # Split into coined word and note (first word is coined word, rest is note)
    parts = entry.split(' ', 1)
    if len(parts) != 2:
        return False, "Must have coined word + note"
    
    coined_word = parts[0]
    note = parts[1]
    
    # Coined word must be one word (no spaces)
    if ' ' in coined_word:
        return False, f"Coined word has spaces: '{coined_word}'"
    
    # Note word count <= 8
    note_words = note.split()
    if len(note_words) > 8:
        return False, f"Note has {len(note_words)} words (>8): '{note}'"
    
    # Note chars <= 100
    note_chars = len(note)
    if note_chars > 100:
        return False, f"Note has {note_chars} chars (>100): '{note}'"
    
    # No newline in entry
    if '\n' in entry:
        return False, "Entry contains newline"
    
    return True, f"OK: total={total_chars}, coined='{coined_word}', note_words={len(note_words)}, note_chars={note_chars}"

print("=" * 60)
print("VERIFYING 5 CANDIDATE ENTRIES")
print("=" * 60)

for i, entry in enumerate(candidates, 1):
    ok, msg = verify_entry(entry)
    status = "✓ PASS" if ok else "✗ FAIL"
    print(f"\nCandidate {i}: {status}")
    print(f"  Entry: {entry}")
    print(f"  {msg}")

print("\n" + "=" * 60)
print("BEST CANDIDATE SELECTION")
print("=" * 60)

# Show detailed analysis of passing candidates
for i, entry in enumerate(candidates, 1):
    ok, msg = verify_entry(entry)
    if ok:
        parts = entry.split(' ', 1)
        coined = parts[0]
        note = parts[1]
        print(f"\nCandidate {i}: {entry}")
        print(f"  Coined word: '{coined}' (memorable compound fusing pigeon/post/letter)")
        print(f"  Note: '{note}' ({len(note.split())} words, {len(note)} chars)")
        print(f"  Total: {len(entry)} chars")
        print(f"  Gag: Slow Wi-Fi = carrier pigeon/handwritten letter delivery")