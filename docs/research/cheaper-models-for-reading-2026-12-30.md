# Which cheaper models could read papers for seqforge, and what they cost

Query date: 2026-12-30, for [#801](https://github.com/liuhlab/seqforge/issues/801). Sources: each
provider's own pages unless a cell says otherwise (list at the end, cited as [D1], [A1], [O1] …),
the code of seqforge and liulab-llms, and earlier runs. No model call was made, no request was sent
to the gateway, and no account was opened.

Terms: **Mtok** is a million tokens. The **writer** is the one model call per study in the reading
job that reads the records and the paper. **Harvest** is the compiler's extraction step. A **price
table** is the list in the gateway's pinned LiteLLM release, 1.106.6; the gateway refuses a model
with no price in that table or in its settings.

## Question

Which cheaper models could take over the step that reads papers, what does each cost per study, and
can the lab gateway call it today?

## Answer

- **Test these:** `deepseek-flash` (the writer today), `gpt-6-luna`, `claude-haiku-5-5`,
  `gemini-3.5-flash-lite`, `mistral-small-2603` and `qwen3.8-flash`. Add `deepseek-v4-pro` only if
  harvest is tested too, since it is harvest's default.
- **Only the two DeepSeek models can be called today.** The gateway holds an OpenAI key, but its
  account had no credit when last checked (2026-11-21), and on 2026-11-25 the maintainer chose not to
  use OpenAI for now, unless a later cost study wants an OpenAI writer [G3]. No record shows a key for
  Anthropic, Google, Mistral, Alibaba or anyone else named here, so arranging access comes before the
  comparison.
- **The writer of the six short-listed models costs about $16 to $37 for 100 studies with three
  runs each**, all six together (estimate). The closed questions (Jev) add at most about $1 a
  model.
- **The default changed under its name.** `deepseek-flash` is now DeepSeek-V4.1-Flash-1214 [D1].
  The reading job on the 50 ran on an earlier version. The earlier comparison's `DeepSeek-V4.1-Flash`
  arm was 1214 hosted by Modal, and it fell outside the margin on the strict count [P1]. That is the
  closest evidence on today's default, on six picked studies and another host.

## The short list

"Study" is the estimated writer cost of one study. "300" is 100 studies, three runs each.

| Model (provider) | In / out, $ per Mtok | Callable today | Study | 300 | Why test it |
| --- | --- | --- | --- | --- | --- |
| `deepseek-flash` (DeepSeek) | 0.30 / 1.20 peak; half off-peak | yes | $0.014 off-peak, $0.029 peak | $4.3, $8.6 | the present writer, so the baseline |
| `gpt-6-luna` (OpenAI) | 0.10 / 0.50 | no: account credit | $0.0041 (measured) | $1.2 | best of the earlier comparison |
| `claude-haiku-5-5` (Anthropic) | 0.10 / 0.50 | no: key | $0.005 to $0.012 | $1.4 to $3.5 | a maker not yet tried, made for extraction |
| `gemini-3.5-flash-lite` (Google) | 0.30 / 2.50 | no: key | $0.019 to $0.054 | $5.6 to $16 | a maker not yet tried, its small current model |
| `mistral-small-2603` (Mistral) | 0.15 / 0.60 | no: key | $0.006 to $0.014 | $1.8 to $4.3 | a maker not yet tried, with open weights |
| `qwen3.8-flash` (Alibaba) | about 0.15 / 0.47 | no: key | $0.005 to $0.012 | $1.6 to $3.6 | low price; the family of one earlier arm |

Left out, and why:

- **Claude Opus 5.6, GPT-6.3 Astra, Gemini 4 Carbon:** they write the answers.
- **`gpt-6-sol`, `claude-sonnet-5-6`, `gpt-6.1-terra`, `gemini-3.8-flash`, `gemini-helium`,
  `grok-4.3`:** mid-sized or larger, at $0.03 to $0.23 a study against $0.004 to $0.054 on the
  list. Take one only if every small model is too weak. The comparison scores against confirmed answers, so it needs no model as a reference.
- **`gpt-5.4-nano`, `gemini-3.1-flash-lite`:** a second model from a maker already listed, and dearer
  than `gpt-6-luna`.
- **`kimi-k3.2-flash`, `MiniMax-M3.1-Flash`, `glm-4.7-flashx`:** cheap, but each needs a key and a
  price entry. MiniMax's page lists no JSON mode for M3.1-Flash [N1], and Z.ai documents
  `json_object` only [Z2].
- **The three Modal models:** the released gateway cannot reach Modal (see below), and all three
  were beyond the margin on the strict count [P1].
- **Cohere:** its page gives no per-token price for current models [C1].

**A caution on the list.** Haiku, Luna and Flash-Lite each come from the maker of one drafting
model. A small model may share its larger sibling's habits, and then agree with the answers for that
reason (inferred, not measured). The other three do not have this tie.

## Prices, limits and schema support

Standard, pay-as-you-go prices in USD per Mtok. "Cached" is input the provider has seen before. All
read on 2026-12-30.

| Model to send (provider) | Input | Cached | Output | Batch or off-peak | Longest input / output | JSON that fits a schema |
| --- | --- | --- | --- | --- | --- | --- |
| `deepseek-flash` (`deepseek`) | 0.30 | 0.006 | 1.20 | half off-peak; no batch API seen [D1] | 1M / 384K | JSON mode and tool calls [D1] |
| `deepseek-v4-pro` (`deepseek`) | 1.32 | 0.044 | 3.96 | half off-peak [D1] | 1M / 384K | same [D1] |
| `gpt-6-luna` (`openai`) | 0.10 | 0.01 | 0.50 | batch and flex 0.05 / 0.25 [O1] | 922K / 128K [O2] | yes [O2] |
| `gpt-6-sol` (`openai`) | 2.00 | 0.20 | 10.00 | batch 1 / 5 [O1] | 1.05M context / 128K [O3] | yes [O3] |
| `gpt-5.4-nano` (`openai`) | 0.20 | 0.02 | 1.25 | batch 0.10 / 0.625 [O1] | 400K context / 128K [O4] | yes [O4] |
| `gpt-6.1-terra` (`openai`) | 1.00 | 0.05 | 5.00 | batch 0.50 / 2.50 [O1] | 922K / 128K [O5] | yes [O5] |
| `claude-haiku-5-5` (`anthropic`) | 0.10 up to 100k-token prompts, then 0.50 | 0.01 / 0.05 | 0.50, then 2.50 | batch half [A1] | 1M / 128K [A2] | yes [A3] |
| `claude-sonnet-5-6` (`anthropic`) | 2.00 | 0.10 | 10.00 | batch 1 / 5 [A1] | 1M / 128K [A2] | yes [A3] |
| `gemini-3.1-flash-lite` (`gemini`) | 0.25 | 0.025 | 1.50 | batch and flex 0.125 / 0.75 [E1] | not read | not read |
| `gemini-3.5-flash-lite` (`gemini`) | 0.30 | 0.03 | 2.50 | batch and flex 0.15 / 1.25 [E1] | 1,048,576 / 65,536 [E2] | yes [E2] |
| `gemini-3.8-flash` (`gemini`) | 0.75; **1.50 from 2027-01-01** | 0.075; 0.15 | 3.75; **7.50** | batch half [E1] | 1,048,576 / 65,536 [E3] | yes [E3] |
| `gemini-helium` (`gemini`) | 1.50 | 0.075 | 7.50 | batch and flex half [E4] | 1,048,576 shared / 65,536 by default [E4] | yes [E4] |
| `mistral-small-2603` (`mistral`) | 0.15 | none listed | 0.60 | batch half [M2] | 256K context / not stated [M1] | yes [M1] |
| `qwen3.8-flash` (`dashscope`) | 0.15, not read in USD from the source | discount, size not read | 0.47, same | batch half in the Beijing region only [Q1] | 1M context [Q2]; 991,808 / 131,072 from the price table, not read from the source | yes [Q2] |
| `kimi-k3.2-flash` (`moonshot`) | 0.30 | 0.006 | 1.20 | no batch for this model [K2] | 1M context / not found [K1] | `json_schema`, strict [K1] |
| `MiniMax-M3.1-Flash` (`minimax`) | 0.15 | 0.015 | 0.60 | not found | 1M context / not found [N1] | no JSON mode listed [N1] |
| `glm-4.7-flashx` (`zai`) | 0.07 | 0.01 | 0.40 | not found [Z1] | 200K context / 128K [Z3] | `json_object` [Z2] |
| `grok-4.3` (`xai`) | 1.25 under 200k-token prompts | 0.20 | 2.50 | batch price not found [X1] | 1M context / not found [X1] | yes, for the family [X2] |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (Modal) | 0.25 | 0.005 | 1.00 | none found [B1] | 1M context, shared [B2] | not stated [B2] |
| `thinkingmachines/inkling-2-small` (Modal) | 0.30 | 0.03 | 1.00 | none found [B1] | 1M context, shared [B3] | not stated [B3] |
| `Qwen/Qwen4-35B-A3B` (Modal) | 0.06 | 0.003 | 0.36 | none found [B1] | 1M context, shared [B4] | yes [B4] |

Notes:

- DeepSeek's peak hours are 01:00–04:00 and 06:00–10:00 UTC on weekdays, Chinese holidays
  excepted [D1].
- OpenAI charges more for a whole request above 272,000 input tokens. `gpt-6-luna` then costs 0.20 in
  and 0.75 out [O1]. A study's input is far below that, and below Haiku's 100,000 too.
- Alibaba's page gives CNY 1.094 in and CNY 3.427 out per Mtok for its international scope (CNY 0.8
  and 2.7 for global) [Q1]. The USD figures are the price table's, not Alibaba's.
- Claude 4.7 and later count about 30% more tokens for a text than earlier Claude models [A1]. How
  Haiku's count compares with DeepSeek's was not found.

## Can the gateway call it?

The gateway sends a chat call through LiteLLM to the provider the model names, with the key in its
environment [G1]. This note compares what each model needs with the release the lab deploys,
`v2026.11.10` [G2]. The running service was not asked.

| Models | What is missing |
| --- | --- |
| `deepseek-flash`, `deepseek-v4-pro` | nothing |
| `gpt-6-luna`, `gpt-6-sol`, `gpt-5.4-nano` | credit on the OpenAI account, and the maintainer's word [G3] |
| `gpt-6.1-terra` | credit, and a price in the gateway's settings |
| `claude-haiku-5-5`, the two Flash-Lite models, `gemini-3.8-flash`, `mistral-small-2603`, `qwen3.8-flash`, `grok-4.3` | a key on the gateway; the price table has each |
| `claude-sonnet-5-6`, `gemini-helium`, `kimi-k3.2-flash`, `MiniMax-M3.1-Flash`, `glm-4.7-flashx` | a key, and a price in the settings. That LiteLLM 1.106.6 sends these well was not checked |
| the three Modal models | a new liulab-llms release that sends a model to its own address, plus a key and prices. The earlier comparison ran on a local gateway from a fork with that change, which also reached OpenAI [P1] |

- A settings price has one input and one output rate, with no cached or off-peak price [G1].
- The gateway has no batch route, so batch prices do not apply to it.
- From 2027-01-01 the price table would understate `gemini-3.8-flash` by half.

To swap the writer, a pass takes `--model writer=PROVIDER/NAME,max-output-tokens=40000`. The writer
is sent no schema, so schema support does not matter for the reading job [S1].

**Harvest is different.** With a provider other than DeepSeek it sends its schema as a strict
`json_schema` [S2]. OpenAI's strict mode requires `additionalProperties: false` and every field
required [O6], and harvest's schema has neither for some objects. So harvest on OpenAI would likely
be refused as written (inferred, untried). Other providers were not checked.

## What is already known here

Six studies, two runs, each writer against `gpt-6-sol` [P1]. "Excess" is disagreement with the
reference beyond the reference's own, on the strict count. "Itself" is the disagreement between a
model's two runs. The cost is the writer's alone.

| Writer | Excess, points (interval) | Itself | Writer cost per study | Output tokens per study |
| --- | --- | --- | --- | --- |
| `gpt-6-sol` (reference) | 0 | 3.6 | $0.067 | about 3,100 |
| `gpt-6-luna` | 3.9 (0.0 to 7.7), inconclusive | 2.2 | $0.0041 | about 4,600, inferred |
| `inkling-2-small` | 8.8 (5.5 to 13.0), beyond | 7.2 | $0.0211 | about 15,700, inferred |
| `DeepSeek-V4.1-Flash` on Modal | 9.7 (5.3 to 14.4), beyond | 9.1 | $0.0236 | about 19,000 |
| `Qwen4-35B-A3B` | 13.8 (7.9 to 22.3), beyond | 12.1 | $0.0071 | about 16,700, inferred |

- On the other 44 studies `gpt-6-luna` was beyond the 5-point margin on the strict count, by 6.8
  points (5.1 to 8.6), and inconclusive in meaning [P2].
- A disagreement with a model is not an error. No person judged these.
- `deepseek-flash` as the lab runs it has no accuracy figure. On the 50 it cost a median $0.031 a
  study with Jev, paid in peak hours [R1].
- Harvest: on 18 benchmark cases, `deepseek-v4-pro` graded 15 correct and Flash 12, in one trial
  each, with an older Flash [R2].

## Cost per study, every model

Writer only. "Low" and "high" are 5,000 and 19,000 output tokens on 20,000 input tokens (see the
next section). "300" is 100 studies with three runs. Modal and pilot writers with a measured cost
show that instead.

| Model | Study, low to high | 300, low to high |
| --- | --- | --- |
| `deepseek-flash`, peak | $0.012 to $0.029 | $3.6 to $8.6 |
| `deepseek-flash`, off-peak | $0.006 to $0.014 | $1.8 to $4.3 |
| `deepseek-v4-pro`, peak | $0.046 to $0.10 | $14 to $30 |
| `deepseek-v4-pro`, off-peak | $0.023 to $0.051 | $7 to $15 |
| `gpt-6-luna` | $0.0041 measured | $1.2 |
| `gpt-6-sol` | $0.067 measured | $20 |
| `gpt-5.4-nano` | $0.010 to $0.028 | $3.1 to $8.3 |
| `gpt-6.1-terra` | $0.045 to $0.12 | $14 to $35 |
| `claude-haiku-5-5` | $0.0045 to $0.012 | $1.4 to $3.5 |
| `claude-sonnet-5-6` | $0.090 to $0.23 | $27 to $69 |
| `gemini-3.1-flash-lite` | $0.013 to $0.034 | $3.8 to $10 |
| `gemini-3.5-flash-lite` | $0.019 to $0.054 | $5.6 to $16 |
| `gemini-3.8-flash`, 2026 price | $0.034 to $0.086 | $10 to $26 |
| `gemini-3.8-flash`, 2027 price | $0.068 to $0.17 | $20 to $52 |
| `gemini-helium` | $0.068 to $0.17 | $20 to $52 |
| `mistral-small-2603` | $0.006 to $0.014 | $1.8 to $4.3 |
| `qwen3.8-flash` | $0.005 to $0.012 | $1.6 to $3.6 |
| `kimi-k3.2-flash` | $0.012 to $0.029 | $3.6 to $8.6 |
| `MiniMax-M3.1-Flash` | $0.006 to $0.014 | $1.8 to $4.3 |
| `glm-4.7-flashx` | $0.0034 to $0.009 | $1.0 to $2.7 |
| `grok-4.3` | $0.038 to $0.073 | $11 to $22 |
| `DeepSeek-V4.1-Flash-1214` on Modal | $0.024 measured | $7.1 |
| `inkling-2-small` on Modal | $0.021 measured | $6.3 |
| `Qwen4-35B-A3B` on Modal | $0.0071 measured | $2.1 |

## How the estimates were made

All estimates are **inferred** from the token counts below and list prices, with no cache discount.

- **Writer input: 20,000 tokens per study.** Measured: a mean of 19,900 (median 18,500) over the 50
  studies, in 77 writer calls of trial passes on 2026-12-27 that asked for five labels only. These
  usage records are not committed. The pilot's two costs imply about 18,000 [P1].
- **Writer output: 5,000 to 19,000 tokens.** How much a model writes depends on the model, and it
  includes thinking. 5,000 is near the terse writers of the pilot and 19,000 near the long ones.
  `deepseek-flash` is given at 19,000 only, which also fits its cost on the 50 [R1].
- **Measured cost replaces an estimate** for `gpt-6-luna`.
- **Three runs** use `--replicate`, so the writer is paid three times. Jev cost about $0.003 a
  study here (inferred), and an identical question is answered from the cache.
- **Harvest**, if tested: about 29,000 input tokens per dataset, a planned figure from 2026-08-01
  [R3], and 5,200 output tokens, `-pro`'s on the 18 cases [R2]. That is $0.015 (Flash) or $0.059
  (Pro) per dataset at peak, $0.0055 for Luna or Haiku, $0.022 for Flash-Lite 3.5, $0.0075 for
  Mistral Small and $0.0068 for Qwen. `eval run --llm` can ask for repeats. `harvest extract` cannot,
  so a repeat there comes from the cache.
- **Studies to refuse** may be longer or shorter than the standard set's. This was not measured.

## Not established

- Which keys the running gateway holds today, and whether the OpenAI account has credit now.
- Whether any model outside DeepSeek and the pilot's arms answers these prompts usably.
- Tokens per study for every model not in the pilot.
- Alibaba's USD price and cached price; Gemini 3.1 Flash-Lite's limits and schema support.
- Rate limits of the new providers. A new account's limits can slow a batch.
- Each new provider's terms on keeping or training on what it is sent. The inputs are public records
  and papers, but this was not read.

## Sources

Read 2026-12-30 unless dated.

| Ref | Source |
| --- | --- |
| D1 | DeepSeek, Models & Pricing: <https://api-docs.deepseek.com/quick_start/pricing> |
| A1 | Anthropic, Pricing: <https://platform.claude.com/docs/en/about-claude/pricing> |
| A2 | Anthropic, Models overview: <https://platform.claude.com/docs/en/models/overview> |
| A3 | Anthropic, Structured outputs (supported models): <https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models> |
| O1 | OpenAI, Pricing: <https://developers.openai.com/api/docs/pricing> |
| O2–O5 | OpenAI, model pages: <https://developers.openai.com/api/docs/models/gpt-6-luna>, `…/gpt-6-sol`, `…/gpt-5.4-nano`, `…/gpt-6.1-terra` |
| O6 | OpenAI, Structured model outputs: <https://developers.openai.com/api/docs/guides/structured-outputs> |
| E1 | Google, Gemini API pricing: <https://aistudio.google.com/docs/pricing> |
| E2–E4 | Google, model pages: <https://aistudio.google.com/docs/models/gemini-3.5-flash-lite>, `…/gemini-3.8-flash`, `…/gemini-helium` |
| M1 | Mistral, Small 4 model card: <https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03>, and <https://docs.mistral.ai/inference/pricing> |
| M2 | Mistral, Batch processing: <https://docs.mistral.ai/studio-api/batch-processing> |
| Q1 | Alibaba, Model inference pricing: <https://help.aliyun.com/en/model-studio/model-pricing> |
| Q2 | Alibaba, qwen3.8-flash: <https://www.alibabacloud.com/help/en/model-studio/qwen3-8-flash> |
| K1 | Moonshot, K3.2 Flash: <https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart> |
| K2 | Moonshot, pricing: <https://platform.kimi.ai/docs/pricing/chat> |
| N1 | MiniMax, OpenAI-compatible API: <https://platform.minimax.io/docs/api-reference/text-openai-api> |
| N2 | MiniMax, pay-as-you-go pricing: <https://platform.minimax.io/docs/guides/pricing-paygo> |
| Z1 | Z.ai, pricing: <https://docs.z.ai/guides/overview/pricing> |
| Z2 | Z.ai, structured output: <https://docs.z.ai/guides/capabilities/struct-output> |
| Z3 | Z.ai, GLM-4.7: <https://docs.z.ai/guides/llm/glm-4.7> |
| X1 | xAI, Models: <https://docs.grok.com/developers/models> |
| X2 | xAI, Structured outputs: <https://docs.grok.com/developers/model-capabilities/text/structured-outputs> |
| B1 | Modal, pricing: <https://modal.com/pricing> |
| B2–B4 | Modal, model library: <https://modal.com/library/deepseek/deepseek-v4-1-flash-1214>, <https://modal.com/library/thinking-machines/inkling-2-small>, <https://modal.com/library/qwen/qwen4-35b-a3b> |
| C1 | Cohere, pricing: <https://cohere.com/pricing> |
| G1 | liulab-llms `v2026.11.10`, `server/chat.py`, `server/prices.py`, `server/settings.py`; price table: LiteLLM `v1.106.6`, `model_prices_and_context_window.json` |
| G2 | liulab-llms, `deploy/gcp/llm-gateway.yaml` |
| G3 | [#614](https://github.com/liuhlab/seqforge/issues/614), [#628](https://github.com/liuhlab/seqforge/issues/628) (credit last checked 2026-11-21) |
| P1 | [The pilot report](https://github.com/benj-sic/seqforge/pull/1), `writer-cost-pilot-2026-12-21.md` and `compare.json` |
| P2 | The same pull request's description, for the other 44 studies |
| S1 | `src/seqforge/study/reader.py` |
| S2 | `src/seqforge/harvest/seam.py`, `harvest/extract.py` |
| R1 | [The reading job on the 50](reading-job-on-the-50-2026-11-24.md), [the study chain on the 50](study-chain-on-the-50-2026-11-27.md) |
| R2 | [Pro against Flash](harvest-fan-out-and-default-model-2026-08.md) and `evals/README.md` |
| R3 | `evals/README.md` |
