## What `api-friction-walkthrough` is good for

This is a free, lightweight review of up to 2 use cases as chosen by the agent (unless you provide your own). Different walkthroughs can surface different findings if the use cases or scope change.

It is relatively strong on **contradictions**:
- Contradictions between published artifacts (prose vs spec, sample vs schema, deprecated paths still documented)
- Places where a first-time integrator has to guess the happy path
- Obvious gaps

It is weaker on **absences**: undocumented steps or semantics, error behavior that is never specified, cross-surface gaps. It is also weak on finding the most important jobs to check. Those usually need a human review that traces the job across multiple surfaces.

This is not a deterministic OpenAPI check against a fixed signal set, or an AI-readiness assessment of the contract. It intentionally focuses on one specific facet of developer experience: the walkthrough.

If you want the fuller picture of how I evaluate APIs, see [dx-evaluation-framework](https://github.com/alizas1/dx-evaluation-framework) (essays + methodology).
