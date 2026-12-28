from collections.abc import Mapping


def required(name, value):
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValueError(f"Missing input {name}")
    return value


def stage_inputs(tumor, purple, fasta, fai, sequence_dict):
    if not isinstance(purple, Mapping):
        raise TypeError("purple must be a mapping")
    return {
        f"purple/{tumor}.purple.somatic.vcf.gz": required("purple.somatic_vcf", purple.get("somatic_vcf")),
        f"purple/{tumor}.purple.sv.vcf.gz": required("purple.somatic_sv_vcf", purple.get("somatic_sv_vcf")),
        "reference.fa": required("fasta", fasta),
        "reference.fa.fai": required("fai", fai),
        "reference.dict": required("sequence_dict", sequence_dict),
    }
