import os
import sys
import unittest


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC_ROOT = os.path.join(REPO_ROOT, 'src')
if SRC_ROOT not in sys.path:
    sys.path.insert(0, SRC_ROOT)

from gb.maps.transform import _format_beschreibung_html


class BeschreibungFormatTests(unittest.TestCase):
    def test_regression_aktenzeichen_not_split_as_date(self):
        text = (
            '2015 Meldung der UNB Mitte unter Aktenzeichen UmNat 522 1442‐0128‐15 '
            '2017-07 an drei Abenden mit 16 Personen'
        )

        html = _format_beschreibung_html(text)

        self.assertIn('<span class="gb-desc-date">2015</span>', html)
        self.assertIn('Meldung der UNB Mitte unter Aktenzeichen UmNat 522 1442‐0128‐15', html)
        self.assertNotIn('<span class="gb-desc-date">1442</span>', html)
        self.assertIn('<span class="gb-desc-date">2017-07</span>', html)

    def test_supported_date_variants(self):
        text = '2023/2024 Hinweis 2023.06/07 Notiz 2011 Meldung'
        html = _format_beschreibung_html(text)

        self.assertIn('<span class="gb-desc-date">2023/2024</span>', html)
        self.assertIn('<span class="gb-desc-date">2023.06/07</span>', html)
        self.assertIn('<span class="gb-desc-date">2011</span>', html)

    def test_dash_prefixed_year_not_parsed_as_date(self):
        text = 'Aktenzeichen -2011 nicht als Datum; auch - 2012 nicht. 2013 ist Datum.'
        html = _format_beschreibung_html(text)

        self.assertNotIn('<span class="gb-desc-date">2011</span>', html)
        self.assertNotIn('<span class="gb-desc-date">2012</span>', html)
        self.assertIn('<span class="gb-desc-date">2013</span>', html)


if __name__ == '__main__':
    unittest.main()