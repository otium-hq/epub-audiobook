import os
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from audiobook_generator.config.general_config import GeneralConfig
from audiobook_generator.core.audiobook_generator import AudiobookGenerator


class TestAudiobookGenerator(unittest.TestCase):
    def test_cover_is_written_beside_the_chapters(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = MagicMock(
                output_folder=tmp,
                preview=False,
                output_text=False,
                chapter_start=1,
                chapter_end=1,
                no_prompt=True,
                log="INFO",
                worker_count=1,
            )
            config = GeneralConfig(args)
            parser = MagicMock()
            parser.get_chapters.return_value = [("One", "text")]
            parser.get_book_cover.return_value = (b"PNG", ".png")
            tts = MagicMock()
            tts.get_break_string.return_value = " "
            tts.estimate_cost.return_value = 0.0
            with (
                patch(
                    "audiobook_generator.core.audiobook_generator.get_book_parser",
                    return_value=parser,
                ),
                patch(
                    "audiobook_generator.core.audiobook_generator.get_tts_provider",
                    return_value=tts,
                ),
                patch("audiobook_generator.core.audiobook_generator.multiprocessing.Pool"),
            ):
                AudiobookGenerator(config).run()
            with open(os.path.join(tmp, "cover.png"), "rb") as f:
                self.assertEqual(f.read(), b"PNG")


if __name__ == "__main__":
    unittest.main()
