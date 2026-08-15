# [Analytical Framework] Targeted vs. Systematic Behavior & Protected Class Intersection

A formal analysis defining **Targeted Behavior** and **Systematic Behavior** as distinct legal and structural concepts, examining their operational markers, comparative differences, and interaction with federal protected class statutes.

---

## 1. Defining "Targeted Behavior" (Individual & Subject Specific)

**Targeted Behavior** refers to conduct, actions, or operations specifically directed toward a particular individual, identified entity, or specific subject. The primary characteristic of targeted behavior is **selection specificity**—the actor selects the subject intentionally rather than acting randomly or indiscriminately.

### Key Markers of Targeted Conduct:
1. **Subject Specificity**: Actions are tailored to, or triggered by, the specific identity, location, or attributes of a designated target.
2. **Intentional Selection**: The subject is chosen through deliberate criteria (e.g., individual surveillance, tailored communications, personalized actions).
3. **Directionality**: A clear, identifiable vector exists connecting the actor directly to the specific subject.

---

## 2. Defining "Systematic Behavior" (Methodological & Pattern-Driven)

**Systematic Behavior** refers to conduct that follows a structured, repeatable, or rule-governed pattern, protocol, or system. The primary characteristic of systematic behavior is **procedural consistency**—actions are executed according to an underlying methodology, algorithm, schedule, or organizational framework.

### Key Markers of Systematic Conduct:
1. **Pattern Repeatability**: Actions occur across multiple instances, timestamps, or locations following a consistent routine or protocol.
2. **Procedural / Structural Basis**: Conduct is governed by rules, scripts, workflows, or automated logic rather than ad-hoc impulse.
3. **Scalability & Architecture**: The behavior relies on a framework capable of maintaining operational continuity over extended periods.

---

## 3. Comparative Taxonomy: Individual vs. Combined

| Dimension | Targeted Conduct | Systematic Conduct | Combined: Targeted & Systematic |
| :--- | :--- | :--- | :--- |
| **Focus** | Specificity of Subject | Method of Execution | Specific Subject + Methodical Execution |
| **Primary Variable** | *Who* is being acted upon | *How* the action is structured | *Who* is acted upon via a structured *How* |
| **Example (Non-Systematic)** | Opportunistic focus on one victim based on location | Random automated execution (e.g., broad spam) | N/A |
| **Example (Combined)** | N/A | N/A | Methodical, scheduled monitoring or policy enforcement aimed at a specific individual or demographic |

### Distinct Operational Combinations:

1. **Targeted, Non-Systematic**:
   - Conduct is focused entirely on a specific individual, but execution is erratic, unstructured, or ad-hoc.
2. **Systematic, Non-Targeted**:
   - Conduct follows a rigid protocol or automated rule, but without selecting specific subjects (e.g., blanket data logging, automated administrative filters).
3. **Targeted AND Systematic**:
   - Conduct follows a structured, repeatable framework (Systematic) explicitly designed to isolate, monitor, or act upon designated subjects or classes (Targeted).

---

## 4. Interaction with Protected Class Statutes

In legal frameworks (e.g., U.S. Civil Rights Act Title VII, Fair Housing Act, Hate Crime Enforcement Statutes), establishing whether conduct is **targeted**, **systematic**, or both is critical for determining liability, intent, and statutory violations.

### A. Protected Class Definitions
Federal and state laws define protected classes based on specific attributes, including:
- Race, Color, and Ethnicity
- Religion and Creed
- Sex, Gender, and Sexual Orientation
- National Origin and Ancestry
- Disability (ADA)
- Age (ADEA)
- Genetic Information (GINA)

### B. Legal Application of Targeted vs. Systematic Evidence

#### 1. Disparate Treatment (Targeted Conduct)
- **Requirement**: Evidence that an actor intentionally targeted an individual or group *because of* their protected class status.
- **Evidence Criteria**: Direct statements, selective enforcement, or individual focus showing bias-motivated selection.

#### 2. Disparate Impact / Pattern-or-Practice (Systematic Conduct)
- **Requirement**: Evidence that a policy, algorithm, or operational workflow produces a discriminatory outcome against a protected class, even if neutral on its face.
- **Evidence Criteria**: Statistical divergence, repeatable structural metrics, or systematic operational disparity across historical datasets.

#### 3. Targeted + Systematic Aggravation
- When systematic mechanisms (workflows, tracking, protocols) are deliberately constructed or modified to target protected classes, courts classify the conduct as **intentional systemic discrimination** or **premeditated civil rights violations**, carrying elevated statutory penalties and injunctive remedies.

---

## 5. Summary Schema for Data & Case Audit Logging

When modeling or logging case audit data for compliance analysis, events can be classified using the following schema:

```json
{
  "event_id": "EVT-2026-0814-001",
  "timestamp_utc": "2026-08-14T20:36:00Z",
  "classification": {
    "is_targeted": true,
    "is_systematic": true,
    "target_criteria": "Protected_Class_Attribute_ID",
    "systematic_pattern_id": "PAT-WORKFLOW-88"
  },
  "legal_framework_mapping": {
    "doctrine": "Pattern_and_Practice_Disparate_Treatment",
    "statutory_scope": ["Civil_Rights_Title_VII", "1983_Attestation"]
  }
}
```
