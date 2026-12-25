.. _install:

============
Installation
============


.. note::

   *vsketch* heavily relies on `vpype <https://github.com/abey79/vpype>`__. Although *vpype* is automatically installed as a dependency when installing *vsketch*, it may be useful to review *vpype*'s `installation instructions <https://vpype.readthedocs.io/en/latest/install.html>`__ for additional details and troubleshooting.


Installing using pipx
=====================

.. highlight:: bash

The recommended way to install *vsketch* is using pipx as a stand-alone installation::

    $ pipx install vsketch


Running the examples
====================

Installing *vsketch* with pipx does *not* install the examples, and they must be downloaded separately. An archive from the latest version of the *vsketch* `repository <https://github.com/abey79/vsketch>`__ can be downloaded `here <https://github.com/abey79/vsketch/archive/refs/heads/master.zip>`__. After decompressing the archive, you can readily execute the examples::

  $ vsk run path/to/vsketch-master/examples/schotter


Installing plug-ins
===================

*vsketch* is compatible with *vpype*'s `plug-ins <https://vpype.readthedocs.io/en/latest/plugins.html>`__. To use plug-ins with *vsketch*, you must install them inside *vsketch* virtual environment. In pipx parlance, this is referred to as "injecting".

For example, run the following command to install `vpype-perspective <https://github.com/abey79/vpype-perspective>`__::

  $ pipx inject vsketch vpype-perspective

.. note::

   Installing plug-in this way is necessary even if you already have them installed with your current *vpype* installation. This is due to pipx maintaining isolated environments for each piece of software installed with it.


Installing from the repository
==============================

If you want to make modifications to *vsketch* itself (regardless of your intention to share them for upstream integration), you must clone the repository and install *vsketch* from source.

*vsketch* uses `uv <https://docs.astral.sh/uv/>`__ as project manager (see its `installation instructions <https://docs.astral.sh/uv/getting-started/installation/>`__). Once uv is installed, clone the repository and run *vsketch* from there::

  $ git clone https://github.com/abey79/vsketch
  $ cd vsketch
  $ uv run vsk run examples/quick_draw

uv automatically creates a virtual environment with everything needed, and downloads a suitable version of Python if required. See :ref:`contributing` for more information on the development environment.
