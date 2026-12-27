# Contributing to CPIP

Start with the [demo](README.md#run-the-interactive-demo) and [open issues](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues). A small reproducible example is useful even without a patch.

## Share an example

If you used CPIP in an analysis, a lesson or an independent project, [write a short field report](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues/new?template=field-report.md). Mention what you tried and what happened. A public example is optional. Do not attach confidential datasets. Please use the [bug report](https://github.com/shoryamittal/Content-Portfolio-Intelligence-Platform_CPIP_/issues/new?template=bug.md) for a reproducible error.

## Report a problem

Include the view, browser or Python version, relevant filters, exact steps, expected result and actual result. Use the bundled data or a minimal fictional example. Keep credentials and private records out of reports and screenshots.

## Send a change

1. Fork the repository, clone your fork and create a focused branch.
2. Follow the [Python setup](README.md#python-analytics-and-development). Run `python -m pytest -q` from the root. The server tests choose their own port.
3. For analytics changes, include a small fixture and the expected calculation. For dashboard changes, check search, comparison and the simulator with the sample catalogue and include before/after screenshots.
4. Open a pull request against `main`. Describe the user problem, link any issue and list the checks you ran. Mention any limitations.

For a first contribution, try documenting an unclear metric or reproducing a dashboard issue with a single title. Discuss changes to data formats in an issue before implementing them.

After editing the dashboard or catalogue, run `python scripts/build_demo.py` and include the refreshed `docs/CinePulse-Demo.html`. Open that file directly in a browser to check the offline version.
