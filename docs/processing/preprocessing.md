## Executing *fMRIPrep* (on *Curnagl*)

### Preparations

- [ ] Prepare a *FreeSurfer* license file, for example at `$HOME/.freesurfer.txt`:

    ``` text
{% filter indent(width=4) %}
{{ secrets.licenses.freesurfer | default('<REDACTED:: Visit https://surfer.nmr.mgh.harvard.edu/fswiki/License for more information>') }}
{% endfilter %}
    ```

- [ ] Ensure the dataset is up-to-date:
    ``` bash
    cd $WORK/data/hcph-dataset
    micromamba run -n datamgt datalad update --how ff-only
    ```
- [ ] Checkout the correct tag corresponding to the intended processing:
    ``` bash
    micromamba run -n datamgt git checkout fmriprep-reliability-1.1
    ```

### Executing anatomical workflow first with `--anat-only`

!!! warning "Compute nodes DO NOT have access to the NAS"

    Therefore, make sure data have been installed and fetched onto the `{{ secrets.data.curnagl_workdir | default('<workdir>')}}/data/hcph-dataset/` directory.

- [ ] Create a SLURM *sbatch* file, for example at `$HOME/fmriprep-anatonly.sbatch`:

    ``` bash
{% filter indent(width=4) %}
{% include 'fmriprep/fmriprep-anatonly.sbatch' %}
{% endfilter %}
    ```

- [ ] Submit the anatomical workflow:
    ``` bash
    sbatch fmriprep-anatonly.sbatch
    ```

### Executing functional workflow

- [ ] Create a SLURM *sbatch* file, for example at `$HOME/fmriprep.sbatch`:

    ``` bash
{% filter indent(width=4) %}
{% include 'fmriprep/fmriprep.sbatch' %}
{% endfilter %}
    ```

- [ ] Submit the functional workflow:
    ``` bash
    sbatch fmriprep.sbatch
    ```

??? abstract "If running all sessions in a single job is too heavy, you can follow the following steps to run *fMRIPrep* on each session in parallel"

    - [ ] To avoid conflicts when multiple *fMRIPrep* instances write to the same file simultaneously, we recommend pre-downloading the template with TemplateFlow.

        - [ ] If not yet installed, install *TemplateFlow* using *PyPi*
            ``` bash
            pip install templateflow
            ```
        - [ ] Use the *TemplateFlow* Python client to download the template, which is saved by default to `$HOME/.cache/templateflow`. In the SLURM *sbatch* file, we will mount that path into the container. To download the template, open a Python session by typing `python` and then run the following commands:
            ``` python
            from templateflow import api as tflow
            tflow.get('MNI152NLin6Asym', desc=None, resolution=1, suffix='T1w', extension='nii.gz')
            ```

    - [ ] Once the anatomical workflow ran successfully, submit a *job array* with one scanning session each with the `--bids-filter-file` argument selecting the corresponding session, and point the `--fs-subjects-dir` argument to the folder where *FreeSurfer* results were stored.
   
    ``` bash title="Bash script to submit a job array with one scanning session each"
    {% filter indent(width=4) %}
    {% include 'fmriprep/submit-fmriprep.sh' %}
    {% endfilter %}
    ```

    ``` bash title="Sbatch to submit a single session (corresponding to ss-fmriprep.sh in the script above)"
    {% filter indent(width=4) %}
    {{ code("fmriprep/ss-fmriprep.sh") }}
    {% endfilter %}
    ```


### How to proceed if some *fMRIPrep* derivatives are missing

If some derivatives are missing, it is a sign that *fMRIPrep* encountered an error.

- [ ] Check the "Errors" section of the visual report.
- [ ] Check the `log/` folder corresponding to the *fMRIPrep* run, carefully ensuring no errors were missed out on the reports.
- [ ] Search for associated keywords in the [issues on *fMRIPrep*'s GitHub repository](https://github.com/nipreps/fmriprep/issues) if the solution remains unclear after the first assessment; it is likely someone else experienced the same problem before you and reported it.
    The solution might be documented in the issue.
    Don't forget to check closed issues!
- [ ] Search for the issue on [NeuroStars](https://neurostars.org/), if the solution remains unclear.
- [ ] If the solution remains elusive, open an issue in *fMRIPrep*'s GitHub repository to report the problem.
    Your description of the problem needs to be as complete and detailed as possible to help the maintainers identify the problem efficiently.
- [ ] Re-run *fMRIPrep* on that particular subject and session after implementing a solution.

!!! danger "If the error remains despite all efforts, the session MAY be excluded"

## Visualizing *fMRIPrep*'s individual reports

### Anatomical preprocessing assessment

- [ ] Open the *fMRIPrep* anatomical report on a Web Browser.
- [ ] Assess the "Summary" section and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#summary).
- [ ] Assess the "Anatomical conformation" section and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#anatomical-conformation).
- [ ] Assess the mosaic showing the calculated brain mask and brain tissue segmentation, and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#brain-mask-and-brain-tissue-segmentation-of-the-t1w).
- [ ] Visualize the spatial normalization flickering mosaic, and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#spatial-normalization-of-the-anatomical-t1w-reference).
    Flickering between the subject and the template space is active while your mouse pointer hovers the mosaic area.
- [ ] Assess the surface reconstruction mosaic, and apply the [exclusion criteria](qaqc-criteria-preprocessed.md#surface-reconstruction).
- [ ] Visualize the first section entitled *Summary* and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#summary).

### Assessment of fMRI Preprocessing

- [ ] Open each *fMRIPrep* functional report on a Web Browser.
- [ ] Go through the section of each fMRI run and proceed as follows:

    ??? important "IMPORTANT — QCT and BHT are assessed first as proxies for the RSfMRI run's quality."

        We employ the QCT (mainly) and the BHT as proxies for the quality of the RSfMRI run.
        Screening the reports in the prescribed order (QCT — BHT — RSfMRI) helps identify issues in the QCT and BHT that may anticipate problems in the RSfMRI.

    - [ ] Assess the textual summary and apply the corresponding [QA/QC criteria](qaqc-criteria-preprocessed.md#textual-summary).
    - [ ] Visualize the T<sub>2</sub><sup>☆</sup> map mosaic, and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#t2-map).
    - [ ] Check the T<sub>2</sub><sup>☆</sup> gray-matter intensity histogram, and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#t2-gray-matter-values).
    - [ ] Visualize the co-registration flickering mosaic, apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#alignment-of-functional-and-anatomical-mri-data).
        Flickering between T1w and BOLD images is active while hovering your mouse on the mosaic area.
    - [ ] Visualize the next mosaic displaying regions of interest (ROIs) used to estimate the nuisance regressors, and apply the [QA/QC criteria](qaqc-criteria-preprocessed.md#brain-mask-and-anatomicaltemporal-compcor-rois).
    - [ ] Visualize the carpet plot and nuisance signals panel,
        - [ ] Apply the [exclusion criteria](qaqc-criteria-preprocessed.md#bold-summary-1)
        - [ ] If you are visualizing the carpet plot corresponding to a RSfMRI run, apply [additional QA criteria](qaqc-criteria-preprocessed.md#qa-criteria-specifically-for-rsfmri).
    - [ ] Visualize the confound correlation heatmap and use it to [choose the regressors](qaqc-criteria-preprocessed.md#correlations-between-nuisance-regressors)
        you will include in the nuisance regression model.
    - [ ] Proceed as [indicated above](preprocessing.md#how-to-proceed-if-some-fmriprep-derivatives-are-missing) if errors are reported within the "Errors" section.
    - [ ] Continue with the next fMRI run section
