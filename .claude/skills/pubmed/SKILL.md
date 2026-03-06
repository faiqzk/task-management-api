---
name: pubmed
description: |
  Biomedical literature research using PubMed MCP. Search 36M+ citations,
  retrieve abstracts and full-text articles, discover related research,
  and verify citations. Use when users need to find, analyze, or cite
  biomedical research papers.
---

# PubMed Research Skill

Search and analyze biomedical literature using PubMed's 36M+ citations database.

## What This Skill Does

- Search PubMed by keywords, authors, journals, dates, and MeSH terms
- Retrieve article abstracts, metadata, and citation information
- Access full-text articles from PubMed Central (~8M open-access articles)
- Discover related articles across NCBI databases
- Convert between identifiers (PMID, PMC ID, DOI)
- Verify and match bibliographic references

## What This Skill Does NOT Do

- Access subscription/paywall articles (only open-access full text)
- Download PDFs directly (provides links instead)
- Perform statistical analysis on retrieved data
- Create citation files (BibTeX, RIS) - provides data for manual creation
- Replace systematic review methodology (assists but doesn't automate)

---

## Prerequisites

**Required**: PubMed MCP server must be connected (`pubmed@life-sciences` plugin)

Verify connection:
```bash
# Check if PubMed MCP tools are available
# The server provides: search, fetch, get_full_text, find_related, convert_ids
```

---

## Before Starting

Gather context to ensure successful research:

| Source | Gather |
|--------|--------|
| **Conversation** | User's research question, scope, and purpose |
| **Requirements** | Date ranges, article types, language preferences |
| **Skill References** | Search syntax from `references/search-syntax.md` |

---

## Quick Start

### Basic Search

```
Search PubMed for: "CRISPR gene therapy clinical trials"
```

### Author Search

```
Find articles by: "Zhang F" in the last 5 years
```

### Get Full Article

```
Get full text for PMID: 35649412
```

---

## Workflows

### 1. Research Discovery Workflow

**Use when**: Starting a new research topic, exploring a field

**Steps**:
1. **Define scope** - Clarify research question with user
2. **Construct query** - Build search using field tags and Boolean operators
3. **Execute search** - Run initial search, assess result count
4. **Refine if needed** - Narrow/broaden based on results
5. **Review top results** - Present abstracts of most relevant articles
6. **Identify key papers** - Note highly-cited or seminal works

**Example prompt**: "Find recent research on mRNA vaccine delivery mechanisms"

**MCP tools used**: `search`, `fetch`

---

### 2. Article Analysis Workflow

**Use when**: User has specific PMIDs or wants detailed article information

**Steps**:
1. **Fetch metadata** - Retrieve full article details
2. **Get abstract** - Present abstract with key findings
3. **Attempt full text** - Check PubMed Central availability
4. **Extract citations** - Note DOI, journal, authors for reference
5. **Find related** - Suggest similar articles if requested

**Example prompt**: "Analyze PMID 35649412 and summarize its findings"

**MCP tools used**: `fetch`, `get_full_text`, `find_related`

---

### 3. Citation Verification Workflow

**Use when**: Verifying references, converting IDs, checking citation accuracy

**Steps**:
1. **Identify input** - Determine what IDs/info user has
2. **Convert IDs** - Transform between PMID, PMC ID, DOI as needed
3. **Fetch record** - Retrieve canonical metadata
4. **Verify details** - Confirm authors, title, journal, year
5. **Report discrepancies** - Note any mismatches

**Example prompt**: "Verify this citation: Smith et al., Nature 2023, about CRISPR"

**MCP tools used**: `convert_ids`, `fetch`, `search`

---

### 4. Literature Review Workflow

**Use when**: Comprehensive review of a topic, identifying gaps

**Steps**:
1. **Define inclusion criteria** - Article types, dates, languages
2. **Build comprehensive query** - Use MeSH terms + keywords
3. **Execute search** - Get initial results
4. **Categorize results** - Group by subtopic, methodology, findings
5. **Identify key themes** - Summarize major findings
6. **Note gaps** - Point out under-researched areas
7. **Export references** - Provide PMIDs for citation manager

**Example prompt**: "Review literature on gut microbiome and depression from 2020-2024"

**MCP tools used**: `search`, `fetch`, `find_related`

---

### 5. Full-Text Retrieval Workflow

**Use when**: User needs complete article content

**Steps**:
1. **Check PMC availability** - Not all articles have free full text
2. **Retrieve full text** - Get content if available in PMC
3. **Handle limitations** - If unavailable, provide:
   - Abstract (always available)
   - DOI link to publisher
   - PMC status explanation
4. **Present content** - Format for readability

**Example prompt**: "Get the full text of the article about CAR-T therapy with PMID 34567890"

**MCP tools used**: `get_full_text`, `fetch`

---

## Search Syntax Quick Reference

### Field Tags

| Tag | Field | Example |
|-----|-------|---------|
| `[ti]` | Title | `CRISPR[ti]` |
| `[tiab]` | Title/Abstract | `vaccine[tiab]` |
| `[au]` | Author | `Zhang F[au]` |
| `[ta]` | Journal | `Nature[ta]` |
| `[mh]` | MeSH term | `Neoplasms[mh]` |
| `[pt]` | Publication type | `Review[pt]` |
| `[dp]` | Date published | `2023[dp]` |

### Boolean Operators

```
AND - Both terms required: "cancer AND immunotherapy"
OR  - Either term: "tumor OR tumour"
NOT - Exclude term: "therapy NOT chemotherapy"
```

### Date Ranges

```
2020:2024[dp]     - Published 2020-2024
2023/01:2023/12[dp] - Specific months
"last 5 years"[dp]  - Relative date
```

See `references/search-syntax.md` for complete syntax guide.

---

## Common Queries

| Goal | Query Pattern |
|------|---------------|
| Recent reviews | `topic[tiab] AND Review[pt] AND 2023:2024[dp]` |
| Clinical trials | `topic[tiab] AND Clinical Trial[pt]` |
| Author's work | `LastName FirstInitial[au] AND topic` |
| Specific journal | `topic[tiab] AND "Journal Name"[ta]` |
| MeSH-focused | `"MeSH Term"[mh] AND specific_keyword` |

---

## Handling Common Scenarios

### Too Many Results (>1000)

1. Add date restrictions: `AND 2022:2024[dp]`
2. Limit to reviews: `AND Review[pt]`
3. Add specific field tags: `keyword[ti]` instead of `keyword`
4. Use MeSH terms for precision

### Too Few Results (<10)

1. Remove field restrictions: `keyword` instead of `keyword[ti]`
2. Use OR for synonyms: `(term1 OR term2 OR term3)`
3. Try broader MeSH terms
4. Check spelling and try variations

### No Full Text Available

1. Abstract is always available via `fetch`
2. Provide DOI link: `https://doi.org/{DOI}`
3. Check if PMC ID exists (may be embargoed)
4. Suggest institutional access or interlibrary loan

---

## Output Formats

### Search Results Summary

```
Found [N] articles for: [query]

Top 5 results:
1. [Title] (PMID: [ID])
   Authors: [First author] et al., [Year]
   Journal: [Journal Name]

2. ...
```

### Article Detail

```
## [Article Title]

**PMID**: [ID] | **DOI**: [DOI]
**Authors**: [Full author list]
**Journal**: [Journal], [Year];[Volume]:[Pages]
**Publication Type**: [Type]

### Abstract
[Full abstract text]

### Keywords
[MeSH terms and author keywords]
```

---

## Limitations

- **Rate limits**: PubMed has usage limits; avoid rapid bulk queries
- **Full text**: Only ~8M of 36M+ articles have free full text in PMC
- **Embargoes**: Some PMC articles have 6-12 month delays
- **Non-English**: Most content is English; non-English may have limited abstracts
- **Update lag**: New articles may take days to appear in PubMed

---

## Reference Files

| File | When to Read |
|------|--------------|
| `references/search-syntax.md` | Building complex queries, using advanced filters |
| `references/mcp-tools.md` | Understanding available MCP tool parameters |
| `references/workflows.md` | Detailed examples for each research scenario |
