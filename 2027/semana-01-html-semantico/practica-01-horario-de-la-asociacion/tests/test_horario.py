"""Contratos observables del HTML entregado en site/index.html."""
from html.parser import HTMLParser
import re
import unicodedata
from pathlib import Path
import unittest

SITE = Path(__file__).resolve().parents[1] / "site"
DAYS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
EXPECTED = {
    "Lunes": ("10:00", "13:00", "Arte"),
    "Martes": ("16:00", "19:00", "Danza"),
    "Miércoles": ("18:00", "21:00", "Reunión"),
    "Jueves": ("10:00", "13:00", "Arte"),
    "Viernes": ("16:00", "20:00", "Cine"),
    "Sábado": ("09:00", "14:00", "Mercado"),
    "Domingo": (None, None, "Cerrado"),
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}


class Schedule(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.tags = []
        self.entries = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag in {"dt", "dd"} and "dl" in self.stack:
            self.entries.append((tag, []))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.stack and any(tag in self.stack for tag in ("dt", "dd")) and self.entries:
            self.entries[-1][1].append(data)


def compact(value):
    """Normalize whitespace and equivalent Unicode punctuation in visible text."""
    value = unicodedata.normalize("NFKC", value).replace("\u00a0", " ")
    value = re.sub(r"\s*[-–—]\s*", "-", value)
    return re.sub(r"\s+", " ", value).strip().casefold()


class ScheduleTest(unittest.TestCase):
    def setUp(self):
        self.document = Schedule()
        self.document.feed((SITE / "index.html").read_text(encoding="utf-8"))
        self.tags = self.document.tags

    def test_calendar_has_seven_two_part_entries(self):
        entries = [(tag, "".join(text).strip()) for tag, text in self.document.entries]
        self.assertEqual([text for tag, text in entries if tag == "dt"], DAYS)
        self.assertEqual([tag for tag, _ in entries], ["dt", "dd"] * 7)
        self.assertTrue(all(text for _, text in entries))
        self.assertEqual(entries[-1], ("dd", "Cerrado"))

    def test_each_day_matches_business_hours_and_activity(self):
        self.assert_schedule(self.document)

    def assert_schedule(self, document):
        entries = [(tag, "".join(text)) for tag, text in document.entries]
        days = [compact(text) for tag, text in entries if tag == "dt"]
        descriptions = [compact(text) for tag, text in entries if tag == "dd"]
        self.assertEqual(days, [compact(day) for day in DAYS])
        self.assertEqual(len(descriptions), len(EXPECTED))

        for day, description in zip(DAYS, descriptions):
            start, end, activity = EXPECTED[day]
            if start is None:
                self.assertEqual(description, compact(activity), day)
                continue

            # Accept a colon, middle dot, comma, or dash as a readable separator;
            # whitespace and en/em/hyphen variants are normalized above.
            match = re.fullmatch(
                r"(\d{1,2}:\d{2})-(\d{1,2}:\d{2})\s*(?:[·,:;]\s*)?(.+)",
                description,
            )
            self.assertIsNotNone(match, f"{day}: falta una franja horaria y actividad: {description!r}")
            self.assertEqual(match.groups(), (start, end, compact(activity)), day)

    def test_equivalent_spacing_and_nested_markup_are_accepted(self):
        document = Schedule()
        document.feed(
            "<dl><dt>Lunes</dt><dd><span>10:00</span> &mdash; "
            "<strong>13:00</strong> &nbsp;· <em>Arte</em></dd>"
            "<dt>Martes</dt><dd>16:00 - 19:00: Danza</dd>"
            "<dt>Miércoles</dt><dd>18:00–21:00 · Reunión</dd>"
            "<dt>Jueves</dt><dd>10:00–13:00 · Arte</dd>"
            "<dt>Viernes</dt><dd>16:00–20:00 · Cine</dd>"
            "<dt>Sábado</dt><dd>09:00–14:00 · Mercado</dd>"
            "<dt>Domingo</dt><dd>Cerrado</dd></dl>"
        )
        self.assert_schedule(document)

    def test_language_main_title_and_viewport(self):
        self.assertIn(("html", {"lang": "es"}), self.tags)
        self.assertEqual(sum(name == "h1" for name, _ in self.tags), 1)
        self.assertEqual(sum(name == "main" for name, _ in self.tags), 1)
        self.assertTrue(any(name == "meta" and attrs.get("name") == "viewport"
                            and "width=device-width" in attrs.get("content", "")
                            for name, attrs in self.tags))

    def test_contact_and_local_resources(self):
        self.assertTrue(any(name == "a" and attrs.get("href") == "#contacto" for name, attrs in self.tags))
        self.assertEqual(sum(attrs.get("id") == "contacto" for _, attrs in self.tags), 1)
        self.assertFalse(any(name == "script" for name, _ in self.tags))
        self.assertFalse(any(attrs.get(key, "").startswith(("http:", "https:", "//"))
                             for _, attrs in self.tags for key in ("href", "src")))


if __name__ == "__main__":
    unittest.main()
