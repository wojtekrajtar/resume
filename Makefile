# Build targets for the resume site. Run `make help` for a list.

SPHINXBUILD ?= sphinx-build
SPHINXOPTS  ?= -W --keep-going
SOURCEDIR    = docs
BUILDDIR     = _build
PDFNAME      = Wojciech-Rajtar-CV.pdf

.PHONY: help html pdf site linkcheck lint vale mdlint live clean

help:
	@echo "make html       Build the HTML site into $(BUILDDIR)/html"
	@echo "make pdf        Build the resume PDF into $(BUILDDIR)/pdf/$(PDFNAME)"
	@echo "make site       Build HTML and PDF, and copy the PDF into the site"
	@echo "make linkcheck  Check external links"
	@echo "make lint       Run Vale and markdownlint"
	@echo "make live       Serve the site locally with live reload"
	@echo "make clean      Remove build output"

html:
	$(SPHINXBUILD) -b dirhtml $(SPHINXOPTS) $(SOURCEDIR) $(BUILDDIR)/html

pdf:
	$(SPHINXBUILD) -b singlehtml -t pdf $(SPHINXOPTS) $(SOURCEDIR) $(BUILDDIR)/pdf-html
	python tools/build_pdf.py $(BUILDDIR)/pdf-html/resume.html $(BUILDDIR)/pdf/$(PDFNAME)

site: html pdf
	mkdir -p $(BUILDDIR)/html/_static
	cp $(BUILDDIR)/pdf/$(PDFNAME) $(BUILDDIR)/html/_static/$(PDFNAME)

linkcheck:
	$(SPHINXBUILD) -b linkcheck $(SOURCEDIR) $(BUILDDIR)/linkcheck

lint: vale mdlint

vale:
	vale sync
	vale docs README.md AGENTS.md

mdlint:
	npx --yes markdownlint-cli2

live:
	sphinx-autobuild $(SOURCEDIR) $(BUILDDIR)/live

clean:
	rm -rf $(BUILDDIR)
