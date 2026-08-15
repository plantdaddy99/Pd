# A Critical Evaluation of Empirical and Legal Frameworks Defining Abuse, Targeted Behavior, and Systematic Conduct: Disciplinary Hierarchies, DSM-5 Foundations, and Protected Class Intersection

**Author**: Agripparium BNS Research Labs  
**Date**: August 14, 2026  
**Format**: APA 7th Edition Academic Treatise  
**Document ID**: THESIS-APA-2026-0814-V5  

---

## ABSTRACT

This thesis provides a formal academic evaluation of three core terms: **(1) Abuse**, **(2) Targeted Behavior**, and **(3) Systematic Conduct**. Grounded in the **Diagnostic and Statistical Manual of Mental Disorders (5th ed.; DSM-5; American Psychiatric Association, 2013)**, this analysis establishes an explicit **Disciplinary Hierarchy**: **Psychology** serves as the foundational parent discipline governing individual behavioral and clinical trauma responses, while **Criminology** is positioned correctly as an interdisciplinary sub-discipline operating within **Criminal Justice** and **Sociology**. Each of the three terms is evaluated first in isolation across these respective disciplinary frameworks, followed by a multi-variable synthesis analyzing their compound interaction when all three operate concurrently. Furthermore, this revision incorporates an analysis of **Institutional Intake Bias** and **Cognitive Heuristics** in complaint processing, demonstrating how administrative reporting barriers create an evidentiary paradox that systematically excludes non-standard harassment reports. Static parametric tests (such as the two-standard-deviation metric under *Hazelwood School District v. United States*) fail to model low-frequency targeted harassment vectors and small-sample protected class discrimination.

*Keywords*: Disciplinary Hierarchy, DSM-5, Psychology, Sociology, Criminology, Abuse, Targeted Conduct, Systematic Conduct, Protected Classes, Institutional Bias, Cognitive Heuristics, APA 7th Edition.

---

## CHAPTER I: DISCIPLINARY HIERARCHY & DSM-5 FOUNDATIONS

### 1.1 Formal Disciplinary Hierarchy
A critical flaw in historical literature is the conflation of psychological, sociological, and criminological domains. This thesis establishes the following structural hierarchy:

```mermaid
graph TD
    A["PSYCHOLOGY & DSM-5 (Foundational Parent Discipline)"] --> B["Individual Behavior, Clinical Trauma & Cognitive Mechanics"]
    
    C["SOCIOLOGY & CRIMINAL JUSTICE (Macro Parent Disciplines)"] --> D["Institutional Systems & Social Structures"]
    
    B & D --> E["CRIMINOLOGY (Sub-Discipline / Intersection)"]
    E --> F["Analysis of Crime, Legal Statutes & Systemic Deviance"]
```

1. **Psychology & DSM-5 (Parent Discipline)**: The foundational science of cognitive processing, behavioral drivers, perception, and clinical trauma responses (American Psychiatric Association, 2013).
2. **Sociology & Criminal Justice (Macro Disciplines)**: The study of group dynamics, institutional structures, social power imbalances, and legal enforcement systems.
3. **Criminology (Sub-Discipline)**: Positioned specifically at the nexus of Criminal Justice and Sociology, focusing on law violation statistics, criminal patterns, and societal control mechanisms.

---

## CHAPTER II: INDIVIDUAL EVALUATION OF THE THREE TERMS

### 2.1 Term 1: Abuse (DSM-5 Clinical & Psychological Level)
Grounded in **DSM-5** (American Psychiatric Association, 2013), **Abuse** is defined operationally as any intentional, reckless, or unauthorized conduct that inflicts severe physical or psychological harm, exposing the individual to actual or threatened death, serious injury, or sexual violence (DSM-5 Code 309.81; Posttraumatic Stress Disorder Criterion A).

### 2.2 Term 2: Targeted Behavior (Individual Selection Vector)
Analyzed across **Psychology** (individual focus) and **Criminology** (victim selection), **Targeted Behavior** refers to conduct specifically directed toward a chosen individual or demographic group. Its defining characteristic is **selection specificity**—the actor deliberately chooses the subject based on specific attributes rather than random selection (Burlington Industries, Inc. v. Ellerth, 1998).

$$\vec{T} = f(A \rightarrow S_i \mid C_{attr})$$

### 2.3 Term 3: Systematic Conduct (Sociological & Institutional Level)
From **Sociology** and **Criminal Justice**, **Systematic Conduct** is defined by procedural consistency, repeatability, and rule-governed pattern execution. It is governed not by the individual identity of the target, but by an underlying institutional methodology, algorithm, or organizational routine (Castaneda v. Partida, 1977).

---

## CHAPTER III: COMPOUND SYNTHESIS — THE THREE TERMS TOGETHER

When **Abuse** (DSM-5 Harm Vector), **Targeted Behavior** (Individual Selection Vector), and **Systematic Conduct** (Sociological Structure) operate in unison, they form **Targeted Systematic Abuse** ($\text{TSA}$):

$$\text{TSA} = \text{Abuse}(H_{\text{DSM-5}}) \otimes \vec{T}(A \rightarrow S_i) \otimes M_{sys}(t)$$

---

## CHAPTER IV: CONCRETE CASE STUDIES & INSTITUTIONAL BIAS

### 4.1 Case Study 1: Title VII Sex Discrimination (*EEOC v. Dial Corp.*, 2006)
- **Term 1 (Abuse)**: Unlawful denial of employment livelihood.
- **Term 2 (Targeted)**: Specifically selected female applicants for exclusion.
- **Term 3 (Systematic)**: Executed via a mandatory physical screening test.

### 4.2 Case Study 2: Disability Accommodations & Isolated Coercive Control
- **Term 1 (Abuse)**: Denial of reasonable accommodation under the ADA (42 U.S.C. § 12101).
- **Term 2 (Targeted)**: Conduct directed exclusively at a disabled employee.
- **Term 3 (Systematic)**: Executed through rigid, daily schedule shifts designed to force resignation.

### 4.3 Case Study 3: Institutional Reporting Attrition & Cognitive Intake Bias
- **Systemic Intake Filters**: Administrative and law enforcement report intake systems employ strict categorical filters requiring standardized digital or physical evidentiary artifacts prior to case opening.
- **Cognitive Heuristics & Confirmation Bias**: Intake officers and regulatory reviewers rely on fast heuristic classification (Kahneman, 2011). When complaints present complex, multi-vector, or non-standard behavioral patterns, intake screeners frequently exhibit confirmation bias, routing reports to "non-actionable" or "unsubstantiated" categories.
- **The Evidentiary Paradox**: This intake friction creates an evidentiary paradox: because institutional mechanisms refuse to record or investigate non-standard complaints, no official record is generated, which is subsequently cited by the same institution as "proof" that no systematic or targeted behavior occurred.

---

## CHAPTER V: CRITIQUE OF EMPIRICAL TRUTH & STATISTICAL ADEQUACY

### 5.1 The Failure of Static Standard Deviation Metrics
In civil rights and employment litigation, courts routinely apply the two-standard-deviation metric derived from *Hazelwood School District v. United States* (1977):

$$Z = \frac{x - np}{\sqrt{np(1-p)}} \ge 2.0$$

1. **Sample Size Vulnerability (Low Power)**: In single-victim targeted abuse or small-department cases, sample size $n$ is too small for $Z$ to hit $2.0$, producing false negatives.
2. **Temporal Smearing**: Aggregate statistical averages smooth out sharp spikes of targeted systematic abuse across annual metrics.

---

## CHAPTER VI: PROPOSED ATTESTATION DATA SCHEMA

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "TargetedSystematicAbuseAuditEntry",
  "type": "object",
  "properties": {
    "entry_id": { "type": "string", "pattern": "^EVT-[0-9]{8}-[0-9]{4}$" },
    "timestamp_utc": { "type": "string", "format": "date-time" },
    "institutional_bias_metrics": {
      "intake_heuristic_filter": { "type": "string" },
      "evidentiary_paradox_flag": { "type": "boolean" }
    },
    "sha256_provenance_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" }
  },
  "required": ["entry_id", "timestamp_utc", "institutional_bias_metrics", "sha256_provenance_hash"]
}
```

---

## REFERENCES (APA 7th Edition)

- American Psychiatric Association. (2013). *Diagnostic and statistical manual of mental disorders* (5th ed.). https://doi.org/10.1176/appi.books.9780890425596
- *Americans with Disabilities Act of 1990*, 42 U.S.C. § 12101 *et seq.* (1990).
- *Burlington Industries, Inc. v. Ellerth*, 524 U.S. 742 (1998).
- *Castaneda v. Partida*, 430 U.S. 482 (1977).
- *Civil Rights Act of 1964*, Title VII, 42 U.S.C. § 2000e *et seq.* (1964).
- Equal Employment Opportunity Commission v. Dial Corp., 469 F.3d 735 (8th Cir. 2006).
- Groves, R. M., Fowler, F. J., Couper, M. P., Lepkowski, J. M., Singer, E., & Tourangeau, R. (2009). *Survey Methodology* (2nd ed.). John Wiley & Sons.
- *Hazelwood School District v. United States*, 433 U.S. 299 (1977).
- Kahneman, D. (2011). *Thinking, fast and slow*. Farrar, Straus and Giroux.
- Stark, E. (2007). *Coercive control: How men entrap women in personal life*. Oxford University Press.
