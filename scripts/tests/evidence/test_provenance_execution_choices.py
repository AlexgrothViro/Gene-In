# SPDX-License-Identifier: GPL-3.0-or-later
"""Achado #2 do parecer de 10/12/2026: o laudo deve mostrar decoy e montador.

Sem fixture fabricada: a configuração é resolvida pelo ``resolve_config.py``,
o perfil de busca é escrito pelo ``search_profile_manifest.py`` e o
``provenance.json`` sai do próprio ``write_provenance.py`` chamado com os
mesmos argumentos que ``scripts/evidence/run.sh`` usa. Quando BLAST+ está
instalado, o ``run.sh`` real também é executado com um banco composto
sintético e o ``evidence_report.md`` produzido é conferido.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts" / "lib"))

from scripts.evidence.export_evidence import execution_choices  # noqa: E402

PIPELINE = ROOT / "scripts" / "pipeline"
EVIDENCE = ROOT / "scripts" / "evidence"
PROFILES = ROOT / "config" / "evidence_profiles.json"
NOT_RECORDED = ("Não registrado", "Não registrado")


def run(args, **kwargs):
    result = subprocess.run(args, capture_output=True, text=True, **kwargs)
    if result.returncode != 0:
        raise AssertionError(f"{args[1:3]} falhou ({result.returncode}):\n{result.stderr[-3000:]}")
    return result


def search_profile(tmp: Path, *incoming: str, cli: tuple[str, ...] = ()) -> Path:
    """Resolve the run configuration and freeze it as the pipeline does."""
    config = tmp / "resolved_config.json"
    args = [
        sys.executable, str(PIPELINE / "resolve_config.py"), "pipeline",
        "--repo-root", str(tmp), "--sample-name", "amostra1",
        "--analysis-profiles-config", str(ROOT / "config" / "analysis_profiles.json"),
        "--out", str(config),
    ]
    for item in incoming:
        args += ["--incoming", item]
    for item in cli:
        args += ["--cli", item]
    run(args)
    manifest = tmp / "amostra1_search_profile.json"
    run([sys.executable, str(PIPELINE / "search_profile_manifest.py"), "--config", str(config),
         "--sample", "amostra1", "--out", str(manifest)])
    return manifest


def write_provenance(tmp: Path, manifest: Path | None) -> dict:
    """Call write_provenance.py the way scripts/evidence/run.sh does."""
    queries = tmp / "queries.fa"
    queries.write_text(">q1\nACGTACGTACGTACGTACGTACGT\n", encoding="utf-8")
    out = tmp / "run" / "provenance.json"
    out.parent.mkdir(exist_ok=True)
    args = [
        sys.executable, str(EVIDENCE / "write_provenance.py"), "--config", str(PROFILES),
        "--out", str(out), "--artifact", f"queries={queries}",
        "--value", "run_id=run-1", "--value", "sample_id=amostra1",
        "--value", "blast_parameter_source=external_input_unverified",
    ]
    if manifest is not None:
        args += ["--artifact", f"search_profile_manifest={manifest}"]
    run(args)
    return json.loads(out.read_text(encoding="utf-8"))


class ProvenanceRecordsExecutionChoices(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="genein_prov_choices_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_composite_database_and_assembler_reach_the_report(self):
        manifest = search_profile(
            self.tmp, "ASSEMBLER=spades", f"EVIDENCE_COMPOSITE_DB={self.tmp / 'banco' / 'composto'}",
            f"EVIDENCE_SUBJECT_LABELS={self.tmp / 'banco' / 'rotulos.tsv'}",
        )
        provenance = write_provenance(self.tmp, manifest)
        pipeline = provenance["effective_parameters"]["pipeline"]
        self.assertEqual(pipeline["assembler"], "spades")
        self.assertEqual(pipeline["evidence"]["composite_db"], str(self.tmp / "banco" / "composto"))
        self.assertEqual(provenance["effective_parameters"]["evidence"]["sample_id"], "amostra1")
        # O registro plano continua lá para os leitores antigos.
        self.assertEqual(provenance["parameters"]["sample_id"], "amostra1")
        self.assertEqual(execution_choices({"provenance": provenance}), ("spades", "Configurado"))

    def test_run_without_composite_database_says_so(self):
        manifest = search_profile(self.tmp, "ASSEMBLER=velvet")
        provenance = write_provenance(self.tmp, manifest)
        self.assertEqual(execution_choices({"provenance": provenance}), ("velvet", "Sem banco configurado"))

    def test_builder_dir_run_records_the_input_mode(self):
        # resolve_config keeps ASSEMBLER=velvet with --builder-dir; the input mode reaches the report.
        # sample_steps.sh passes --builder-dir as --cli BUILDER_DIR=...
        manifest = search_profile(self.tmp, cli=(f"BUILDER_DIR={self.tmp / 'saida_builder'}",))
        provenance = write_provenance(self.tmp, manifest)
        pipeline = provenance["effective_parameters"]["pipeline"]
        self.assertEqual((pipeline["assembler"], pipeline["input_mode"]), ("velvet", "BUILDER"))
        self.assertEqual(execution_choices({"provenance": provenance})[0], "Gene-In Builder (saída importada)")

    def test_standalone_evidence_without_search_profile_stays_not_recorded(self):
        provenance = write_provenance(self.tmp, None)
        self.assertEqual(provenance["effective_parameters"]["pipeline"], {})
        self.assertEqual(execution_choices({"provenance": provenance}), NOT_RECORDED)

    def test_older_flat_provenance_is_still_read(self):
        provenance = write_provenance(self.tmp, None)
        flat = {key: value for key, value in provenance.items() if key != "effective_parameters"}
        self.assertEqual(execution_choices({"provenance": flat}), NOT_RECORDED)


@unittest.skipUnless(all(shutil.which(tool) for tool in ("blastn", "makeblastdb", "blastdbcmd")),
                     "BLAST+ ausente")
class RealEvidenceRunReport(unittest.TestCase):
    """The real run.sh writes the decoy and assembler lines into evidence_report.md."""

    def test_evidence_report_shows_decoy_and_assembler(self):
        tmp = Path(tempfile.mkdtemp(prefix="genein_prov_report_"))
        self.addCleanup(shutil.rmtree, tmp, True)
        query = "ACGTCAGTGCATGACCTGACTAGCATCGTACGATGCTAGCTGACGTACGTCAGTGCATG"
        host = "ACGTCAGTGCATGACCTGACTAGCATCGTACGATGCTAGCTGACGTACGTCAGAAAAAA"
        (tmp / "query.fa").write_text(f">query_b4\n{query}\n", encoding="utf-8")
        (tmp / "panel.fa").write_text(
            f">target_ref\n{query}TGCATCGATCGT\n>host_ref\n{host}TGCATCGATCGT\n", encoding="utf-8")
        (tmp / "labels.tsv").write_text(
            "sseqid\tcategory\ttaxon\tsegment\n"
            "target_ref\tTARGET_VIRUS\tsynthetic_target\tunsegmented\n"
            "host_ref\tHOST\tsynthetic_host\tunsegmented\n", encoding="utf-8")
        run(["makeblastdb", "-in", str(tmp / "panel.fa"), "-dbtype", "nucl", "-parse_seqids",
             "-out", str(tmp / "panel")])
        run([sys.executable, str(ROOT / "scripts" / "tests" / "write_blast_fixture_manifest.py"),
             str(tmp / "panel")])
        manifest = search_profile(
            tmp, "ASSEMBLER=metaspades", f"EVIDENCE_COMPOSITE_DB={tmp / 'panel'}",
            f"EVIDENCE_SUBJECT_LABELS={tmp / 'labels.tsv'}",
        )
        run(["bash", str(EVIDENCE / "run.sh"), "--sample", "provchoices", "--queries", str(tmp / "query.fa"),
             "--profiles", str(PROFILES), "--evidence-root", str(tmp / "evidence"),
             "--run-id", "prov-choices-0001", "--composite-db", str(tmp / "panel"),
             "--subject-labels", str(tmp / "labels.tsv"), "--search-profile-manifest", str(manifest),
             "--threads", "1"], env={**os.environ, "THREADS": "1"})
        report = (tmp / "evidence" / "runs" / "prov-choices-0001" / "evidence_report.md").read_text(
            encoding="utf-8")
        self.assertIn("| Montador selecionado | metaspades |", report)
        self.assertIn("| Banco competitivo (decoy) na execução | Configurado |", report)


if __name__ == "__main__":
    unittest.main()
