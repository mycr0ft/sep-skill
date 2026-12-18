# Digital-thread identity: mechanisms and design rules

Used when designing or auditing how model elements and artifacts are identified
across a digital thread, or when a paper or report must ground an identity claim
in the standards rather than in a tool's documentation.

## Five separable functions

Identity is not one service. It decomposes into:

1. **minting** an identifier,
2. **binding** it to a scope,
3. **resolving** it ("where is this now?"),
4. **verifying** the binding, and
5. **surviving change** (rename, move, merge, split).

Different ecosystems supply different subsets; a design that does not name which
function it uses at each boundary will fail an audit.

## Mechanisms

| mechanism | what it gives | what it does not |
|---|---|---|
| UUID v4 (RFC 9562) | unique, no information | any meaning without a registry |
| UUID v5 (name-based) | deterministic from (namespace, name) | stability under rename |
| UUID v7 | time-ordered uniqueness | anything else |
| content hash (Git objects, OCI digests, IPFS CID) | intrinsic, verifiable identity of bytes | continuity: any edit is a new id |
| SWHID (ISO/IEC 18670) | intrinsic identity for source artifacts, resolvable without a registry | applies to source trees, not to model elements |
| composite scoping (SysML v2 API commit, OSLC configuration) | honest, immutable versioned identity | global identity across repositories |
| ISO/TS 10303-400 UUIDs | external references out of a STEP file | federation or resolution |
| RFC 8785 JCS / RDFC-1.0 canonicalisation | reproducible digests across implementations | anything unless it is actually used |
| Sigstore/Rekor, in-toto/DSSE, TUF | who produced the artifact, and when | what the artifact is |
| PURL / w3id / Handle | identifiers that outlive a server move | element-level semantics |
| DID (did:web, did:key) | principal and organisation identity | model-element identity |

## Design rules

1. **Never derive identity from traversal or storage order.** Both change under
   editing; a position-derived id survives nothing.
2. **Mint for things, hash for bytes.** Elements and configurations get minted
   identifiers; files and payloads get content hashes. Mixing the two produces
   identifiers that change for the wrong reason.
3. **Keep the identity claim separate from the content hash.** Continuity under
   rename needs either an in-source claim (an explicit id in the model text) or
   a registry sidecar that reconciles renames; a hash cannot supply it.
4. **A registry is an artifact under configuration control**, not a database
   that exists only inside a server. Offline and long-lived programs depend on
   this.
5. **Ambiguity is a refusal, not a heuristic.** A collision, an unresolved
   rename, or a merge/split with no rule stops the tool and reports; a silently
   merged identity is a corrupted configuration.
6. **Name the canonicalisation before claiming reproducible digests.**
   Sorted-key JSON is close to but not identical with RFC 8785 (number
   formatting, escaping), so a verifier written in another language can compute
   a different digest. If the verifier is not the producer, this is a defect.
7. **A baseline is a manifest over bytes**: role, path, digest, size, derived
   payloads, and the tool versions that produced them. Its identifier is the
   digest of the manifest: idempotent, changes with any byte, verifiable by
   re-hashing.
8. **Cross-domain links are resources with stable URIs**, keyed on both the
   human identity (qualified name) and the machine identity (stable id, domain
   UUID). Then the link can be baselined like any other artifact, which is what
   makes the whole thread configurable rather than each domain separately.

## What open source does not provide

- No cross-tool element identity service exists. Container images got digest
  identity plus a registry protocol; models did not.
- Hashing gives immutability, not continuity.
- OSLC standardises the *shape* of identity, not its stability: two conformant
  servers can mint incompatible URIs for the same requirement.
- AP242 gives UUIDs for external references but no federation or resolution.
- Merge and split of model elements have no standard semantics in SysML v2,
  OSLC, or STEP.

## Audit checklist

- [ ] the identity scheme is documented, not implied by the code
- [ ] identity survives insert, reorder, rename (tested, not assumed)
- [ ] the canonicalisation is named and a non-producer can reproduce a digest
- [ ] baseline id is idempotent; a tamper test fails verification
- [ ] links carry both human and machine identity
- [ ] the configuration claim is separate from workflow/approval claims
