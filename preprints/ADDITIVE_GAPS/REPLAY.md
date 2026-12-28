# Reproducing Preprint 1.0

Work on a copy of the edition. The SHA-256 manifest describes the distributed files before any compilation. Python 3.10 or later and PyMuPDF are needed for the edition checks. Tectonic is used for typesetting.

## Edition

From the directory containing this file, run

```text
python -X utf8 -B 03_reproducibility/verify.py
python -X utf8 -B 03_reproducibility/check_axioms.py
python -X utf8 -B 03_reproducibility/check_bands.py
```

The first command checks file digests, the ZIP inventory, the interval boundaries, the formulas and code spans across languages, PDF links and margins, recorded reference metadata, and nine exact finite examples. It does not contact publishers. The second checks the recorded Lean diagnostics and inventories. The third compares the printed table in both languages and formats with the 33 Lean rows, recomputes the rational margins, and checks the numerical comparison at heights 34 and 35. These checks do not compile Lean.

To regenerate the PDFs in a working copy, run `python -X utf8 build.py en` and `python -X utf8 build.py es`. Each run regenerates TeX, runs Tectonic twice, and writes page renders and logs in the validation directory. PDF metadata and installed fonts can affect the resulting bytes.

## Lean 4.35.0

Extract [the archive](05_formalization/Additive-Gaps-Lean-Certo-1.0.zip) into a fresh directory **outside** this edition. Its SHA-256 is `bfba7b1829ce23be834d40dd35c139bace79317520183873d312037e28794d48`. From the extracted `s66-lean` directory, with elan installed, run

```text
lake exe cache get
lake build S66 Audit
python -X utf8 AllN/verify.py
python -X utf8 AllN/verify.py --fresh
lake env lean /absolute/path/to/06_proof_ledger/Structure.lean
```

Replace the last path with the path in this edition. Use the pinned manifest. The base build stops at an earlier bound. The fresh command compiles the 20 intermediate and 10 final modules, checks the 33 rational intervals, and compares the final 41 axiom reports with the frozen records. The preceding command checks the archived reports for the same 41 declarations. The last command imports the rebuilt `Close.Replay` module. The archived project README is historical and refers to working notes outside the ZIP. Appendix C and this file describe the current endpoints.

| Statement | Lean declaration | Source |
|---|---|---|
| Theorem 1.1 | `S66.Discard.AllN.universalCentered` | `AllN/Early.lean` |
| Theorem 1.2, each eligible order | `S66.Discard.AllN.finiteWeighted` | `AllN/Final.lean` |
| Theorem 1.3, optimal values and refutation | `Fibers.physical_values`, `Fibers.refutation` | `Close/Replay.lean` |
| Theorem 1.3, connectivity and clique number | `Fibers.structure_of_example` | [Structure.lean](06_proof_ledger/Structure.lean) |

The internal run rebuilt the project from the ZIP with a precompiled dependency cache. Lake reported local changes under the Windows directory junction. A separate comparison with the pinned Git revisions found no differences in 9,971 tracked Lean, TOML, manifest, and toolchain files after allowing for CRLF. See [the inventory](02_validation/dependencies.json). This comparison does not verify cached binaries. Lean checked the inequalities independently of the archived Certo computations.

## File integrity

The root attributes disable line-ending conversion even when Git is configured to use CRLF in a Windows working copy. Preserve the file bytes when extracting an archive. The edition manifest covers this directory excluding the manifest itself. From the repository root, run `python -B scripts/check_release.py` to check the repository manifest and all three checks above.
