# Original review assessment

Try these 12 items in 35 minutes without notes. They are independent practice questions, not copied certification exam material. Give short answers and explain your reasoning. Score 1 per question only when the core answer and rationale are correct; 9/12 is a practice target, not an official pass score. Review weak areas before repeating.

## Questions
1. A shared archive file becomes unavailable due to an outage. Which CIA property suffered most directly?
2. Which is a detective control: restoring a backup, requiring MFA, or alerting on unusual login events? Why?
3. Five failed logins and one successful login from a non-routine source occur in the logs. What is established, and what is not?
4. What does Linux permission 600 allow for owner, group and others?
5. Why bind a toy HTTP server to 127.0.0.1 rather than all interfaces?
6. Why should database user input be passed as a parameter rather than concatenated into SQL text?
7. Which two controls would you place at the private archive trust boundary and how would you verify them?
8. An auditor cannot obtain MFA configuration evidence. What is the correct finding until more evidence arrives?
9. How does a hash help verify a file copy, and does it encrypt the file?
10. Before analyzing a log, name three pieces of evidence-handling metadata you should record.
11. If AI asserts a breach exposed personal information but the logs only indicate a sign-in, how should an analyst treat this statement?
12. An authorized vulnerability assessment finds a missing patch. What information belongs in a finding and in the follow-up validation plan?

---

## Self-check key (read after answering)
1. Availability: authorized users cannot access the resource.
2. Alerting is detective; MFA preventive and restoring backup recovery.
3. Recorded login events are established; unauthorized account use and impact remain hypotheses pending corroboration.
4. Owner read/write; group and others have no permissions.
5. Loopback limits the server to local clients instead of exposing it to the network.
6. Parameters keep untrusted data separate from the SQL statement, reducing injection risk.
7. Example MFA + access control; verify authorized login and deny non-authorized access in an approved test environment. Other justified layered controls count.
8. Evidence unavailable; control status unverified, not automatically absent or noncompliant.
9. A matching strong digest supports integrity of the copied bytes; hashing is not reversible encryption.
10. Source, collection time, hash, collector, location and custody are valid; any three suitable details.
11. Unsupported inference; mark unknown and investigate authorized evidence, do not publish it as fact.
12. Affected authorized asset, evidence, impact/likelihood, recommended remediation, owner, and safe validation criteria (e.g. patched version confirmed).
