# HCPh Project: Standard Operating Procedures (SOPs)

The procedures of the Human Connectome PHantom (HCPh) study, published at https://www.axonlab.org/hcph-sops/.
Generated from https://github.com/nipreps/SOPs-Cookiecutter

This repository holds text and images only. The code of the study is in
[hcph-reliability-analysis](https://github.com/TheAxonLab/hcph-reliability-analysis). Until version 0.6.0 it was here, in `code/`.

How to *see* these documents:

```
git clone https://github.com/TheAxonLab/hcph-sops.git
cd hcph-sops
python -m pip install -r requirements-docs.txt
mkdocs serve
```

If everything's fine, you should see the documentation rendered at http://localhost:8000.

## Code shown in the pages

Pages show and link to files of the code repository with `{{ code("heudiconv/reproin.py") }}` and `{{ code_url("fmri/funconn.py") }}`.
They are read from GitHub when the site is built, at the version set in `study-settings.yml`. To show newer code, change the version there.

To preview code that is not published yet, point to a local clone: `HCPH_CODE=../hcph-reliability-analysis mkdocs serve`.

## Redacted values

Telephone numbers, names of computers and the like are replaced by blocks. The values live in a private repository. Whoever has access keeps one clone
of it per computer, **outside this folder**, and links to it. The pages built there show the values:

- To link it: `ln -s <folder of the private clone> secrets`. The address of the private repository is not written here on purpose.
- To be warned before a mistake: `git config core.hooksPath .maint/hooks`. A commit that would add a link to it then stops.
- To update the values: `git -C secrets pull`.

Git ignores the link, so that it never becomes part of this repository. **Do not add it as a submodule.**
