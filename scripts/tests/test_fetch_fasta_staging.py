# SPDX-License-Identifier: GPL-3.0-or-later
"""Achado #22 (parecer de 10/12/2026): fetch_fasta.sh não grava o download direto no destino.

Um download interrompido deixava um FASTA parcial em data/ref/ptv_db.fa, que a
execução seguinte aceitava como "já existe e não está vazio". O download agora
vai para um arquivo temporário (mktemp), é conferido e só então substitui o
destino. EDirect é simulado por executáveis fictícios; nada é baixado.
"""
import os
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "legacy" / "ptv" / "fetch_fasta.sh"


class FetchFastaStagingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.out = self.root / "ref" / "ptv_db.fa"

    def tool(self, name: str, body: str) -> None:
        path = self.bin / name
        path.write_text("#!/usr/bin/env bash\n" + textwrap.dedent(body), encoding="utf-8")
        path.chmod(0o755)

    def run_script(self):
        env = {**os.environ, "PATH": f"{self.bin}:{os.environ['PATH']}", "EDIRECT_RETRIES": "1", "EDIRECT_RETRY_DELAY": "0"}
        return subprocess.run(["bash", str(SCRIPT), str(self.out)], capture_output=True, text=True, env=env, check=False)

    def leftovers(self):
        return sorted(path.name for path in self.out.parent.iterdir() if path.name != self.out.name)

    def test_interrupted_download_leaves_no_partial_reference(self):
        self.tool("esearch", "cat >/dev/null || true; echo '<ENTREZ_DIRECT/>'\n")
        self.tool("efetch", "cat >/dev/null; printf '>parcial\\nACGTAC'; exit 1\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.out.exists(), "um download interrompido virou a referência")
        self.assertEqual(self.leftovers(), [])
        # A execução seguinte tenta de novo em vez de aceitar um arquivo parcial.
        self.tool("efetch", "cat >/dev/null; printf '>ficticio_1\\nACGTACGTAC\\n'\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.out.read_text(encoding="utf-8"), ">ficticio_1\nACGTACGTAC\n")
        self.assertEqual(self.leftovers(), [])

    def test_invalid_download_does_not_replace_the_reference(self):
        self.tool("esearch", "cat >/dev/null || true; echo '<ENTREZ_DIRECT/>'\n")
        self.tool("efetch", "cat >/dev/null; printf '>ficticio_1\\nACGT\\n>ficticio_1\\nACGT\\n'\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.out.exists())
        self.assertEqual(self.leftovers(), [])


if __name__ == "__main__":
    unittest.main()
