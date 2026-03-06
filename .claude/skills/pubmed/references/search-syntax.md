# PubMed Search Syntax Guide

Complete reference for constructing effective PubMed queries.

---

## Field Tags

Field tags restrict searches to specific parts of the record.

### Core Fields

| Tag | Field | Description | Example |
|-----|-------|-------------|---------|
| `[ti]` | Title | Words in article title only | `CRISPR[ti]` |
| `[ab]` | Abstract | Words in abstract only | `mechanism[ab]` |
| `[tiab]` | Title/Abstract | Both title and abstract | `therapy[tiab]` |
| `[tw]` | Text Word | All text fields | `biomarker[tw]` |
| `[au]` | Author | Author name | `Smith J[au]` |
| `[1au]` | First Author | First listed author | `Zhang F[1au]` |
| `[lastau]` | Last Author | Senior/corresponding author | `Collins FS[lastau]` |

### Publication Fields

| Tag | Field | Description | Example |
|-----|-------|-------------|---------|
| `[ta]` | Journal | Journal title/abbreviation | `"Nature"[ta]` |
| `[dp]` | Date Published | Publication date | `2023[dp]` |
| `[epubdate]` | ePub Date | Electronic publication date | `2024/01[epubdate]` |
| `[pt]` | Publication Type | Article type | `Review[pt]` |
| `[la]` | Language | Article language | `english[la]` |
| `[pl]` | Place of Publication | Country/region | `united states[pl]` |

### Subject & Indexing

| Tag | Field | Description | Example |
|-----|-------|-------------|---------|
| `[mh]` | MeSH Terms | Medical Subject Headings | `Neoplasms[mh]` |
| `[majr]` | MeSH Major Topic | Main subject of article | `CRISPR-Cas Systems[majr]` |
| `[sh]` | Subheading | MeSH qualifiers | `therapy[sh]` |
| `[kw]` | Author Keywords | Keywords assigned by authors | `machine learning[kw]` |

### Identifiers

| Tag | Field | Description | Example |
|-----|-------|-------------|---------|
| `[pmid]` | PubMed ID | Unique PubMed identifier | `35649412[pmid]` |
| `[pmcid]` | PMC ID | PubMed Central identifier | `PMC9876543[pmcid]` |
| `[doi]` | DOI | Digital Object Identifier | `10.1038/s41586[doi]` |
| `[aid]` | Article ID | Any article identifier | `10.1038/s41586[aid]` |

### Affiliation & Grant

| Tag | Field | Description | Example |
|-----|-------|-------------|---------|
| `[ad]` | Affiliation | Author institution | `Harvard[ad]` |
| `[gr]` | Grant Number | Funding grant ID | `R01CA123456[gr]` |

---

## Boolean Operators

Combine terms with Boolean logic. **Use UPPERCASE**.

### AND (Intersection)

Both terms must appear:

```
CRISPR AND cancer
"gene therapy" AND "clinical trial"
immunotherapy[ti] AND melanoma[ti]
```

### OR (Union)

Either term can appear:

```
tumor OR tumour
(cancer OR carcinoma OR neoplasm)
"heart attack" OR "myocardial infarction"
```

### NOT (Exclusion)

Exclude records containing term:

```
cancer NOT lung
immunotherapy NOT review[pt]
diabetes NOT (type 1 OR juvenile)
```

### Combining Operators

Use parentheses to control precedence:

```
(CRISPR OR "gene editing") AND (cancer OR tumor)
(diabetes AND treatment) NOT (review[pt] OR meta-analysis[pt])
("machine learning" OR "deep learning") AND (diagnosis[ti] OR diagnostic[ti])
```

---

## Date Searching

### Specific Years

```
2023[dp]           - Published in 2023
2020:2024[dp]      - Published 2020-2024
2023/06[dp]        - Published June 2023
2023/06/15[dp]     - Published June 15, 2023
```

### Date Ranges

```
2020/01/01:2024/12/31[dp]    - Specific date range
"2023/01/01"[dp]:"2023/12/31"[dp]   - Alternative format
```

### Relative Dates

```
"last 1 year"[dp]      - Past year
"last 5 years"[dp]     - Past 5 years
"last 6 months"[dp]    - Past 6 months
```

### ePub vs Print Date

```
2024[epubdate]         - Electronic publication in 2024
2024[ppdat]            - Print publication in 2024
```

---

## Publication Types

Common publication type filters:

| Filter | Includes |
|--------|----------|
| `Review[pt]` | Review articles |
| `Clinical Trial[pt]` | Clinical trials |
| `Randomized Controlled Trial[pt]` | RCTs only |
| `Meta-Analysis[pt]` | Meta-analyses |
| `Systematic Review[pt]` | Systematic reviews |
| `Case Reports[pt]` | Case reports |
| `Editorial[pt]` | Editorials |
| `Letter[pt]` | Letters to editor |
| `Comment[pt]` | Comments |

### Combining Publication Types

```
# Reviews OR Meta-analyses
(Review[pt] OR Meta-Analysis[pt])

# Clinical evidence only
(Clinical Trial[pt] OR Randomized Controlled Trial[pt])

# Primary research (exclude reviews)
NOT (Review[pt] OR Meta-Analysis[pt] OR Comment[pt])
```

---

## MeSH Terms

Medical Subject Headings provide standardized indexing.

### Basic MeSH Search

```
Neoplasms[mh]              - Cancer and related
Diabetes Mellitus[mh]      - All diabetes types
CRISPR-Cas Systems[mh]     - CRISPR technology
```

### MeSH Explosion

By default, MeSH searches include narrower terms (explosion):

```
Neoplasms[mh]              - Includes all cancer subtypes
Neoplasms[mh:noexp]        - Only exact term, no subtypes
```

### MeSH Subheadings

Qualify MeSH terms with aspects:

```
Neoplasms/therapy[mh]      - Cancer treatment
Neoplasms/genetics[mh]     - Cancer genetics
Diabetes Mellitus/diagnosis[mh]  - Diabetes diagnosis
```

Common subheadings:
- `/therapy` - Treatment
- `/diagnosis` - Diagnostic methods
- `/genetics` - Genetic aspects
- `/drug therapy` - Drug treatment
- `/surgery` - Surgical treatment
- `/epidemiology` - Epidemiology
- `/prevention & control` - Prevention
- `/adverse effects` - Side effects

### MeSH Major Topic

When the MeSH term is the main focus:

```
CRISPR-Cas Systems[majr]   - CRISPR is main subject
```

---

## Author Searching

### Name Formats

```
Smith J[au]                - J Smith (any first name starting with J)
Smith John[au]             - John Smith specifically
Smith JA[au]               - J A Smith (with middle initial)
"Smith, John A"[au]        - Full name format
```

### Author Position

```
Smith J[1au]               - Smith as first author
Smith J[lastau]            - Smith as last/senior author
Smith J[au] AND Jones K[au] - Both authors on paper
```

### ORCID Search

```
0000-0002-1825-0097[auid]  - Search by ORCID
```

---

## Phrase Searching

Use quotes for exact phrases:

```
"gene therapy"             - Exact phrase
"machine learning"         - Exact phrase
"breast cancer screening"  - Exact phrase
```

Without quotes, words can appear separately:
```
gene therapy               - gene AND therapy anywhere
```

---

## Wildcards

### Truncation (*)

Match any ending:

```
therap*                    - therapy, therapies, therapeutic, etc.
immun*                     - immune, immunity, immunology, etc.
cardio*                    - cardiovascular, cardiology, etc.
```

**Note**: Minimum 4 characters before asterisk.

---

## Filters

### Common Filters

```
# Language
english[la]
spanish[la]

# Species
humans[mh]
animals[mh]
mice[mh]

# Age groups
infant[mh]
child[mh]
adult[mh]
aged[mh]

# Sex
female[mh]
male[mh]

# Free full text
free full text[sb]
loattrfull text[sb]
```

### Availability Filters

```
free full text[sb]         - Free full text available
loattrfull text[sb]        - Full text linkout available
pubmed pmc local[sb]       - Available in PMC
```

---

## Example Queries

### Comprehensive Topic Search

```
(CRISPR[tiab] OR "gene editing"[tiab] OR "genome editing"[tiab])
AND (cancer[tiab] OR tumor[tiab] OR neoplasm[tiab])
AND 2020:2024[dp]
AND english[la]
```

### Author's Recent Reviews

```
"Collins FS"[au]
AND Review[pt]
AND "last 5 years"[dp]
```

### Clinical Trials in Specific Journal

```
"New England Journal of Medicine"[ta]
AND Clinical Trial[pt]
AND immunotherapy[tiab]
AND 2023[dp]
```

### MeSH-Focused with Subheading

```
"Diabetes Mellitus, Type 2/drug therapy"[mh]
AND "GLP-1"[tiab]
AND Randomized Controlled Trial[pt]
```

### Exclude Reviews, Get Primary Research

```
(artificial intelligence[tiab] OR machine learning[tiab])
AND diagnosis[tiab]
AND radiology[tiab]
NOT (Review[pt] OR Meta-Analysis[pt] OR Comment[pt] OR Editorial[pt])
```

### Affiliation-Based Search

```
"Johns Hopkins"[ad]
AND cancer[tiab]
AND 2024[dp]
AND "first author"[1au]
```

---

## Tips for Better Searches

1. **Start broad, then narrow**: Begin with key concepts, add filters as needed
2. **Use MeSH + keywords**: Combine controlled vocabulary with free text
3. **Check synonyms**: Use OR for alternative terms (tumor/tumour)
4. **Field tags matter**: `[ti]` is more specific than `[tiab]`
5. **Test incrementally**: Build complex queries step by step
6. **Note result counts**: Adjust strategy based on too many/few results
