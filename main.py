"""A tiny midnight-fridge confession, assembled from borrowed light."""

def _glow_from_the_doorway():
    # The fridge does not open; it auditions us.
    return "Opening the fridge at midnight"

def _what_the_leftovers_whisper():
    suspects = {
        "hungry": "is just me hoping yesterday's leftovers",
        "curious": "is just me checking whether the cheese",
    }
    mood_at_12_04 = "hungry"
    return suspects[mood_at_12_04]

def _the_uninvited_witness():
    demands = ["a raise", "weekends off", "better hours"]
    return f"have formed a union and negotiated {demands[2]} without me"

def _stitch_the_confession():
    opening_beat = _glow_from_the_doorway()
    hopeful_beat = _what_the_leftovers_whisper()
    closing_beat = _the_uninvited_witness()
    return f"{opening_beat} {hopeful_beat} {closing_beat}."

def main():
    midnight_line = _stitch_the_confession()
    print(midnight_line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(midnight_line + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
