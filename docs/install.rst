.. _install:

============
Installation
============


.. note::

   *vsketch* heavily relies on `vpype <https://github.com/abey79/vpype>`__. Although *vpype* is automatically installed as a dependency when installing *vsketch*, it may be useful to review *vpype*'s `installation instructions <https://vpype.readthedocs.io/en/latest/install.html>`__ for additional details and troubleshooting.


Installing using uv
===================

.. highlight:: bash

The recommended way to install *vsketch* is with `uv <https://docs.astral.sh/uv/>`__, which installs it in its own isolated environment and downloads a suitable version of Python by itself. Follow the `uv installation instructions <https://docs.astral.sh/uv/getting-started/installation/>`__, then run::

  $ uv tool install --python 3.13 vsketch

The recommended Python version is 3.13, as it is the latest version *vsketch* and all its dependencies are tested with. *vsketch* requires Python 3.12 or later. Newer versions than the recommended one may work, but some dependencies may not be readily available for them. This is why the commands on this page include ``--python 3.13``.

If the ``vsk`` command is not found afterwards, run ``uv tool update-shell`` and restart your terminal.

If you previously installed *vsketch* with pipx, uninstall it first::

  $ pipx uninstall vsketch


Running the examples
====================

Installing *vsketch* as described above does *not* install the examples, and they must be downloaded separately. An archive from the latest version of the *vsketch* `repository <https://github.com/abey79/vsketch>`__ can be downloaded `here <https://github.com/abey79/vsketch/archive/refs/heads/master.zip>`__. After decompressing the archive, you can readily execute the examples::

  $ vsk run path/to/vsketch-master/examples/schotter


Installing plug-ins
===================

*vsketch* is compatible with *vpype*'s `plug-ins <https://vpype.readthedocs.io/en/latest/plugins.html>`__. They must be installed together with *vsketch*, using the ``--with`` option. For example, run the following command to install `vpype-perspective <https://github.com/abey79/vpype-perspective>`__::

  $ uv tool install --python 3.13 vsketch --with vpype-perspective

Repeat the ``--with`` option for each plug-in. Always list all the plug-ins you need, as the ones which are not listed are removed.

.. note::

   Installing plug-ins this way is necessary even if you already have them installed with *vpype*, because uv maintains an isolated environment for each tool. This replaces the ``pipx inject`` command mentioned in the documentation of some plug-ins.


Installing from the repository
==============================

If you want to make modifications to *vsketch* itself (regardless of your intention to share them for upstream integration), you must clone the repository and install *vsketch* from source.

*vsketch* uses `uv <https://docs.astral.sh/uv/>`__ as project manager (see its `installation instructions <https://docs.astral.sh/uv/getting-started/installation/>`__). Once uv is installed, clone the repository and run *vsketch* from there::

  $ git clone https://github.com/abey79/vsketch
  $ cd vsketch
  $ uv run vsk run examples/quick_draw

uv automatically creates a virtual environment with everything needed, and downloads a suitable version of Python if required. See :ref:`contributing` for more information on the development environment.
