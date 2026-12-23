.PHONY: paper check profiles all
PYTHON ?= python3
all: check paper profiles
paper: output/pdf/families.pdf output/pdf/profiles.pdf output/pdf/elliptic.pdf

output/pdf/%.pdf: %.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs $<
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs $<
	cp tmp/pdfs/$*.pdf $@

check:
	mkdir -p tmp
	$(PYTHON) check.py >tmp/check.txt
	diff -u checks.txt tmp/check.txt
	$(PYTHON) elliptic/contact10.py >tmp/contact10.txt
	diff -u elliptic/contact10.txt tmp/contact10.txt
	$(PYTHON) elliptic/contact8.py >tmp/contact8.txt
	diff -u elliptic/contact8.txt tmp/contact8.txt

profiles:
	mkdir -p tmp
	$(PYTHON) profiles.py >tmp/profiles.txt
	diff -u profiles.txt tmp/profiles.txt
