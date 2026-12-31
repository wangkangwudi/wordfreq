"""Unit tests for the wordfreq statistics module."""

import unittest

from wordfreq.stats import count_words, text_summary, tokenize, top_n


class TestTokenize(unittest.TestCase):
    def test_lowercases_and_strips_punctuation(self):
        self.assertEqual(tokenize("Hello, hello WORLD!"), ["hello", "hello", "world"])

    def test_keeps_apostrophe_and_hyphen(self):
        self.assertEqual(tokenize("don't well-known"), ["don't", "well-known"])

    def test_empty_text(self):
        self.assertEqual(tokenize(""), [])


class TestCountWords(unittest.TestCase):
    def test_counts(self):
        counts = count_words(["a", "b", "a", "a", "c"])
        self.assertEqual(counts, {"a": 3, "b": 1, "c": 1})


class TestTextSummary(unittest.TestCase):
    def test_summary(self):
        text = "Hello world\nHello again\n"
        summary = text_summary(text)
        self.assertEqual(summary["words"], 4)
        self.assertEqual(summary["unique_words"], 3)
        self.assertEqual(summary["lines"], 2)
        self.assertEqual(summary["non_space_characters"], len("HelloworldHelloagain"))

    def test_empty_text(self):
        summary = text_summary("")
        self.assertEqual(summary["words"], 0)
        self.assertEqual(summary["unique_words"], 0)
        self.assertEqual(summary["lines"], 0)


class TestTopN(unittest.TestCase):
    def test_order_by_frequency_then_alpha(self):
        counts = {"b": 2, "a": 2, "c": 1}
        self.assertEqual(top_n(counts, 2), [("a", 2), ("b", 2)])

    def test_limit(self):
        counts = {"a": 5, "b": 3, "c": 1}
        self.assertEqual(len(top_n(counts, 2)), 2)


if __name__ == "__main__":
    unittest.main()
