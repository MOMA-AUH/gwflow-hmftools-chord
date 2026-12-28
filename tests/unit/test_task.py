import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

from gwflow_hmftools_chord import chord


class TaskTests(unittest.TestCase):
    def test_example(self):
        with patch.dict("os.environ", WORKFLOW_SIF="/fixture.sif"):
            workflow = runpy.run_path(Path(__file__).resolve().parents[2] / "example/workflow.py")
        self.assertEqual(set(workflow["analysis"].outputs), {'mutation_contexts', 'prediction'})

    def test_inputs(self):
        args = dict(tumor="tumour", resources=dict(cores=1, memory="3g", walltime="00:05:00"),
                    image="/fixture.sif", purple={})
        with self.assertRaisesRegex(ValueError, "somatic_vcf"):
            chord(**args, **dict.fromkeys(['fasta', 'fai', 'sequence_dict'], "input"))
        with self.assertRaisesRegex(ValueError, "tumor"):
            chord(**(args | dict(tumor="../T")), **dict.fromkeys(['fasta', 'fai', 'sequence_dict'], "input"))
