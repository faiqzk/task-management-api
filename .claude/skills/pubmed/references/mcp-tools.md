# PubMed MCP Tools Reference

Documentation for all tools provided by the PubMed MCP server (`pubmed@life-sciences`).

---

## Available Tools

| Tool | Purpose | Primary Use Case |
|------|---------|------------------|
| `search` | Query PubMed database | Finding articles by topic, author, date |
| `fetch` | Get article metadata | Retrieving abstracts, authors, citations |
| `get_full_text` | Access complete articles | Reading full content from PMC |
| `find_related` | Discover similar articles | Expanding research scope |
| `convert_ids` | Transform identifiers | PMID ↔ PMC ID ↔ DOI conversion |

---

## `search`

Search the PubMed database using queries with optional filters.

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | Yes | Search query (supports PubMed syntax) |
| `max_results` | integer | No | Maximum results to return (default: 20, max: 100) |
| `sort` | string | No | Sort order: `relevance`, `date`, `author` |
| `min_date` | string | No | Start date (YYYY/MM/DD or YYYY) |
| `max_date` | string | No | End date (YYYY/MM/DD or YYYY) |

### Response Fields

```json
{
  "count": 1234,
  "results": [
    {
      "pmid": "35649412",
      "title": "Article title here",
      "authors": ["Smith J", "Jones K", "Brown A"],
      "journal": "Nature",
      "year": "2023",
      "abstract": "Abstract text...",
      "doi": "10.1038/s41586-023-12345-6"
    }
  ]
}
```

### Examples

**Basic keyword search**:
```
search(query="CRISPR gene therapy")
```

**Search with date filter**:
```
search(
  query="COVID-19 vaccine",
  min_date="2023/01/01",
  max_date="2024/12/31",
  max_results=50
)
```

**Author search**:
```
search(query="Zhang F[au] AND CRISPR")
```

**Complex query**:
```
search(
  query="(immunotherapy OR checkpoint inhibitor) AND melanoma AND Clinical Trial[pt]",
  sort="date",
  max_results=100
)
```

### Tips

- Use PubMed field tags in query (see `search-syntax.md`)
- Default sorting is by relevance; use `sort="date"` for recent articles
- Large result sets: use filters to narrow before fetching all
- Query syntax errors return empty results, not errors

---

## `fetch`

Retrieve detailed metadata for specific articles by PMID.

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `pmids` | array | Yes | List of PubMed IDs (strings) |
| `include_abstract` | boolean | No | Include full abstract (default: true) |
| `include_mesh` | boolean | No | Include MeSH terms (default: true) |

### Response Fields

```json
{
  "articles": [
    {
      "pmid": "35649412",
      "title": "Full article title",
      "abstract": "Complete abstract text...",
      "authors": [
        {
          "name": "Smith, John A",
          "affiliation": "Harvard Medical School, Boston, MA",
          "orcid": "0000-0002-1825-0097"
        }
      ],
      "journal": {
        "title": "Nature",
        "abbreviation": "Nature",
        "issn": "0028-0836",
        "volume": "615",
        "issue": "7952",
        "pages": "450-459"
      },
      "publication_date": {
        "year": "2023",
        "month": "03",
        "day": "15"
      },
      "doi": "10.1038/s41586-023-12345-6",
      "pmc_id": "PMC9876543",
      "publication_types": ["Journal Article", "Research Support, N.I.H."],
      "mesh_terms": [
        {
          "term": "CRISPR-Cas Systems",
          "major_topic": true
        },
        {
          "term": "Gene Editing",
          "major_topic": false
        }
      ],
      "keywords": ["CRISPR", "gene therapy", "cancer"],
      "references_count": 45,
      "cited_by_count": 123
    }
  ]
}
```

### Examples

**Single article**:
```
fetch(pmids=["35649412"])
```

**Multiple articles**:
```
fetch(pmids=["35649412", "34567890", "33456789"])
```

**Metadata only (no abstract)**:
```
fetch(pmids=["35649412"], include_abstract=false)
```

### Tips

- Batch requests: fetch up to 50 PMIDs in one call
- Always include abstract for comprehensive results
- MeSH terms help understand article classification
- Check `pmc_id` to determine full-text availability

---

## `get_full_text`

Retrieve complete article content from PubMed Central.

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `pmid` | string | One required | PubMed ID |
| `pmc_id` | string | One required | PubMed Central ID (e.g., "PMC9876543") |
| `format` | string | No | Output format: `text` (default), `xml`, `sections` |

### Response Fields

```json
{
  "pmid": "35649412",
  "pmc_id": "PMC9876543",
  "title": "Article title",
  "full_text": {
    "abstract": "Abstract text...",
    "introduction": "Introduction section...",
    "methods": "Methods section...",
    "results": "Results section...",
    "discussion": "Discussion section...",
    "conclusions": "Conclusions...",
    "acknowledgments": "Acknowledgments...",
    "references": [...]
  },
  "figures": [
    {
      "id": "fig1",
      "caption": "Figure 1: Description...",
      "url": "https://..."
    }
  ],
  "tables": [
    {
      "id": "table1",
      "caption": "Table 1: Description...",
      "data": [...]
    }
  ]
}
```

### Error Responses

```json
{
  "error": "FULL_TEXT_NOT_AVAILABLE",
  "message": "Article not available in PubMed Central",
  "pmid": "35649412",
  "alternatives": {
    "doi_link": "https://doi.org/10.1038/s41586-023-12345-6",
    "publisher_url": "https://www.nature.com/articles/...",
    "abstract_available": true
  }
}
```

### Examples

**By PMID**:
```
get_full_text(pmid="35649412")
```

**By PMC ID**:
```
get_full_text(pmc_id="PMC9876543")
```

**Get sections separately**:
```
get_full_text(pmid="35649412", format="sections")
```

### Tips

- Only ~8M articles available (check PMC ID existence first)
- Some articles have embargo periods (6-12 months)
- Use `format="sections"` for structured extraction
- If unavailable, use `fetch` for abstract + DOI link

---

## `find_related`

Discover related articles using NCBI's similarity algorithm.

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `pmid` | string | Yes | Source article PMID |
| `max_results` | integer | No | Maximum results (default: 20) |
| `database` | string | No | Target database: `pubmed` (default), `pmc`, `gene`, `protein` |

### Response Fields

```json
{
  "source_pmid": "35649412",
  "related_articles": [
    {
      "pmid": "34567890",
      "title": "Related article title",
      "score": 0.95,
      "authors": ["Author A", "Author B"],
      "journal": "Science",
      "year": "2023",
      "relationship": "similar_content"
    }
  ],
  "cross_database": {
    "gene": ["GeneID:12345", "GeneID:67890"],
    "protein": ["NP_001234.1"]
  }
}
```

### Examples

**Find similar PubMed articles**:
```
find_related(pmid="35649412", max_results=10)
```

**Cross-database links**:
```
find_related(pmid="35649412", database="gene")
```

### Tips

- Similarity based on shared citations and content
- Cross-database useful for connecting to genes/proteins
- High scores (>0.8) indicate strong relevance
- Use for literature review expansion

---

## `convert_ids`

Convert between different identifier formats.

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `ids` | array | Yes | List of identifiers to convert |
| `from_type` | string | Yes | Source type: `pmid`, `pmcid`, `doi` |
| `to_type` | string | Yes | Target type: `pmid`, `pmcid`, `doi` |

### Response Fields

```json
{
  "conversions": [
    {
      "input": "35649412",
      "input_type": "pmid",
      "pmid": "35649412",
      "pmc_id": "PMC9876543",
      "doi": "10.1038/s41586-023-12345-6",
      "status": "success"
    },
    {
      "input": "99999999",
      "input_type": "pmid",
      "status": "not_found",
      "error": "PMID not found in database"
    }
  ]
}
```

### Examples

**PMID to DOI**:
```
convert_ids(ids=["35649412"], from_type="pmid", to_type="doi")
```

**DOI to PMID**:
```
convert_ids(ids=["10.1038/s41586-023-12345-6"], from_type="doi", to_type="pmid")
```

**PMC ID to PMID**:
```
convert_ids(ids=["PMC9876543"], from_type="pmcid", to_type="pmid")
```

**Batch conversion**:
```
convert_ids(
  ids=["35649412", "34567890", "33456789"],
  from_type="pmid",
  to_type="doi"
)
```

### Tips

- Batch up to 100 IDs per request
- Not all articles have all ID types
- DOI format: `10.xxxx/xxxxx` (no https prefix)
- PMC ID format: `PMC` followed by numbers

---

## Error Handling

### Common Error Codes

| Error | Meaning | Recovery |
|-------|---------|----------|
| `INVALID_QUERY` | Malformed search query | Check query syntax |
| `PMID_NOT_FOUND` | PMID doesn't exist | Verify PMID |
| `FULL_TEXT_NOT_AVAILABLE` | Article not in PMC | Use abstract + DOI |
| `RATE_LIMIT_EXCEEDED` | Too many requests | Wait and retry |
| `NETWORK_ERROR` | Connection failed | Retry with backoff |
| `INVALID_ID_FORMAT` | Malformed identifier | Check ID format |

### Rate Limiting

- PubMed allows 3 requests/second without API key
- With NCBI API key: 10 requests/second
- Large batch operations: add delays between requests

### Best Practices

1. **Validate IDs before bulk operations** - Use `fetch` with small batch first
2. **Handle missing full text gracefully** - Always have fallback to abstract
3. **Cache results** - Don't re-fetch unchanged data
4. **Batch when possible** - Reduce API calls by batching IDs
5. **Respect rate limits** - Add delays in loops

---

## Typical Workflow Sequences

### Research Discovery

```
1. search(query="topic keywords", max_results=50)
2. fetch(pmids=[top_results])  # Get full metadata
3. find_related(pmid="best_match")  # Expand discovery
```

### Citation Verification

```
1. convert_ids(ids=["DOI"], from_type="doi", to_type="pmid")
2. fetch(pmids=["converted_pmid"])  # Verify details
```

### Full Article Access

```
1. fetch(pmids=["target"])  # Check pmc_id existence
2. get_full_text(pmid="target")  # Attempt retrieval
3. If error → use doi_link from response
```
