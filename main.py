# emacs: -*- mode: python; py-indent-offset: 4; indent-tabs-mode: nil -*-
# vi: set ft=python sts=4 ts=4 sw=4 et:
#
# Copyright 2023 The Axon Lab <theaxonlab@gmail.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# We support and encourage derived works from this project, please read
# about our expectations at
#
#     https://www.nipreps.org/community/licensing/
"""Mkdocs macros."""
import datetime
import os
from functools import lru_cache
from pathlib import Path
from urllib.request import urlopen


@lru_cache(maxsize=None)
def _download(url):
    try:
        with urlopen(url, timeout=30) as response:
            return response.read().decode("utf-8")
    except OSError as error:
        raise RuntimeError(f"Cannot read the code at {url} ({error})") from error


def define_env(env):
    """
    This is the hook for the functions (new form)
    """

    @env.macro
    def now(fmt="%Y-%m-%d %H:%M"):
        "Print date and time at the moment."
        return datetime.datetime.now().strftime(fmt)

    @env.macro
    def code(path):
        """
        Return the text of a file of the code repository.

        Repository and version are set in ``study-settings.yml``. To preview
        code that is not published yet, set the environment variable
        ``HCPH_CODE`` to a local clone.
        """
        if local := os.getenv("HCPH_CODE"):
            text = (Path(local) / path).read_text(encoding="utf-8")
        else:
            settings = env.variables["settings"]["code"]
            text = _download(
                "https://raw.githubusercontent.com/"
                f"{settings['repository']}/{settings['version']}/{path}"
            )
        return text.removesuffix("\n")

    @env.macro
    def code_url(path):
        """Return the address of a file of the code repository, at the same version."""
        settings = env.variables["settings"]["code"]
        return f"https://github.com/{settings['repository']}/blob/{settings['version']}/{path}"
