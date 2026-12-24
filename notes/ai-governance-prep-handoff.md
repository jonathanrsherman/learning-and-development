# Handoff: AI Governance and Compliance Prep

- **Owner:** Jonathan Sherman
- **Work dates:** November 19 to 20, 2026
- **Purpose:** a reference map and a practice game for AI governance, cyber and compliance regimes, to explain them out loud in interviews and at work
- **App:** [`study-apps/governance-trivia-map.html`](../study-apps/governance-trivia-map.html)
- **Changed here:** material about one former employer was left out.

## 1. What was built

### Figma design map
- **File:** My Diagrams, page **AI Governance Models and Templates** (node 546:2)
- **Style:** Figma brand palette (red F24E1E, orange FF7262, purple A259FF, blue 1ABCFE, green 0ACF83, ink 1E1E1E), Inter type.

| Frame | Node | Contents |
|---|---|---|
| 01 Placemat | 551:2 | One page summary of 28 regimes in 7 families, 5 principle tiles, interview angles, core line |
| 00 Governance Stack and Crosswalk | 551:467 | Laws to frameworks to attestations to platforms to AI controls to monitoring; 10 control by 8 regime crosswalk; three lines model |
| 02 Federal Cloud | 551:752 | FedRAMP, DoD Impact Levels, AWS GovCloud, Azure Government, Google, GovRAMP, ITAR and EAR |
| 03 Defense and CMMC | 551:885 | CMMC 2.0, DFARS 7012, NIST 800-171, RMF and 800-53, DoD AI principles, SSDF and AI BOM |
| 04 Commercial Trust | 551:1018 | SOC 2, ISO 27001, ISO 42001, ISO 27701/27017/27018, PCI DSS, HITRUST and CSA STAR |
| 05 Privacy and Sector Data | 551:1154 | GDPR, CCPA and CPRA, HIPAA, CJIS, GLBA FERPA COPPA BIPA, cross border transfers |
| 06 AI Specific Governance | 551:1293 | EU AI Act, NIST AI RMF, US federal AI policy, state and city laws, AI security frameworks, frontier lab safety frameworks |
| 07 Security and Resilience | 551:1433 | NIST CSF 2.0, notification clocks, DORA and NIS2, outages, zero trust and agent identity, CIS Controls |
| 08 Certifications Map | 551:1563 | AIGP, CIPP, CISSP, CISM, CISA, CRISC, CGRC, cloud and DoD 8140 credentials, suggested path |

Each workflow board has a step by step process row, six regime cards with an AI angle, and a one line talk track.

### Governance Trivia Map
- **Format:** 9 stations matching the Figma boards plus an Interview Boss Round. 62 questions: 28 multiple choice, 17 true or false, 17 drag and drop.
- **History:** version 1 had timed say it out loud rounds. Jonathan found the timer misleading, so version 2 uses true or false and drag and drop.
- **Features:** mode filter, mastery rings per station, best streak, review list of misses, keyboard shortcuts, tap to place on mobile. Scores live only in the browser.

## 2. Key knowledge

### Federal authorization workflow
1. **Categorize with FIPS 199:** rate confidentiality, integrity and availability. The high water mark sets Low, Moderate or High. Draw the authorization boundary.
2. **Select the 800-53 baseline:** tailor it. Split controls into inherited, shared and system specific. Produce a customer responsibility matrix.
3. **Implement and document the SSP:** controls plus boundary diagrams, data flows, incident response, contingency and configuration management plans.
4. **3PAO assessment:** Security Assessment Plan, testing, pen test. Outputs the SAR and POA&M.
5. **Authorize (ATO):** the Authorizing Official accepts residual risk based on SSP, SAR and POA&M. FedRAMP packages are reused by other agencies.
6. **Continuous monitoring:** monthly scans and POA&M updates, remediation windows (about 30, 90, 180 days), annual assessment, significant change requests.

**AI layer to mention:** model endpoints, vector stores, prompt logs and admin tools sit inside the boundary. A new model version can be a significant change. The ATO covers security, while OMB M-25-21 governs whether the AI use itself is appropriate.

**Core line:** Control, not autonomy. The AI recommends, credentialed humans decide, and every step is logged. Implement controls once, prove them many times.

### FedRAMP terminology
- Under the 2026 Consolidated Rules (CR26), FedRAMP uses **Certification**, with **Classes A to D** replacing Low, Moderate and High.
- **Class A:** entry tier for low risk agency pilots. It builds on an external SOC 2 Type II (or GovRAMP) plus FedRAMP review of Key Security Indicators. The FedRAMP program office grants it with no agency sponsor, and there are two years to move up to Class B, C or D. First granted August 25, 2026.
- A compliance automation tool is not an assessor and cannot self attest Class A.

### Company government credentials, as researched November 20, 2026

| Company | Government cloud and DoD | Other notes |
|---|---|---|
| OpenAI | FedRAMP 20x Class C (Moderate) for ChatGPT Enterprise and API since January 2026; ChatGPT Mil accredited IL5 on GenAI.mil since August 31, 2026 | Azure OpenAI (Microsoft run) reaches IL6 |
| Box | FedRAMP Class D (High), Rev5 agency path, sponsor VA; DoD IL4 | Box AI and Hubs in High scope |
| Databricks | FedRAMP Class D (High) on AWS GovCloud; IL5 provisional authorization; Azure Databricks High and IL5 | Anthropic models removed from IL5 workspaces September 19, 2026 |
| Sierra | FedRAMP High via Knox Systems managed boundary (June 2026) | ISO 27001, ISO 42001, SOC 2 Type II, HIPAA, PCI DSS 4.0.1, CSA STAR, AIUC-1 |
| Capgemini | Capgemini Government Solutions is FOCI mitigated under a Special Security Agreement, cleared for classified work | Only confirmed facility clearance on the list |
| Wavestone | No US FedRAMP or clearance found | ISO 27001 (limited scope, Paris and Nantes), ANSSI PASSI and PRIS, UK Cyber Essentials Plus, UK staff up to DV |
| Dentsu | No FedRAMP or US clearance found | ISO 27001:2022 for Japan group; no ISO 42001 found |
| Prodapt | None found | ISO 42001 (January 2026) |
| Humana | Regulated contractor; Humana Military runs TRICARE East | TRICARE cites NIST 800-53 and FAR 52.204-21; CMS work under FISMA; HITRUST certification not confirmed |
| NYPA | Regulated utility | NERC CIP and NPCC standards |
| Tenex (tenex.co) | None found | Not the same as TENEX.AI, an unrelated cybersecurity firm |

## 3. Talk tracks
- **OpenAI for Government:** adoption at agency scale runs through authorized boundaries (FedRAMP Class C, Azure Government, IL5 on GenAI.mil) and OMB M-25-21 practices. Enablement means a champions network using AI inside the ATO, with humans deciding.
- **Box:** AI risk lives in content. Permission aware retrieval, classification, retention and residency let agents use regulated documents under HIPAA, FedRAMP and GDPR without oversharing.
- **Sierra:** customer facing agents need AI disclosure (EU AI Act Art 50), PII and card redaction, HIPAA and PCI scope control, clean human escalation and full logs. FedRAMP High runs inside Knox.
- **Dentsu:** governance is a client trust product. Label synthetic content, run consent based data under GDPR and CPRA, and use ISO 42001 plus NIST AI RMF to show clients how AI touches their brand and data.

## 4. Open items
- [ ] Check OpenAI Azure Government availability details if defense customers are in scope.
- [ ] Optional: add a deeper ATO station (SSP, SAR, POA&M, remediation windows) to the trivia map.
- [ ] Optional: add a Company Credentials station to the trivia map from section 2.
- [ ] Recheck fast moving items before client conversations: CMMC Phase 2 (suspended July 13, 2026), EU AI Act dates (Annex III December 2, 2027; Annex I August 2, 2028), Colorado AI Act replacement, federal preemption litigation.

## 5. Sources
- FedRAMP Class A and CR26: fedramp.gov/notices/0007 and fedramp.gov/2026-11-02-memo-to-milestone
- OpenAI FedRAMP listing: fedramp.gov/marketplace/products/FR2533155773
- Box FedRAMP listing: fedramp.gov/marketplace/products/F1212191840A
- Databricks IL5 and Class D docs: docs.databricks.com/aws/en/security/privacy/il5
- Sierra FedRAMP High: knoxsystems.com blog, June 10, 2026
- ChatGPT Mil IL5: militarytimes.com, August 31, 2026
- CMMC: dodcio.defense.gov/CMMC/about

Working reference, not legal advice. Verify current rule text and dates before client or audit use.
