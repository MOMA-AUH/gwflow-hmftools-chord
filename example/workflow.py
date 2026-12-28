import os
import tomllib
from pathlib import Path

from gwflow import Workflow
from gwflow_hmftools_chord import chord


profile = tomllib.loads(Path(__file__).with_name("profile.toml").read_text())
gwf = Workflow()
analysis = gwf.task(
    chord(
        tumor="tumour",
        purple={
            "somatic_vcf": "data/purple/tumour.purple.somatic.vcf.gz",
            "somatic_sv_vcf": "data/purple/tumour.purple.sv.vcf.gz",
        },
        fasta="data/reference.fa",
        fai="data/reference.fa.fai",
        sequence_dict="data/reference.dict",
        resources=profile["resources"],
        image=os.environ.get("WORKFLOW_SIF"),
    ),
    key="pair",
    result_dir="chord",
)
