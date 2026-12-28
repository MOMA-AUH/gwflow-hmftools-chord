# gwflow-hmftools-chord

Predict homologous recombination deficiency from paired PURPLE calls using CHORD 2.1.2. For research use only.

Provide a matching FASTA, FAI, and dictionary. Sparse samples can yield an indeterminate HR status. The miniature reference is only for the empty example VCFs.

## Example

Run [the example](example/workflow.py) from its directory with Python 3.12,
gwflow 1.2.1 or later in the 1.x series, and Apptainer on x86-64 Linux.
Use an absolute `WORKFLOW_SIF` path for source builds. Released packages
default to the verified registry image. Start local workers in the same directory
with `gwflow -b local workers -n 2 --max-memory 4g`.

```bash
gwflow -b local run
gwflow -b local wait
ls results/chord
```

The retained keys are `mutation_contexts`, `prediction`.
Set cores, memory, and walltime in [the job profile](example/profile.toml).
See [the release guide](docs/releasing.md) for installed tests and publication.
