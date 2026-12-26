# MatriTrace

### Machine Learning for Tissue Compartment Inference and Cellular Target Prioritization from Experimental Protein Signatures

![Python](https://img.shields.io/badge/Python-3.12-blue)
![CatBoost](https://img.shields.io/badge/ML-CatBoost-orange)
![Accuracy](https://img.shields.io/badge/Unseen_Accuracy-88.78%25-green)
![Bioinformatics](https://img.shields.io/badge/Field-Computational_Biology-purple)

## Overview

MatriTrace is a computational biology project investigating whether experimentally measured protein combinations can reveal underlying biological organization and support targeted biological investigations.

Identifying disease-associated cellular populations often requires extensive experimental screening, specialized equipment, significant resources and multiple validation experiments.

Machine learning offers an opportunity to extract additional biological information from existing molecular measurements, potentially narrowing the experimental search space and prioritizing relevant cellular populations for further investigation.

The current implementation achieves **88.78% tissue compartment classification accuracy across held-out kidney tissue regions**, using 21 experimentally measured protein channels without manual feature engineering or spatial coordinates.

## Research Motivation

Different cellular populations produce, consume and modify distinct combinations of proteins and extracellular molecules. Consequently, experimentally measured molecular signatures contain information about cellular composition and tissue organization.

By learning relationships between molecular measurements and experimentally characterized biological populations, machine learning could potentially help researchers:

- Identify candidate cellular populations associated with molecular abnormalities.
- Estimate relative cellular abundance within heterogeneous tissue samples.
- Prioritize cellular populations for targeted experimental validation.
- Identify tissue compartments requiring further investigation.
- Reduce unnecessary experimental screening.
- Support therapeutic target identification and drug discovery.

The objective is to complement experimental biology with computational inference, allowing researchers to conduct more focused and informative experiments.

## Conceptual Example

Consider a tissue sample analyzed using mass spectrometry.

The experiment identifies changes in hundreds of proteins, including collagen-associated proteins, inflammatory markers and vascular proteins.

Rather than investigating every possible cellular population independently, a suitably trained machine learning model could estimate which populations are most likely associated with the measured molecular profile.

| Molecular signature | Candidate cellular population |
|---|---|
| CD68, CD163, C1QC | Macrophage-associated populations |
| CD31, VWF | Endothelial populations |
| COL1A1, POSTN, ACTA2 | Fibroblasts and myofibroblasts |
| EpCAM, epithelial keratins | Epithelial populations |
| CD3, CD8 | T-cell populations |
| GFAP, ALDH1L1 | Astrocyte-associated populations |

These associations are illustrative and context-dependent. They are not definitive cellular identification rules.

Researchers could subsequently perform targeted immunostaining, flow cytometry, single-cell sequencing or functional assays to verify the computational predictions.

```mermaid
flowchart TD
    A[Biological Sample] --> B[Experimental Molecular Profiling]
    B --> C[Machine Learning Model]
    C --> D[Predicted Biological Populations]
    C --> E[Predicted Tissue Compartments]
    D --> F[Candidate Target Prioritization]
    E --> F
    F --> G[Focused Experimental Validation]
```

The current MatriTrace implementation demonstrates the tissue compartment classification component. Cellular abundance estimation and cellular target identification represent potential future extensions.

## Potential Research Applications

### 1. Cellular Deconvolution

Biological samples frequently contain heterogeneous mixtures of cellular populations.

A model trained on paired molecular profiles and independently measured cellular composition could estimate the relative abundance of different populations from molecular measurements.

For example, a future model could produce an output such as:

| Cellular population | Estimated abundance |
|---|---:|
| Fibroblasts | 45% |
| Epithelial cells | 25% |
| Macrophages | 15% |
| Endothelial cells | 10% |
| Other populations | 5% |

*Illustrative prediction, not an experimental result from the current implementation.*

Such predictions could help researchers prioritize cellular populations for targeted investigation without initially performing extensive cellular characterization on every sample.

### 2. Fibrosis Research

Fibrosis involves excessive extracellular matrix accumulation and abnormal tissue remodeling.

Molecular measurements involving collagen, fibronectin, periostin and matrix-remodeling proteins could potentially reveal signatures associated with fibrogenic cellular populations.

Depending on the affected organ, researchers could prioritize investigations involving:

- Activated fibroblasts.
- Myofibroblasts.
- Hepatic stellate cells.
- Inflammatory macrophages.
- Other matrix-remodeling populations.

This could support investigation of the cellular sources of pathological extracellular matrix accumulation and the identification of candidate therapeutic targets.

### 3. Cancer and Tumor Microenvironment Analysis

Tumors contain heterogeneous populations of malignant cells, immune cells, fibroblasts and endothelial cells.

Protein-based machine learning models could potentially characterize components of the tumor microenvironment.

| Molecular signature | Candidate investigation |
|---|---|
| FAP, POSTN, collagen-associated proteins | Cancer-associated fibroblasts |
| CD68, CD163, C1QC | Tumor-associated macrophages |
| CD31, VWF | Tumor-associated vascular populations |
| CD3, CD8 | T-cell infiltration |
| Immune checkpoint-associated proteins | Immunoregulatory cellular states |

These predictions could help prioritize experiments investigating tumor-supporting cellular populations, immune suppression, angiogenesis and treatment resistance.

### 4. Aging and Tissue Degeneration

Age-associated tissue deterioration involves changes in cellular composition, inflammatory activity, extracellular matrix organization and molecular maintenance processes.

Machine learning models trained on experimentally characterized aging tissues could potentially associate molecular abnormalities with relevant cellular populations or tissue states.

| Molecular observation | Candidate investigation |
|---|---|
| Altered collagen and elastin composition | Fibroblast-associated remodeling |
| Increased inflammatory proteins | Inflammatory immune populations |
| Altered mitochondrial proteins | Cellular metabolic dysfunction |
| Changes in basement membrane proteins | Epithelial and endothelial integrity |
| Senescence-associated secretory proteins | Potential senescent cellular populations |

This could support targeted investigations into age-associated tissue dysfunction and potential regenerative interventions.

### 5. Kidney Disease

The kidney contains multiple functional compartments, each possessing characteristic molecular compositions and cellular populations.

Protein signatures could potentially guide investigations involving:

- Glomerular structures and podocytes.
- Tubular epithelial populations.
- Endothelial and vascular populations.
- Mesangial cells.
- Interstitial fibroblasts.
- Infiltrating immune populations.

For example, abnormal basement membrane-associated protein signatures could prioritize investigations of glomerular structures, while elevated matrix-remodeling signatures could guide investigations of interstitial fibrosis.

The current MatriTrace implementation uses diabetic kidney disease tissue data to investigate protein-based tissue compartment classification.

### 6. Neurodegenerative Disease

Molecular measurements from nervous tissue could potentially reveal signatures associated with neuronal and supporting cellular populations.

| Molecular signature | Candidate investigation |
|---|---|
| GFAP, ALDH1L1 | Astrocytes |
| IBA1, TMEM119 | Microglia |
| MBP, PLP1 | Myelin-associated structures |
| Synaptophysin, SNAP25 | Neuronal and synaptic structures |

Such predictions could guide investigations into neuroinflammation, myelin deterioration, neuronal dysfunction and changes in supporting cellular populations.

### 7. Drug Discovery and Therapeutic Screening

Molecular measurements collected before and after compound exposure could potentially reveal changes in disease-associated cellular signatures.

For example, an antifibrotic compound could be investigated by measuring changes in:

- Fibrogenic cellular signatures.
- Extracellular matrix-associated proteins.
- Inflammatory signatures.
- Epithelial and endothelial markers.

Computational predictions could help prioritize subsequent experiments assessing whether the compound affects the intended biological populations.

This could support compound screening, mechanism-of-action investigations and therapeutic target prioritization.

### 8. Regenerative Medicine and Tissue Engineering

Engineered tissues require appropriate cellular composition and molecular organization.

Machine learning models could potentially compare molecular signatures from engineered tissues against experimentally characterized reference tissues.

| Molecular observation | Candidate investigation |
|---|---|
| Weak vascular signatures | Endothelial differentiation |
| Abnormal extracellular matrix composition | Matrix-producing populations |
| Insufficient epithelial signatures | Epithelial maturation |
| Elevated inflammatory signatures | Immune compatibility |
| Altered metabolic proteins | Cellular maturation and viability |

This could provide additional computational support for evaluating engineered tissue composition and identifying populations requiring further investigation.

## Reducing the Experimental Search Space

Consider a hypothetical biological investigation involving 20 candidate cellular populations and 10 candidate compounds.

An exhaustive screening strategy would involve 200 possible population-compound combinations.

If a validated computational model prioritizes three cellular populations, the initial targeted investigation would involve 30 combinations.

| Screening strategy | Candidate combinations |
|---|---:|
| Exhaustive screening | 200 |
| AI-prioritized screening | 30 |
| Potential search-space reduction | 85% |

This is an illustrative calculation rather than a measured experimental cost reduction.

Actual savings would depend on predictive reliability, experimental design, validation requirements and the consequences of overlooking relevant cellular populations.

## Experimental Measurement Technologies

The broader computational approach could be investigated using multiple experimental measurement technologies.

| Technology | Experimental measurements | Potential prediction targets |
|---|---|---|
| Mass spectrometry | Protein abundance | Cellular composition and tissue states |
| Multiplexed protein imaging | Spatial protein expression | Tissue compartments and cellular identities |
| RNA sequencing | Gene expression | Cellular populations and transcriptional states |
| Metabolomics | Metabolite abundance | Metabolic phenotypes |
| Lipidomics | Lipid composition | Cellular and metabolic states |
| Phosphoproteomics | Protein phosphorylation | Signaling-associated states |
| Multi-omics | Integrated molecular measurements | Complex biological phenotypes |

Each application requires suitable paired training data and independent validation. Models trained using one measurement technology cannot be assumed to generalize directly to another.

## Current Implementation

The present implementation investigates whether experimentally measured protein combinations can predict existing spatial tissue compartment annotations in diabetic kidney disease tissue.

### Dataset

**Original study:** Discovery and Generalization of Tissue Structures from Spatial Omics Data.

**Dataset:** DKD_kidney.zip

**Source:** https://zenodo.org/records/12682727

| Dataset property | Value |
|---|---:|
| Experimental observations | 137,654 |
| Protein channels | 21 |
| Tissue regions | 17 |
| SCGP annotation classes | 8 |
| Development observations | 108,426 |
| Held-out observations | 29,228 |
| Missing values | 0 |
| Manual feature engineering | None |

### Experimental Protein Inputs

All 21 original protein measurements are supplied directly to the classifier.

```text
C1QC
CD107a
CD11b
CD141
CD183
CD196
CD227
CD25
CD31
CD45
CD68
CollagenIV
EpCAM
Nestin
Perlecan
RORgammaT
SPP1
TFAM
VWF
aSMA
bCatenin1
```

The model does not receive spatial coordinates, manually engineered features or predefined biological interaction rules.

### Prediction Target

The prediction target consists of the original SCGP tissue compartment annotations provided with the dataset.

The current implementation predicts these existing annotations rather than independently verified cellular identities or population abundances.

## Machine Learning Methodology

CatBoost is used to learn nonlinear relationships between the original protein measurements and tissue compartment annotations.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | CatBoost Classifier |
| Iterations | 400 |
| Tree depth | 7 |
| Learning rate | 0.05 |
| L2 leaf regularization | 3.0 |
| Random seed | 42 |
| CPU threads | 4 |
| Manual feature engineering | None |

### Validation Strategy

Three validation approaches are used to assess predictive performance and regional generalization.

**Random-split validation**

An 80:20 random split within the development regions evaluates classification performance on randomly selected observations.

**Grouped cross-validation**

Three-fold GroupKFold validation prevents tissue-region overlap between training and validation subsets.

**Held-out region validation**

Four tissue regions containing 29,228 observations are excluded from final model fitting and used for regional performance evaluation.

```mermaid
flowchart TD
    A[137654 Experimental Observations] --> B[13 Development Regions]
    A --> C[4 Held-out Regions]
    B --> D[Random Split Validation]
    B --> E[Grouped Cross Validation]
    B --> F[CatBoost Training]
    F --> G[Held-out Region Predictions]
    C --> G
    G --> H[Performance Evaluation]
```

## Experimental Results

### Overall Performance

| Metric | Result |
|---|---:|
| Random-split accuracy | 90.28% |
| Grouped cross-validation accuracy | 88.71% |
| Held-out region accuracy | **88.78%** |
| Random-split macro F1 | 68.55% |
| Grouped cross-validation macro F1 | 66.53% |
| Held-out region macro F1 | 51.38% |
| Cross-validation variability | 3.01 percentage points |
| Generalization gap | 1.49 percentage points |
| Correct held-out predictions | 25,950 / 29,228 |

### Cross-Validation Results

| Fold | Accuracy | Macro F1 |
|---|---:|---:|
| Fold 1 | 91.45% | 72.70% |
| Fold 2 | 85.49% | 56.63% |
| Fold 3 | 89.20% | 70.26% |

### Regional Generalization

| Held-out tissue region | Accuracy |
|---|---:|
| DKD_kidney_000 | 92.50% |
| DKD_kidney_001 | 84.09% |
| DKD_kidney_005 | 91.63% |
| DKD_kidney_015 | 87.73% |

All four held-out regions achieved overall classification accuracy above 84%.

### Performance Visualization

![MatriTrace Experimental Results](results.png)

## Interpretation

The results demonstrate that experimentally measured protein combinations contain substantial predictive information about existing tissue compartment annotations.

The relatively small overall accuracy gap between random-split and held-out region validation indicates that the learned molecular relationships retain predictive value across the evaluated tissue regions.

However, the lower held-out macro F1 score indicates substantially weaker minority-class recognition.

The current implementation establishes a computational proof of concept for protein-based tissue compartment inference and provides a foundation for future cellular deconvolution and biological target prioritization studies.

## Future Extensions

Potential extensions of MatriTrace include:

- Cellular abundance estimation using independently measured cellular composition.
- Identification of disease-associated cellular populations.
- Integration of mass spectrometry-derived protein profiles.
- Molecular characterization of tissue remodeling.
- Prediction of treatment-associated cellular changes.
- Integration with single-cell and spatial omics datasets.
- Improved rare-population recognition.
- Independent patient-level and cross-platform validation.
- Prospective evaluation of experimental workload reduction.

## Installation

### Requirements

- Python 3.12
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- CatBoost

Install dependencies:

```bash
pip install -r requirements.txt
```

Download `DKD_kidney.zip` from the original Zenodo repository and place it alongside `train.py`.

## Usage

```bash
python train.py
```

The program automatically loads the original experimental dataset, trains the CatBoost classifier, performs validation, reports regional generalization and displays the final performance graph.

No GPU is required.

## Repository Structure

```text
MatriTrace/
├── README.md
├── train.py
├── requirements.txt
├── results.png
└── .gitignore
```

## Limitations

- The current implementation predicts SCGP tissue compartment annotations rather than independently verified cellular populations.
- Class 5 is absent from the development dataset and cannot be learned by the classifier.
- Minority-class recognition remains limited.
- Validation is region-based rather than independently confirmed patient-based validation.
- Held-out regions were previously evaluated during exploratory experiments.
- SCGP annotations may depend on the original protein measurements.
- Molecular signatures can reflect cellular abundance, cellular activity, extracellular accumulation or combinations of these factors.
- Cross-platform generalization to mass spectrometry remains untested.
- Predictive associations do not establish causal biological mechanisms.
- Proposed reductions in experimental workload require prospective validation.

## Research Areas

- Computational Biology
- Bioinformatics
- Spatial Proteomics
- Cellular Deconvolution
- Machine Learning
- Molecular Phenotyping
- Systems Biology
- Drug Discovery
- Cancer Biology
- Regenerative Medicine
- Tissue Engineering

## Acknowledgements

The original experimental dataset and SCGP annotations belong to their respective researchers.

MatriTrace is an independent computational analysis of publicly available experimental data.

## Disclaimer

MatriTrace is a computational research proof of concept intended for research and educational purposes. It is not a clinically validated diagnostic or therapeutic decision-making system.
