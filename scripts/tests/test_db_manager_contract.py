# SPDX-License-Identifier: GPL-3.0-or-later
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class DbManagerContractTests(unittest.TestCase):
    def test_bowtie2_cache_contract_accepts_small_and_large_indexes(self):
        text = (ROOT / "scripts" / "ops" / "db_manager.sh").read_text(encoding="utf-8")
        self.assertIn("for ext in bt2 bt2l", text)
        self.assertIn('bowtie2_index_complete "$BOWTIE2_INDEX"', text)
        self.assertIn('BUILD_EXT="bt2l"', text)
        self.assertIn('BUILD_EXT="bt2"', text)

    def test_evidence_receives_database_and_input_provenance(self):
        pipeline = "\n".join((ROOT / "scripts/pipeline" / part).read_text(encoding="utf-8") for part in ("prepare_run.sh", "sample_steps.sh", "run.sh"))
        runner = (ROOT / "scripts" / "evidence" / "run.sh").read_text(encoding="utf-8")
        self.assertIn('DATABASE_MANIFEST="${BLAST_DB}.db-manifest.json"', pipeline)
        self.assertIn('--database-manifest "$DATABASE_MANIFEST"', pipeline)
        self.assertIn('--artifact "database_generation_manifest=$DATABASE_MANIFEST"', runner)
        self.assertIn('--artifact "input_r1=$R1"', runner)
        self.assertIn('--artifact "input_single=$SINGLE"', runner)

    def test_ncbi_download_is_retrying_and_fail_closed(self):
        common = (ROOT / "scripts" / "lib" / "common.sh").read_text(encoding="utf-8")
        manager = (ROOT / "scripts" / "ops" / "db_manager.sh").read_text(encoding="utf-8")
        self.assertIn("fetch_ncbi_fasta()", common)
        self.assertIn("EDIRECT_RETRIES", common)
        self.assertIn("grep -q '^>'", common)
        self.assertIn('fetch_ncbi_fasta "$REF_TMP"', manager)
        self.assertIn('input_validation.py" fasta "$REF_TMP', manager)

    def test_all_runtime_preflights_accept_blast_v5_aliases(self):
        common = (ROOT / "scripts" / "lib" / "common.sh").read_text(encoding="utf-8")
        pipeline = "\n".join((ROOT / "scripts/pipeline" / part).read_text(encoding="utf-8") for part in ("prepare_run.sh", "sample_steps.sh", "run.sh"))
        legacy_blast = (ROOT / "scripts" / "legacy" / "ptv" / "blast.sh").read_text(encoding="utf-8")
        environment = (ROOT / "scripts" / "ops" / "check_env.sh").read_text(encoding="utf-8")

        self.assertIn("validate_blast_database()", common)
        # -db is wrapped through blast_db_arg() so a database path containing
        # spaces is not misread by BLAST+ as a whitespace-separated list.
        self.assertIn("blast_db_arg()", common)
        self.assertIn('blastdbcmd -db "$(blast_db_arg "$database")" -info', common)
        self.assertIn('validate_blast_database "$BLAST_DB"', pipeline)
        self.assertIn('check_blast_database "$DB"', legacy_blast)
        self.assertIn('inspect_blast_database "$DIAG_BLAST_DB"', environment)
        self.assertIn('validate_blast_database "$database"', environment)
        self.assertNotIn('${BLAST_DB}.nhr', pipeline)
        self.assertNotIn('${DB}.nhr', legacy_blast)


@unittest.skipUnless(os.name != 'nt' and shutil.which('bash'), 'requires a Unix shell')
class DatabasePreparationDefenses(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.bin = self.root / 'bin'
        self.bin.mkdir()
        self.work = self.root / 'work'
        self.ref = self.work / 'data/ref/custom.fa'
        self.ref.parent.mkdir(parents=True)
        self.ref.write_text('>anterior\nACGT\n', encoding='ascii')
        self.alias = self.work / 'blastdb/custom.nal'
        self.alias.parent.mkdir()
        self.alias.write_text('alias anterior\n', encoding='ascii')
        self.fetch = self.root / 'called-fetch'
        self.environment = {**os.environ, 'PATH': str(self.bin) + os.pathsep + os.environ['PATH'],
                            'GENEIN_WORK_ROOT': str(self.work), 'GENEIN_CONFIG_FILE': str(self.root / 'sem-config.env'),
                            'DB': 'custom', 'DB_QUERY': 'controle-ficticio', 'REF_FASTA': '',
                            'DB_RETMAX': '', 'DB_ALLOW_LARGE': '0', 'DB_MAX_SEQUENCES': '20000',
                            'BLAST_DB': '', 'BOWTIE2_INDEX': '', 'DB_MIN_FREE_GIB': '0',
                            'EDIRECT_RETRIES': '1', 'FAKE_FETCH_MARK': str(self.fetch)}
        self.tool('esearch', "printf 'resposta ficticia\\n'\n")
        self.tool('efetch', '''cat >/dev/null
touch "$FAKE_FETCH_MARK"
printf '>novo\\nACGT\\n'
''')

    def tool(self, name, script):
        executable = self.bin / name
        executable.write_text('#!/bin/sh\n' + script, encoding='utf-8')
        executable.chmod(0o755)

    def counting_tool(self, command):
        # The real consumer reads the response before returning its count.
        self.tool('xtract', f'cat >/dev/null\n{command}\n')

    def prepare(self):
        result = subprocess.run(['bash', str(ROOT / 'scripts/ops/db_manager.sh'), 'setup-blast'],
                                cwd=self.work, env=self.environment, text=True, capture_output=True, timeout=15)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertEqual(self.ref.read_text(encoding='ascii'), '>anterior\nACGT\n')
        self.assertEqual(self.alias.read_text(encoding='ascii'), 'alias anterior\n')
        self.assertFalse(list(self.ref.parent.glob('custom.fa.download.*')))
        return result.stderr

    def test_unverified_empty_or_oversized_counts_do_not_start_the_transfer(self):
        for command, kind in (('exit 7', 'DATABASE_COUNT_UNAVAILABLE'),
                              ('echo 0', 'DATABASE_NO_RECORDS'),
                              ('echo 25001', 'DATABASE_LIMIT_EXCEEDED')):
            with self.subTest(kind=kind):
                self.counting_tool(command)
                self.assertIn(f'[{kind}]', self.prepare())
                self.assertFalse(self.fetch.exists())

    def test_partial_transfer_leaves_the_active_files_in_place(self):
        self.counting_tool('echo 2')
        self.assertIn('[DATABASE_DOWNLOAD_INCOMPLETE]', self.prepare())
        self.assertTrue(self.fetch.is_file())

    def test_transport_error_with_zero_exit_rejects_a_partial_response(self):
        self.counting_tool('echo 1')
        self.tool('efetch', "cat >/dev/null\nprintf '>novo\\nACGT\\n'\necho 'curl: (56) interrupted fixture' >&2\n")
        self.assertIn('[DATABASE_DOWNLOAD_INCOMPLETE]', self.prepare())

    def test_count_and_download_read_the_same_search(self):
        searches = self.root / 'searches'
        self.tool('esearch', f"echo x >> '{searches}'\nprintf 'busca-unica\\n'\n")
        self.tool('efetch', f"""grep -qx busca-unica || exit 9
touch "$FAKE_FETCH_MARK"
printf '>novo\\nACGT\\n'
""")
        self.counting_tool('echo 2')
        self.assertIn('[DATABASE_DOWNLOAD_INCOMPLETE]', self.prepare())
        self.assertTrue(self.fetch.is_file())
        self.assertEqual(searches.read_text(encoding='ascii').count('x'), 1)
        self.assertFalse(list(self.ref.parent.glob('custom.fa.search.*')))

    def test_builder_failure_leaves_the_previous_reference_and_index_in_place(self):
        self.counting_tool('echo 1')
        self.tool('makeblastdb', 'echo builder-fixture-failure >&2\nexit 19\n')
        self.tool('blastdbcmd', 'exit 0\n')
        self.tool('blastdb_aliastool', 'exit 22\n')
        self.assertIn('builder-fixture-failure', self.prepare())
        self.assertTrue(self.fetch.is_file())

    def test_failed_index_activation_restores_the_previous_reference(self):
        self.counting_tool('echo 1')
        self.tool('makeblastdb', '''
if [ "$1" = '-version' ]; then echo 'makeblastdb: fixture'; exit 0; fi
while [ "$#" -gt 0 ]; do
    if [ "$1" = '-out' ]; then shift; prefix="$1"; fi
    shift
done
cat >/dev/null
printf 'staged index\\n' > "${prefix}.nin"
''')
        self.tool('blastdbcmd', 'exit 0\n')
        self.tool('blastdb_aliastool', 'exit 31\n')
        self.assertIn('BLAST alias creation failed', self.prepare())
        self.assertTrue(self.fetch.is_file())
        self.assertFalse(list(self.ref.parent.glob('custom.fa.previous.*')))


if __name__ == "__main__":
    unittest.main()
