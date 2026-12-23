#!/bin/bash
heudiconv -s "001" -ss "pilot001" -b -l . -o /data/datasets/hcph/ \
          -f {{ secrets.data.code_clone_path | default('<code_clone_path>') }}/heudiconv/reproin.py \
          --files /data/datasets/hcph-pilot-sourcedata/\
                  sub-{{ secrets.ids.pacs_subject | default("01") }}/\
                  ses-{{ secrets.ids.pacs_session | default("18950702") }}/
