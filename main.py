import random
import sys

cards = {}
definitions_to_terms = {}
log_lines = []

def out(text: str):
    print(text)
    log_lines.append(text)


def inp(prompt: str = ""):
    if prompt:
        out(prompt)

    s = input()
    log_lines.append(s)
    return s

def add_card():
    term = inp("The card:")
    while term in cards:
        term = inp(f'The card "{term}" already exists. Try again:')

    definition = inp("The definition of the card:")
    while definition in definitions_to_terms:
        definition = inp(f'The definition "{definition}" already exists. Try again:')

    cards[term] = (definition, 0)
    definitions_to_terms[definition] = term
    out(f'The pair ("{term}":"{definition}") has been added.')

def remove_card():
    term = inp("Which card?")
    if term in cards:
        definition, _ = cards.pop(term)
        definitions_to_terms.pop(definition, None)
        out("The card has been removed.")
    else:
        out(f'Can\'t remove "{term}": there is no such card.')

def import_cards(filename: str, show_msg: bool = True):
    try:
        count = 0
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line:
                    continue

                parts = line.split("::")
                term = parts[0]
                definition = parts[1] if len(parts) > 1 else ""
                mistakes = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else 0

                if term in cards:
                    old_def, _ = cards[term]
                    definitions_to_terms.pop(old_def, None)

                cards[term] = (definition, mistakes)
                definitions_to_terms[definition] = term
                count += 1

        if show_msg:
            out(f"{count} cards have been loaded.")
        return count
    except FileNotFoundError:
        if show_msg:
            out("File not found.")
        return 0

def export_cards(filename: str, show_msg: bool = True):
    with open(filename, "w", encoding="utf-8") as f:
        for term, (definition, mistakes) in cards.items():
            f.write(f"{term}::{definition}::{mistakes}\n")
    if show_msg:
        out(f"{len(cards)} cards have been saved.")
    return len(cards)

def ask_cards():
    times = int(inp("How many times to ask?"))
    terms = list(cards.keys())

    for _ in range(times):
        term = random.choice(terms)
        correct_def, mistakes = cards[term]
        answer = inp(f'Print the definition of "{term}":')

        if answer == correct_def:
            out("Correct!")
        else:
            cards[term] = (correct_def, mistakes + 1)
            if answer in definitions_to_terms:
                other_term = definitions_to_terms[answer]
                out(f'Wrong. The right answer is "{correct_def}", but your definition is correct for "{other_term}".')
            else:
                out(f'Wrong. The right answer is "{correct_def}".')

def save_log():
    filename = inp("File name:")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines))
        f.write("\n")
    out("The log has been saved.")

def hardest_card():
    if not cards:
        out("There are no cards with errors.")
        return

    max_err = max(m for _, m in cards.values())
    if max_err == 0:
        out("There are no cards with errors.")
        return

    hardest_terms = [t for t, (_, m) in cards.items() if m == max_err]
    if len(hardest_terms) == 1:
        out(f'The hardest card is "{hardest_terms[0]}". You have {max_err} errors answering it.')
    else:
        terms_str = ", ".join(f'"{t}"' for t in hardest_terms)
        out(f'The harest cards are {terms_str}. You have {max_err} errors answering them.')

def reset_stats():
    for term, (definition, _) in list(cards.items()):
        cards[term] = (definition, 0)
    out("Card statistics have been reset.")

def parse_args(argv):
    import_from = None
    export_to = None
    for a in argv[1:]:
        if a.startswith("--import_from="):
            import_from = a.split("=", 1)[1]
        elif a.startswith("--export_to="):
            export_to = a.split("=", 1)[1]
    return import_from, export_to

import_from, export_to = parse_args(sys.argv)
if import_from:
    import_cards(import_from, show_msg=True)

while True:
    action = inp("Input the action (add, remove, import, export, ask, exit, log, hardest card, reset stats):")

    if action == "add":
        add_card()
    elif action == "remove":
        remove_card()
    elif action == "import":
        import_cards(inp("File name:"), show_msg=True)
    elif action == "export":
        export_cards(inp("File name:"), show_msg=True)
    elif action == "ask":
        if cards:
            ask_cards()
        else:
            # not specified by task, but prevents random.choice crash if the user asks with no cards
            pass
    elif action == "log":
        save_log()
    elif action == "hardest card":
        hardest_card()
    elif action == "reset stats":
        reset_stats()
    elif action == "exit":
        out("Bye bye!")
        if export_to:
            export_cards(export_to, show_msg=True)
        break