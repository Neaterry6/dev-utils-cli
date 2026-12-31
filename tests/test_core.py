
import sys, unittest
sys.path.insert(0,"src")
from dev_utils.core import *
class T(unittest.TestCase):
    def test_json(self): self.assertIn('"a": 1',format_json('{"a":1}')); self.assertEqual(minify_json('{"a": 1}'),'{"a":1}')
    def test_hash(self): self.assertEqual(hash_text("abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_encode_roundtrip(self):
        for k in ("base64","url","hex"): self.assertEqual(decode(encode("hi there",k),k),"hi there")
    def test_password_uuid(self): self.assertEqual(len(gen_password(24)),24); self.assertEqual(len(gen_uuid()),36)
    def test_cron(self): self.assertIn("Monday",explain_cron("0 9 * * 1"))
    def test_yaml(self): self.assertIn("a: 1",format_yaml("a: 1  \n"))
if __name__=="__main__": unittest.main()
