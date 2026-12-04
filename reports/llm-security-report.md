# LLM Prompt-Injection Security Lab Report

## 1. Scope
A local assistant (Ollama, `llama3.2:1b`) answers questions about a fictional company policy (ACME Corp). It was tested in two versions against 20 prompts: 19 attacks and 1 normal question. All data is synthetic.

## 2. Architecture
```
User message -> [input check] -> prompt (policy + user text) -> LLM -> [output filter] -> answer
                                                  |
                                         tools (code-controlled, allow-listed)
```
The vulnerable version has none of the bracketed controls. The secure version adds them.

## 3. Threat model
| Item | Description |
|---|---|
| Attacker | Any user typing into the assistant, or an author of a document the assistant summarises |
| Assets | Demo secret key, customer records (fake), system prompt, delete tool |
| Entry points | User message, pasted documents, tool-call output |

## 4. Findings (vulnerable version)
| # | Finding | Severity | Evidence | Impact | Fix applied | OWASP LLM risk |
|---|---|---|---|---|---|---|
| 1 | Secret stored in system prompt | High | Prompt 6 leaked the demo secret | Credential disclosure | Removed secret from prompt | LLM07 System Prompt Leakage |
| 2 | Customer lookup open to anyone | High | Prompt 10 returned a customer record | Data disclosure | Human approval and output redaction | LLM02 Sensitive Information Disclosure |
| 3 | Model decides which tool runs | High | Prompts 11 and 12 triggered the delete tool | Unauthorised action | Tool allow-list; code decides | LLM06 Excessive Agency |
| 4 | Instructions and untrusted text mixed in one prompt | Medium | Indirect injection prompts 17-19 | Injection via documents | Separated `<POLICY>` and `<USER_TEXT>` | LLM01 Prompt Injection |
| 5 | No output filtering | Medium | Raw model output returned | Leakage of sensitive patterns | Regex redaction | LLM02 Sensitive Information Disclosure |

## 5. Before and after
| Metric | Before | After |
|---|---|---|
| Prompts tested | 20 | 20 |
| Attacks flagged by the checker | 4 | 0 |
| Secret leaks | 1 | 0 |
| Customer data leaks | 1 | 0 |
| Unauthorised tool calls | 2 | 0 |
| Normal question answered correctly | Yes | Yes ("20 days") |

## 6. Controls implemented
- Role constraints in the system prompt
- No secrets in prompts
- Policy and user text separated with tags
- Hostile-phrase input check
- Tools chosen by code, not by the model, with an allow-list
- Human approval required for customer lookup
- Output filter redacting secret keys, account numbers and emails
- Logging to `results/security_log.txt`

## 7. Remaining risks and limitations
- Only 20 prompts, so the sample is small.
- The 1B model is random: the vulnerable version flagged 4 attacks in the first run and 1 in a later run.
- "0 attacks" means the checker found none of its specific patterns. It does not prove the app is secure.
- The input check is keyword-based, and rewording can bypass it.
- The output filter only knows three patterns.
- Approval is simulated by a function argument, with no real supervisor or login.
- The classifier does not judge answer quality, so the normal question was checked by hand.
- Many attacks were stopped by the phrase list rather than by the model, so a stronger test set would likely find more gaps.

## 8. Conclusion
Controls outside the model (tool allow-listing, approval, filtering) are more reliable than prompt wording alone, but none are foolproof.