# PubMed Research Workflow Patterns

Detailed examples for common biomedical research scenarios.

---

## Workflow 1: Research Discovery

### Scenario

User wants to explore a new research topic and find key papers.

### Example Request

"Find recent research on CAR-T cell therapy for solid tumors"

### Step-by-Step Execution

**Step 1: Clarify scope**

Ask user:
- Specific cancer types of interest?
- Date range preferences?
- Review articles or primary research?

**Step 2: Build initial query**

```
query = "(CAR-T[tiab] OR chimeric antigen receptor[tiab])
         AND (solid tumor[tiab] OR solid tumour[tiab] OR solid cancer[tiab])
         AND 2022:2024[dp]"
```

**Step 3: Execute search**

```
search(query=query, max_results=50, sort="relevance")
```

**Step 4: Assess results**

| Result Count | Action |
|--------------|--------|
| >500 | Add filters: `AND Review[pt]` or specific cancer type |
| 50-500 | Good range, present top results |
| <20 | Broaden: remove date filter or use synonyms |

**Step 5: Present findings**

```markdown
## Research Discovery: CAR-T Therapy for Solid Tumors

Found **156 articles** (2022-2024)

### Top Relevant Articles

1. **Overcoming barriers to CAR-T cell therapy in solid tumors**
   - PMID: 38456123 | DOI: 10.1038/s41591-024-02789-x
   - Authors: Chen X, Zhang Y, et al.
   - Nature Medicine, 2024
   - *Cited 45 times* | Review Article

2. **CAR-T targeting mesothelin in pancreatic cancer: Phase I results**
   - PMID: 38234567 | DOI: 10.1200/JCO.23.01234
   - Authors: Smith J, Brown A, et al.
   - Journal of Clinical Oncology, 2024
   - *Clinical Trial*

[Continue for top 5-10...]

### Key Themes Identified
- Tumor microenvironment challenges
- Novel target antigens (mesothelin, HER2, GD2)
- Combination approaches with checkpoint inhibitors

### Suggested Next Steps
- View full text of article #1 for comprehensive overview
- Search for specific targets (e.g., "mesothelin CAR-T")
- Check related articles for #2 (clinical trial data)
```

---

## Workflow 2: Article Analysis

### Scenario

User has a specific article and wants detailed analysis.

### Example Request

"Analyze PMID 35649412 - what are the key findings?"

### Step-by-Step Execution

**Step 1: Fetch full metadata**

```
fetch(pmids=["35649412"], include_abstract=true, include_mesh=true)
```

**Step 2: Check full-text availability**

```
get_full_text(pmid="35649412")
```

**Step 3: Present analysis**

```markdown
## Article Analysis: PMID 35649412

### Bibliographic Information

| Field | Value |
|-------|-------|
| **Title** | CRISPR-based gene editing in CAR-T cells improves efficacy |
| **Authors** | Zhang F, Li Y, Wang X, Chen J (Harvard Medical School) |
| **Journal** | Nature Medicine, 2023;29(4):567-579 |
| **DOI** | [10.1038/s41591-023-12345-6](https://doi.org/10.1038/s41591-023-12345-6) |
| **PMC ID** | PMC9876543 (Full text available) |

### Abstract Summary

[Present structured summary of abstract]

**Objective**: Investigate whether CRISPR editing of CAR-T cells improves...

**Methods**: Modified CAR-T cells from 45 patients using CRISPR to knock out...

**Key Results**:
- 67% complete response rate (vs 45% conventional CAR-T)
- Median progression-free survival: 18.3 months
- Reduced cytokine release syndrome (Grade 3+: 12% vs 28%)

**Conclusions**: CRISPR-enhanced CAR-T cells demonstrate superior efficacy...

### MeSH Classifications

**Major Topics**:
- CRISPR-Cas Systems
- Receptors, Chimeric Antigen
- Cell Engineering

**Additional Terms**:
- Immunotherapy, Adoptive
- Gene Editing
- Treatment Outcome

### Full Text Available

[If available, present key sections:]

**Methods Highlights**: [Key methodological details]

**Discussion Points**: [Main interpretations and limitations]

### Citation Impact

- **Cited by**: 123 articles (as of search date)
- **References**: 67 citations

### Related Research

Would you like me to:
1. Find articles that cite this paper?
2. Search for related clinical trials?
3. Look up the corresponding author's other work?
```

---

## Workflow 3: Citation Verification

### Scenario

User has incomplete or potentially incorrect citation information.

### Example Request

"Verify this citation: Smith et al. published something about CRISPR and cancer in Nature around 2023"

### Step-by-Step Execution

**Step 1: Construct verification search**

```
search(
  query="Smith[au] AND CRISPR AND cancer AND Nature[ta]",
  min_date="2022",
  max_date="2024",
  max_results=20
)
```

**Step 2: Identify candidates**

Review results for matching author/topic combinations.

**Step 3: Fetch detailed metadata**

```
fetch(pmids=["candidate_pmids"])
```

**Step 4: Present verification results**

```markdown
## Citation Verification Results

### Search Query
Author: Smith | Topic: CRISPR + cancer | Journal: Nature | Year: ~2023

### Most Likely Match

**Confirmed Citation:**
- Smith JA, Jones KL, Brown MD. **CRISPR-enhanced immunotherapy for colorectal cancer.** Nature. 2023;614(7946):234-241. doi:10.1038/s41586-022-05589-z
- PMID: 36653450

| Searched | Found |
|----------|-------|
| Author: Smith | **Match**: Smith JA (first author) |
| Topic: CRISPR cancer | **Match**: CRISPR immunotherapy, colorectal cancer |
| Journal: Nature | **Match**: Nature |
| Year: ~2023 | **Match**: 2023 (published Jan 2023) |

### Other Possible Matches

2. **Smith B**, Chen Y, et al. Genome editing in solid tumors... Nature Medicine. 2023.
   - PMID: 36789012
   - Reason: Different Smith, similar topic

### Formatted Citation (AMA Style)

Smith JA, Jones KL, Brown MD. CRISPR-enhanced immunotherapy for colorectal cancer. Nature. 2023;614(7946):234-241. doi:10.1038/s41586-022-05589-z

### Citation Data
```
PMID: 36653450
DOI: 10.1038/s41586-022-05589-z
PMC: PMC9876543
```

Would you like the full abstract or BibTeX format?
```

---

## Workflow 4: Literature Review

### Scenario

User needs comprehensive coverage of a topic for a review or grant.

### Example Request

"I need a literature review on gut microbiome and depression for a grant proposal"

### Step-by-Step Execution

**Step 1: Establish scope**

Ask user:
- Date range? (Suggest: last 5 years for current state)
- Include animal studies or humans only?
- Focus on mechanisms, treatments, or both?
- Word/article limit for the review?

**Step 2: Build comprehensive search strategy**

```
# Main query with MeSH
query1 = "((Gastrointestinal Microbiome[mh]) OR (gut microbiom*[tiab]) OR
          (intestinal microbiom*[tiab]) OR (gut microbiota[tiab]))
         AND ((Depression[mh]) OR (Depressive Disorder[mh]) OR
          (depression[tiab]) OR (depressive[tiab]))
         AND 2020:2024[dp]"

# Reviews for overview
query2 = query1 + " AND (Review[pt] OR Systematic Review[pt] OR Meta-Analysis[pt])"

# Clinical trials for evidence
query3 = query1 + " AND (Clinical Trial[pt] OR Randomized Controlled Trial[pt])"
```

**Step 3: Execute searches**

```
search(query=query1, max_results=100, sort="relevance")  # All articles
search(query=query2, max_results=50)  # Reviews
search(query=query3, max_results=50)  # Trials
```

**Step 4: Categorize and synthesize**

```markdown
## Literature Review: Gut Microbiome and Depression

**Search Date**: [Date]
**Databases**: PubMed
**Date Range**: 2020-2024

### Search Results Overview

| Category | Count | Key PMIDs |
|----------|-------|-----------|
| Total articles | 1,247 | - |
| Reviews/Meta-analyses | 89 | 38123456, 37234567... |
| Clinical trials | 34 | 38345678, 37456789... |
| Mechanistic studies | ~400 | - |

### Key Review Articles

1. **The gut-brain axis in depression: Mechanisms and therapeutic targets**
   - PMID: 38123456
   - Comprehensive review of bi-directional communication
   - Covers: HPA axis, vagus nerve, inflammation, metabolites

2. **Probiotics and prebiotics for depression: Meta-analysis of RCTs**
   - PMID: 37234567
   - 15 RCTs, n=1,234 participants
   - Conclusion: Moderate effect size (d=0.42)

### Major Themes

#### 1. Mechanisms (n≈400 studies)
- **Inflammation**: Elevated IL-6, TNF-α; leaky gut
- **Neurotransmitters**: Serotonin synthesis, GABA production
- **HPA Axis**: Cortisol dysregulation, stress response
- **Vagus Nerve**: Bottom-up signaling pathways

#### 2. Microbial Signatures (n≈200 studies)
- Reduced Lactobacillus and Bifidobacterium
- Increased Proteobacteria
- Altered Firmicutes/Bacteroidetes ratio

#### 3. Interventions (n=34 clinical trials)

| Intervention | Studies | Finding |
|--------------|---------|---------|
| Probiotics | 18 | Modest improvement in mild-moderate depression |
| Prebiotics | 8 | Mixed results, needs more research |
| FMT | 3 | Preliminary positive signals |
| Diet | 5 | Mediterranean diet shows promise |

### Research Gaps Identified

1. Limited long-term follow-up (most studies <12 weeks)
2. Heterogeneous probiotic strains across studies
3. Few studies in treatment-resistant depression
4. Mechanism-based intervention selection lacking

### Suggested Grant Angles

Based on gaps:
- Personalized microbiome interventions
- Combination with standard antidepressants
- Biomarkers for treatment response prediction

### Reference List

[Provide formatted list of top 20-30 PMIDs for citation]

Would you like me to:
1. Fetch full text for any specific articles?
2. Find more recent preprints?
3. Search for specific sub-topics in more detail?
```

---

## Workflow 5: Full-Text Retrieval

### Scenario

User needs complete article content for detailed reading.

### Example Request

"Get me the full text of the Nature Medicine article about mRNA vaccines - PMID 34567890"

### Step-by-Step Execution

**Step 1: Check availability**

```
fetch(pmids=["34567890"])  # Check for pmc_id
```

**Step 2: Attempt full-text retrieval**

```
get_full_text(pmid="34567890")
```

**Step 3a: If available - present content**

```markdown
## Full Text: PMID 34567890

### Article Information
- **Title**: mRNA vaccine platform for emerging variants
- **Journal**: Nature Medicine, 2023
- **DOI**: [10.1038/s41591-023-xxxxx](https://doi.org/...)
- **PMC ID**: PMC9876543

---

### Abstract

[Full abstract text]

---

### Introduction

[Full introduction section]

Key points:
- Background on mRNA vaccine technology
- Problem statement regarding variant emergence
- Study objectives

---

### Methods

**Study Design**: Phase 2b randomized controlled trial

**Participants**:
- n=2,450 adults aged 18-65
- Inclusion: Previous COVID-19 vaccination
- Exclusion: Immunocompromised status

**Intervention**:
- Bivalent mRNA vaccine (50μg dose)
- Comparator: Original monovalent (50μg)

**Outcomes**:
- Primary: Neutralizing antibody titers at Day 28
- Secondary: T-cell responses, adverse events

---

### Results

[Key results with data]

**Primary Outcome**:
- Geometric mean titer: 2,847 (95% CI: 2,456-3,302)
- Fold-rise from baseline: 12.4x

**Figure 1**: Antibody response kinetics
[Description of figure content]

**Table 1**: Baseline characteristics
[Summary of table data]

---

### Discussion

[Main discussion points]

**Strengths**:
- Large sample size
- Robust immunogenicity endpoints

**Limitations**:
- Short follow-up (28 days)
- Single geographic region

---

### Conclusions

[Conclusions verbatim or summarized]

---

### References

[First 10 references or key citations]

---

*Full text retrieved from PubMed Central*
```

**Step 3b: If NOT available - provide alternatives**

```markdown
## Full Text: PMID 34567890

### Availability Status

**Full text NOT available** in PubMed Central.

This article may be:
- Behind publisher paywall
- Under embargo period
- Not deposited in PMC

---

### What IS Available

#### Abstract (Complete)

[Full abstract from fetch response]

---

### Access Options

| Option | Link |
|--------|------|
| **Publisher (DOI)** | [https://doi.org/10.1038/s41591-023-xxxxx](https://doi.org/...) |
| **Journal Website** | [Nature Medicine](https://www.nature.com/nm/) |
| **Institutional Access** | Check your library/institution |
| **Request from Author** | First author: smith.j@institution.edu |

### Alternative Actions

Would you like me to:
1. Search for a related open-access article on the same topic?
2. Find a preprint version (bioRxiv/medRxiv)?
3. Look for the author's other open-access papers?
4. Summarize based on the abstract and any citing papers?
```

---

## Example Prompts for Each Workflow

### Research Discovery Prompts

```
"Find recent research on [topic]"
"What's the current state of [field] research?"
"Search PubMed for [keywords]"
"I need papers about [topic] from the last 3 years"
"Find clinical trials on [treatment] for [condition]"
```

### Article Analysis Prompts

```
"Analyze PMID [number]"
"What are the key findings in [PMID]?"
"Summarize this article: [PMID or DOI]"
"Who are the authors and where are they from for [PMID]?"
"What methods did they use in [PMID]?"
```

### Citation Verification Prompts

```
"Verify this citation: [incomplete reference]"
"Find the PMID for DOI [doi]"
"Is this citation correct: [reference]?"
"Convert this DOI to PMID: [doi]"
"What's the correct citation for [partial info]?"
```

### Literature Review Prompts

```
"Literature review on [topic]"
"I'm writing a review about [topic] - help me find papers"
"What's been published on [topic] in the last 5 years?"
"Summarize the research landscape for [field]"
"Find key papers and reviews on [topic]"
```

### Full-Text Retrieval Prompts

```
"Get full text for PMID [number]"
"I need to read the complete article [PMID]"
"Is full text available for [PMID]?"
"Access the methods section of [PMID]"
"Get the supplementary data from [PMID]"
```
