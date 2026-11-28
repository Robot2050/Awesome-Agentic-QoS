# Contributing

Thank you for helping improve the collection. Useful contributions include missing papers, corrected publication metadata, official code links, broken-link fixes, and clearer topic placement.

## Scope

A proposed paper should make a direct contribution to task-level quality modeling, evaluation, performance, reliability, runtime control, governance, or deployment evidence for agentic services. Classical service-computing work is also welcome when it supplies a foundation used by the survey.

A generic agent architecture is outside the primary scope when it has no explicit connection to service quality. A new agent name, a benchmark leaderboard position, or general popularity is not sufficient grounds for inclusion. Please explain what the work measures, models, or improves and how that contribution relates to delivered task quality.

Peer-reviewed papers and preprints are both eligible. Record the actual publication venue and do not present a preprint as peer reviewed.

## Before Editing

1. Check the [README](README.md) and [literature corpus](data/papers.jsonl) for duplicates.
2. Read the [taxonomy guide](docs/TAXONOMY.md) and choose a primary topic based on the paper's main contribution.
3. Locate a canonical paper URL. Prefer a DOI, ACL Anthology record, or arXiv abstract page over an aggregator, project mirror, or direct PDF link.
4. Verify that the title, year, and venue agree with the publication record.
5. Include code only when the repository is maintained by the authors or their organization. Do not substitute an unofficial reproduction without identifying it as such.

## Entry Format

Add one entry under the most appropriate topic heading in `README.md`:

```markdown
- **Venue Year** [Title](canonical-paper-url). [[Code](official-repository-url)]
```

Omit the code suffix when no official repository is available. Keep the venue concise and use the year supported by the cited publication record. Preserve the established formatting of the surrounding list.

A paper should have one principal placement. Additional survey sections can be recorded through the `sections` field in the corpus instead of duplicating the entry throughout the README. When a contribution spans several topics, choose the topic that best explains its main mechanism or evidence.

## Corpus Metadata

Every new README paper must have a matching record in `data/papers.jsonl`. Use the schema and controlled vocabulary in [the taxonomy guide](docs/TAXONOMY.md).

Each record requires a unique `id` and `short`, complete title and publication metadata, a canonical `paper` URL, and valid F, L, Q, E, V, and section labels. The `code` field is optional. F and Q accept at most two labels, with the primary label first. L, E, and V are single-valued.

The paper URL in the JSONL record must exactly match a URL in the README. This makes the two views independently inspectable while keeping them synchronized. If an addition or removal changes the size of the collection, also update the curated-work count in the README badge.

## Validation

Run the validator from the repository root:

```bash
python scripts/validate_corpus.py
```

The script uses only the Python standard library. It checks JSON syntax, required fields, HTTPS URLs, tag vocabulary, identifier uniqueness, section identifiers, and README paper-link coverage. A successful run prints the number of validated records.

Also check that new images use a repository-relative path and have descriptive alternative text. Keep images reasonably sized for web viewing. Do not include copyrighted material without an appropriate basis for redistribution.

## Pull Requests

Keep each pull request focused and explain the reason for the change. For a new paper, include a short statement of its service-quality contribution and its proposed primary category. For metadata corrections, identify the publication record that supports the correction. For classification changes, explain why the new primary label better represents the work.

Please avoid unrelated formatting changes, duplicate entries, unverified bibliographic claims, and promotional descriptions. Review may request a different category or additional evidence before merging.

## Figures and Survey Claims

Figures in `assets/figures/` accompany the survey and should retain their numbering and meaning. Proposed changes to claims, numerical results, or framework definitions should identify the corresponding part of the survey and provide supporting evidence. The repository should remain a faithful companion to the manuscript rather than an unrelated collection of agent resources.

## License

By contributing, you agree that your contribution can be distributed under the repository's [Apache License 2.0](LICENSE).
