# Developer Technical Debt Heatmap

<div align="center">

[![Python Version](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Stars](https://img.shields.io/github/stars/dev-org/dev-tech-debt-map?style=social)](https://github.com/dev-org/dev-tech-debt-map)
[![PyPI version](https://badge.fury.io/py/dev-tech-debt-map.svg)](https://badge.fury.io/py/dev-tech-debt-map)

</div>

## Overview

**Developer Technical Debt Heatmap** (`dev-tech-debt-map`) is a command-line interface (CLI) tool designed to quantify and visualize technical debt within Python repositories. By analyzing commit history, code churn, and common code smell patterns, it generates interactive risk heatmaps that help Engineering Managers and Lead Developers identify unstable code areas and prioritize refactoring efforts effectively.

## Features

*   **Automated Churn Analysis**: Computes file modification frequencies over time to pinpoint unstable modules.
*   **Code Smell Detection**: Scans for duplicated logic, excessive method lengths, and other anti-patterns indicative of debt.
*   **Unified Risk Scoring**: Combines churn metrics and smell data into a single, actionable risk score per file.
*   **Visual Heatmaps**: Generates graphical representations of debt distribution across your codebase structure.
*   **Stakeholder Reporting**: Exports findings into professional PDF and Markdown formats for reviews and documentation.
*   **Git-Aware**: Deep integration with Git history to provide historical context for code instability.
*   **CLI Based**: Fast, scriptable, and integrates seamlessly into CI/CD pipelines or local workflows.

## Installation

The tool is distributed via PyPI. Ensure you are running Python 3.9 or higher.

```bash
pip install dev-tech-debt-map
```

If you wish to install the latest development version directly from the source:

```bash
pip install git+https://github.com/dev-org/dev-tech-debt-map.git
```

## Quick Start

Run a basic analysis on your current directory and generate a default heatmap.

```bash
# Initialize a new analysis report
dev-tech-debt-map heatmap --path ./my-project

# Output generated in the current directory:
# ├── risk_heatmap.png
# └── analysis_report.md
```

## Usage

The CLI offers various subcommands to customize the analysis and output.

### Basic Analysis
Scan a repository for technical debt and output a risk score to the console.

```bash
dev-tech-debt-map analyze ./repo-path --output json
```

### Generating Visuals
Create a visual heatmap based on the last 6 months of history.

```bash
dev-tech-debt-map heatmap ./repo-path --timeframe 180 --output-dir ./reports
```

### Exporting Reports
Generate a Markdown report for documentation and a PDF for stakeholders.

```bash
# Generate Markdown
dev-tech-debt-map report ./repo-path --format markdown --output report.md

# Generate PDF
dev-tech-debt-map report ./repo-path --format pdf --output