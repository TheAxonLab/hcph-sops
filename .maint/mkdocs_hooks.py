"""Hooks of the website's build."""
from mkdocs.exceptions import Abort


def on_startup(command, dirty):
    """
    Refuse to publish the website from a computer.

    A computer may have the private values, through ``secrets``, and they would be
    published in place of the blocks. GitHub publishes the website after each
    change of the main branch, and does not have them.
    """
    if command == "gh-deploy":
        raise Abort(
            "Do not publish from here: private values could be in the pages. "
            "Merge into the main branch, and GitHub publishes the website."
        )
