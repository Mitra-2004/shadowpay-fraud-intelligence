"""Verify the generator can be called as an imported module."""
import importlib.util
import os
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'src' / 'generate_data.py'

class GeneratorTests(unittest.TestCase):
    def test_imported_generator(self):
        spec = importlib.util.spec_from_file_location('shadow_generator', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        original = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                frame = module.generate(n=20, seed=42)
                self.assertEqual(len(frame), 20)
                self.assertTrue(Path('data/raw/transactions.csv').is_file())
                self.assertTrue(frame.transaction_id.is_unique)
                self.assertTrue(frame.hour.between(0, 23).all())
                self.assertTrue(frame.fraud.isin([0, 1]).all())
                self.assertTrue(frame.merchant_risk.between(0, 1).all())
                repeated = module.generate(n=20, seed=42)
                self.assertTrue(frame.equals(repeated))
            finally:
                os.chdir(original)
