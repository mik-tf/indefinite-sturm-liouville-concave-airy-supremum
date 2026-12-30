PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := indefinite-sturm-liouville-concave-airy-supremum.pdf

.PHONY: all check figures pdf lean sums verify-sums clean

all: check figures pdf

check:
	@mkdir -p results
	OMP_NUM_THREADS=1 $(PYTHON) -B code/verify_airy_supremum.py > results/verify_airy_supremum.txt
	@tail -n 1 results/verify_airy_supremum.txt
	OMP_NUM_THREADS=1 $(PYTHON) -B code/verify_boundary_scan.py > results/boundary_scan.txt
	@tail -n 1 results/boundary_scan.txt

figures:
	OMP_NUM_THREADS=1 $(PYTHON) -B code/generate_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

# Needs elan. Fetches the Mathlib cache, then builds the project.
lean:
	cd lean && lake exe cache get && lake build

sums:
	find README.md paper.md $(PAPER_PDF) intro code figures lean/IndefiniteSLAiry lean/IndefiniteSLAiry.lean lean/Challenge.lean lean/AxiomsCheck.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json lean/README.md results PROVENANCE.md CITATION.cff LICENSE LICENSE-paper.md Makefile -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
