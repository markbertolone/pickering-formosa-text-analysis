"""Run three unseeded searches for actor wording in page-linked OCR text."""

import json
import re
import sys
from pathlib import Path

import spacy


ACTOR_ROLE = (
    r"people|folk|fisher[- ]folk|fisherm[ae]n|fishermen|inhabitants?|natives?|villagers?|"
    r"settlers?|colonists?|colonialists?|emigrants?|immigrants?|refugees?|"
    r"missionar(?:y|ies)|converts?|catechists?|clergy|priests?|fathers?|schoolmasters?|"
    r"Christians?|officials?|officers?|soldiers?|troops|militia|marines?|sailors?|seamen|"
    r"crew(?:s|men)?|captains?|consuls?|consulates?|mandarins?|governors?|magistrates?|"
    r"commands?|commanders?|traders?|merchants?|laborers?|labourers?|intermediaries|"
    r"interpreters?|brokers?|guides?|headm[ae]n|chiefs?|chieftains?|tribes?|communities|"
    r"clans?|races?|women|men|families|villages?|subjects?|arm(?:y|ies)|forces?|rebels?|"
    r"pirates?|servants?|slaves?|disciples|braves|garrisons?|government|worshippers?|rulers?"
)
HEAD_ROLE = (
    r"people|folk|tribe|village|community|clan|nation|race|party|company|society|"
    r"association|crew|regiment|battalion"
)
PROPER = r"[A-Z][a-zÀ-ÖØ-öø-ÿ]{1,}(?:[-’'][A-Za-zÀ-ÖØ-öø-ÿ]+)*"
COMMON_MODIFIERS = (
    r"foreign|local|native|indigenous|aboriginal|colonial|imperial|military|naval|civil|"
    r"provincial|government|religious|Christian|Catholic|Protestant|Presbyterian|Dominican|"
    r"missionary|shipwrecked|merchant|fishing|camphor|salt|treaty[- ]port|coasting|"
    r"armed|mounted|regular|territorial|settler|commercial"
)
PROPER_EXCLUDES = {
    "A", "An", "And", "As", "At", "Here", "He", "His", "Her", "How", "I",
    "In", "It", "Its", "Later", "Let", "Many", "May", "Meanwhile", "More",
    "My", "Most", "Mr", "Mrs", "Much", "No", "Now", "On", "One", "Or",
    "Our", "She", "So", "Some", "Such", "That", "The", "Their", "Them",
    "Then", "There", "These", "They", "This", "Those", "Though", "Three",
    "Thus", "To", "Two", "Under", "We", "Well", "When", "Where", "Which",
    "While", "Who", "Whom", "With", "Without", "You", "Your",
}
ROLE_PATTERNS = {
    "descriptor + role": re.compile(
        rf"(?<![\w’'-])(?P<lead>(?:(?:{PROPER}|(?i:{COMMON_MODIFIERS}))\s+){{1,3}})"
        rf"(?P<role>(?i:{ACTOR_ROLE}))\b"
    ),
    "role + explicit designation": re.compile(
        rf"\b(?P<label>(?i:{HEAD_ROLE})\s+(?i:of|called|named)\s+(?:(?i:the)\s+)?"
        rf"{PROPER}(?:\s+{PROPER}){{0,2}})\b"
    ),
    "collective named by apposition": re.compile(
        rf"\b(?P<label>(?i:called|known as|termed|named)\s+(?:(?i:the)\s+)?"
        rf"{PROPER}(?:\s+{PROPER}){{0,2}})\b"
    ),
}
ROLE_REFERENCE = re.compile(rf"\b(?i:{HEAD_ROLE}|{ACTOR_ROLE})\b")


def extract_role_candidates(page_text, pdf_page):
    """Yield candidate actor labels with page context in rule order."""
    # Keep visible hyphens and remove discretionary soft hyphens between letters.
    visible = re.sub(r"(?<=\w)\u00ad\s*(?=\w)", "", page_text)
    visible = re.sub(r"(?<=\w)-[ \t]*\n[ \t]*(?=\w)", "-", visible)
    visible = re.sub(r"\s+", " ", visible).strip()
    seen = set()
    for rule, pattern in ROLE_PATTERNS.items():
        for match in pattern.finditer(visible):
            start, end = match.span()
            if rule == "descriptor + role":
                words = list(re.finditer(r"\S+", match["lead"]))
                while words and words[0].group(0) in PROPER_EXCLUDES:
                    words.pop(0)
                if not words:
                    continue
                start += words[0].start()
            else:
                if rule == "collective named by apposition":
                    nearby = re.split(r"[.!?;:]", visible[max(0, start - 70):start])[-1]
                    if not ROLE_REFERENCE.search(nearby):
                        continue
                trailing = match["label"].split()
                while trailing and trailing[-1] in PROPER_EXCLUDES:
                    trailing.pop()
                if len(trailing) <= 2:
                    continue
                end = start + len(" ".join(trailing))
            span = start, end
            if span in seen:
                continue
            seen.add(span)
            yield {
                "label": visible[start:end],
                "pdf_page": pdf_page,
                "context": visible[max(0, start - 100):min(len(visible), end + 100)],
                "rule": rule,
            }


CAPITALIZED_WORD = r"[A-Z][a-z]+(?:[-'’][A-Za-z][a-z]*)*"
CAPITALIZED_NAME = re.compile(
    rf"(?<!\w){CAPITALIZED_WORD}"
    rf"(?:[ \t]+(?:de|van|of|la)?[ \t]*{CAPITALIZED_WORD}){{0,3}}(?![\w-])"
)
LINE_WRAP = re.compile(r"(?<=[^\W\d_])-[ \t]*\n[ \t]*(?=[^\W\d_])")
APOSTROPHES = str.maketrans("‘’", "''")


def normalize(label):
    return " ".join(label.translate(APOSTROPHES).split())


def discover(pages):
    """Generate candidates before consulting the reviewed label list."""
    model = spacy.load("en_core_web_sm", enable=["tok2vec", "ner"])
    ner_text = (" ".join(text.replace("\u00ad", "").split()) for text in pages.values())
    return {
        "SpaCy": [entity.text for doc in model.pipe(ner_text, batch_size=16)
                  for entity in doc.ents],
        "Capitalization": [
            match.group()
            for text in pages.values()
            for match in CAPITALIZED_NAME.finditer(LINE_WRAP.sub("-", text).translate(APOSTROPHES))
        ],
        "Role phrases": [
            row["label"]
            for pdf_page, text in pages.items()
            for row in extract_role_candidates(text, pdf_page)
        ],
    }


def summarize(candidates, reviewed):
    normalized = {method: {normalize(label).casefold() for label in labels}
                  for method, labels in candidates.items()}
    comparison = []
    for label in reviewed:
        pattern = re.compile(r"(?<![^\W\d_])" + re.escape(normalize(label).casefold())
                             + r"(?![^\W\d_])")
        comparison.append({"Label": label, **{
            method: any(pattern.search(candidate) for candidate in labels)
            for method, labels in normalized.items()
        }})
    return {
        "methods": [{"Method": method, "Candidate occurrences": len(labels),
                     "Distinct candidate strings": len(normalized[method])}
                    for method, labels in candidates.items()],
        "comparison": comparison,
    }


def main():
    input_path, output_path = map(Path, sys.argv[1:])
    inputs = json.loads(input_path.read_text(encoding="utf-8"))
    candidates = discover(inputs["pages"])
    result = summarize(candidates, inputs["reviewed"])
    output_path.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()

