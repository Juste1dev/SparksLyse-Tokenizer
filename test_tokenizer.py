import unittest

from tokenizer import SpakslyseTokenizer


class SpakslyseTokenizerTests(unittest.TestCase):
    def test_encode_uses_lowercase_sorted_vocabulary(self):
        tokenizer = SpakslyseTokenizer("Banane pomme banane")

        self.assertEqual(tokenizer.encode("POMME banane"), [1, 0])

    def test_decode_returns_words_for_encoded_ids(self):
        tokenizer = SpakslyseTokenizer("soleil lune")

        self.assertEqual(tokenizer.decode(tokenizer.encode("lune soleil")), "lune soleil")

    def test_empty_text_produces_empty_encoding_and_decoding(self):
        tokenizer = SpakslyseTokenizer("")

        self.assertEqual(tokenizer.encode(""), [])
        self.assertEqual(tokenizer.decode([]), "")


if __name__ == "__main__":
    unittest.main()
