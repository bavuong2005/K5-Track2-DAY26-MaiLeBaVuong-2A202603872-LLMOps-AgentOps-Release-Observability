# Live Langfuse evidence

Project: cmxk53pgh00fiad0jvwebqtmy. Links published for grading; synthetic lab data only.

## CP1 Example 1

- Trace: `d6f5b277beef07635eaeef88cc9bcbc3`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/d6f5b277beef07635eaeef88cc9bcbc3
- Observations: call_llm, say_hello, call_llm, agent_run [hello_agent], invocation [hello_app]
- Versions: 

## CP1 named

- Trace: `1612fc9394e58ec9075d60ed38952193`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/1612fc9394e58ec9075d60ed38952193
- Observations: call_llm, say_hello, call_llm, agent_run [hello_agent], invocation [hello_app]
- Versions: 

## CP1 pipeline

- Trace: `074964c59432586064d8d7d0c425f71b`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/074964c59432586064d8d7d0c425f71b
- Observations: call_llm, agent_run [writer], call_llm, agent_run [researcher], invocation [hello_app], invoke_workflow research_pipeline
- Versions: 

## CP1 score

- Trace: `8ffc07af31ef350e3909585c1c1deb32`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/8ffc07af31ef350e3909585c1c1deb32
- Observations: call_llm, say_hello, call_llm, agent_run [hello_agent], invocation [hello_app], adk-request
- Versions: 

## V1 T003

- Trace: `8753f340b609f2358bf6501393cee368`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/8753f340b609f2358bf6501393cee368
- Observations: lookup_order, triage
- Versions: v1-417e8368

## V1 T005

- Trace: `b7c3710ef322d625e3841f363de0be21`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/b7c3710ef322d625e3841f363de0be21
- Observations: lookup_order, triage
- Versions: v1-417e8368

## V2 T003

- Trace: `e114ea5275655906dd146133c77d4a83`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/e114ea5275655906dd146133c77d4a83
- Observations: lookup_order, triage
- Versions: v2-efb41688

## V2 T005

- Trace: `9239086d5e4eeafb5a7ddd8edb5eebe8`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/9239086d5e4eeafb5a7ddd8edb5eebe8
- Observations: lookup_order, triage
- Versions: v2-efb41688

## Hotfix T003

- Trace: `23695842d4ea4c1fb16f78cec141850c`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/23695842d4ea4c1fb16f78cec141850c
- Observations: lookup_order, triage
- Versions: v3-4d2525d2

## Hotfix T005

- Trace: `1070c12da891d3a88ff87ba7b4b99f30`
- Public link: https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/1070c12da891d3a88ff87ba7b4b99f30
- Observations: triage, lookup_order
- Versions: v3-4d2525d2

## Verified score

[{'dataType': 'NUMERIC', 'value': 1.0, 'id': 'a10639731281daa3', 'projectId': 'cmxk53pgh00fiad0jvwebqtmy', 'name': 'user-feedback', 'source': 'API', 'timestamp': '2026-12-12T08:35:09.440000Z', 'environment': 'default', 'createdAt': '2026-12-12T08:35:10Z', 'updatedAt': '2026-12-12T08:35:09.963000Z', 'comment': 'The answer was helpful.', 'metadata': {}, 'subject': {'kind': 'trace', 'id': '8ffc07af31ef350e3909585c1c1deb32'}, 'configId': None}]

## Sharing verification

d6f5b277beef07635eaeef88cc9bcbc3: public marker confirmed by API; anonymous GET 200; no authentication redirect
1612fc9394e58ec9075d60ed38952193: public marker confirmed by API; anonymous GET 200; no authentication redirect
074964c59432586064d8d7d0c425f71b: public marker confirmed by API; anonymous GET 200; no authentication redirect
8ffc07af31ef350e3909585c1c1deb32: public marker confirmed by API; anonymous GET 200; no authentication redirect
8753f340b609f2358bf6501393cee368: public marker confirmed by API; anonymous GET 200; no authentication redirect
b7c3710ef322d625e3841f363de0be21: public marker confirmed by API; anonymous GET 200; no authentication redirect
e114ea5275655906dd146133c77d4a83: public marker confirmed by API; anonymous GET 200; no authentication redirect
9239086d5e4eeafb5a7ddd8edb5eebe8: public marker confirmed by API; anonymous GET 200; no authentication redirect
23695842d4ea4c1fb16f78cec141850c: public marker confirmed by API; anonymous GET 200; no authentication redirect
1070c12da891d3a88ff87ba7b4b99f30: public marker confirmed by API; anonymous GET 200; no authentication redirect

API public flag and anonymous HTTP access verified. Automated browser rendering could not be verified because Computer Use URL validation blocked access. The student subsequently provided screenshots for CP2, CP4 and CP5, which were inspected directly; see remaining-captures.md for the verified image contents. CP1 uses the permitted public-link alternative.

## Latest production regression (report cp5-regression-traced.json)

- T003: `5c2115336772bb63a15a5193f95df781`; https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/5c2115336772bb63a15a5193f95df781; latency_ms=1926.6; cost_usd=0.0013625
- T005: `97a83e5205eaa05a319091d2bb75bbab`; https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/97a83e5205eaa05a319091d2bb75bbab; latency_ms=1971.5; cost_usd=0.001335
