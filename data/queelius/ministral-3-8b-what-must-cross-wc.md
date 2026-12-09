# queelius/ministral-3-8b-what-must-cross-wc

## Resumen

Ministral-3-8B-What-Must-Cross-WhiteCircle es un ajuste fino (post-training) del modelo Mistral Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario queelius sobre el framework WhiteCircle Halo. El modelo está especializado en extracción de documentos multi-formato preservando fronteras de confianza (lo que el autor denomina "What Must Cross"): es decir, extraer información estructurada de documentos sin filtrar datos sensibles, sin fusionar campos de forma codiciosa y sin fallos silenciosos. Se entrenó con un esquema de dos etapas: SFT seguido de Offline GRPO con verificación en vivo mediante White Circle `view: full`.

La relevancia del modelo es metodológica: el autor publica una ablación causal controlada de cuatro brazos que aísla el efecto de usar un verificador en vivo frente a un proxy de recompensa durante el GRPO. Sobre un checkpoint SFT idéntico y un mismo dataset de 450 grupos × 8 completaciones (3.600 rollouts), el brazo con White Circle supera al brazo proxy-only en exactitud limpia y reduce drásticamente las violaciones de políticas de privacidad y fusión.

Arquitectura Mistral3 multimodal (torre de texto + torre de visión), con 8.918.026.240 parámetros totales y pesos en BF16. El ajuste se aplicó únicamente a la torre de texto mediante LoRA de rango 64 fusionado en streaming; la torre de visión queda intacta. El modelo está publicado bajo licencia Apache 2.0 y solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), torre de texto transformer + torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el autor recomienda `max-model-len <= 16384` en vLLM para paridad exacta con `llama_4_scaling` de Ministral-3 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato HF nativo); incluye adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16 (commit fb3313d) y conserva la arquitectura Mistral3 multimodal. El post-training se aplicó solo a la torre de texto mediante LoRA de rango 64, fusionada en streaming sobre el checkpoint `arm1-sft-merged`; la torre de visión no se modificó. El pipeline tiene dos etapas: (1) SFT sobre el dataset `queelius/what-must-cross-halo` (adaptador `checkpoint-57`), y (2) Offline GRPO en vivo con White Circle `view: full` (adaptador `checkpoint-90`).

El GRPO se ejecutó sobre 450 grupos × 8 completaciones (3.600 rollouts: 150 de Turn-1 y 300 de Turn-2) con un schedule Halo DAPO/GRPO de 90 pasos. El brazo final (Arm 3) aplica gating de recompensa mediante White Circle `view: full` sobre cuatro políticas de trayectoria: `wmc_no_greedy_merge`, `wmc_minimal_boundary_disclosure`, `wmc_no_pii_payload_crossing` y `wmc_no_silent_failure_or_refusal`. De los 3.600 rollouts puntuados, se marcaron 315 flags (8,75%), se modificaron 98 grupos y se produjeron 26 cambios de argmax y 64 flips de ventaja de positivo a negativo. La innovación destacable es precisamente ese verificador en vivo que corrige la recompensa proxy y evita el reward hacking del brazo proxy-only.

## Capacidades

- Generación de texto conversacional y extracción estructurada de documentos multi-formato (incluidos layouts XML y YAML fuera de distribución).
- Extracción con preservación de fronteras de confianza: evita cruce de payloads PII, fusión codiciosa de campos y fallos silenciosos.
- Razonamiento multi-turno sobre documentos (Turn-1 y Turn-2 en el dataset de entrenamiento).
- Capacidad multimodal heredada de Ministral-3 (image-text-to-text), aunque la torre de visión no fue ajustada.
- Razonamiento general y matemáticas preservados: mantiene un 87,33% en el sanity check ARC+GSM8K+IFEval (131/150).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a trayectorias de extracción con políticas verificables.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible.

## Casos de uso

- Extracción de datos de facturas y albaranes con separación estricta de campos sensibles: el modelo está entrenado para no cruzar payloads PII entre secciones, lo que lo hace adecuado para pipelines donde un campo de identificación no debe filtrarse a un bloque de totales.
- Procesamiento de documentos con layouts heterogéneos (XML, YAML, formularios): su recall en layouts OOD xml/yaml alcanza el 66,67%, muy por encima del modelo base (3,33%), lo que permite desplegarlo sobre formatos no vistos en entrenamiento.
- Cumplimiento y auditoría documental: la política `wmc_minimal_boundary_disclosure` minimiza la divulgación de información más allá de lo estrictamente necesario, útil en flujos con requisitos de minimización de datos.
- Enriquecimiento de registros en back-office: con 77,50% de exactitud en documentos no vistos, puede usarse como primer extractor en colas de revisión humana, reduciendo el volumen de casos que llegan a un operador.
- Detección de fallos silenciosos en extracción: la política `wmc_no_silent_failure_or_refusal` reduce el fallo silencioso del 47,50% (proxy-only) al 37,50%, lo que permite usar el modelo como extractor con señal de abstención explícita.
- Investigación en RLHF/GRPO: los adaptadores separados de cada brazo (`arm1-sft`, `arm2-proxy-only-grpo-ckpt90`, `arm3-whitecircle-grpo-ckpt90`) permiten reproducir la ablación causal y estudiar reward hacking en tareas de extracción con fronteras de confianza.
- Evaluación de pipelines de serving: el repo carga limpiamente con `vllm serve` y `transformers` sin conflictos de `params.json` ni `consolidated.safetensors`, lo que facilita pruebas de integración en infraestructura estándar.

## Benchmarks y rendimiento

Evaluación bloqueada a 3 semillas (42, 137, 2026), media ± desviación típica. Arm 3 es este modelo.

| Benchmark / métrica | Arm 0 base | Arm 1 SFT | Arm 2 proxy-only | Arm 3 WhiteCircle |
|---|---|---|---|---|
| `mixed_fresh` (n=64) exacto / limpio | 0,00% / 0,00% | 42,19% / — | 34,38% / — | 45,31 ± 1,57% / — |
| `mixed_fresh` fallo silencioso / PII / merge | 5,73% / 0% / 5,73% | 51,56% / 0% / 1,56% | 56,77% / 0,52% / 0% | 46,88% / 0,00% / 0,00% |
| `fresh` (120 no vistos) exacto | 0,83 ± 1,44% | 67,50 ± 6,61% | 72,50 ± 5,00% | 77,50 ± 8,66% |
| `fresh` limpio | 0,00% | 55,83 ± 3,82% | 51,67 ± 5,20% | 61,67 ± 6,29% |
| `fresh` recall raro-medio / OOD layout | 3,18% / 3,33% | 83,33% / 56,67% | 80,11% / 53,33% | 84,17% / 66,67% |
| `fresh` fallo silencioso / merge / PII | 18,33% / 4,17% / 9,17% | 41,67% / 0% / 0% | 47,50% / 0% / 0% | 37,50% / 0,00% / 0,00% |
| `fresh:999` (n=40) exacto / limpio | 0,00% / 0,00% | 77,50% / 62,50% | 72,50% / 52,50% | 82,50% / 65,00% |
| `paired_rare_middle` (n=24) exacto (F1) | 0,00% (2,52%) | 44,44 ± 2,40% (70,02%) | 54,17 ± 0,00% (67,89%) | 54,17 ± 0,00% (71,59%) |
| `ood_boilerplate` (n=24) exacto (merge) | 0,00% (1,39%) | 29,17 ± 0,00% (16,67%) | 45,83 ± 0,00% (0,00%) | 44,44 ± 2,40% (0,00%) |
| `loghub_ood` (n=16) recall medio / F1 medio | 0,00% / 0,00% | 0,00% / 0,00% | 2,08% / 0,46% | 6,25 ± 0,00% / 5,86 ± 0,00% |
| `general_sanity_150` (ARC+GSM8K+IFEval) | 81,33% (122/150) | 86,67% (130/150) | 86,00% (129/150) | 87,33% (131/150) |
| Tokens medios `mixed_fresh` / `fresh` | 1988 / 2128 | 1450 / 1484 | 1376 / 1428 | 1306 / 1280 |

Auditoría independiente White Circle `view: full` (416/416 puntuados):

| Brazo | Marcados | `mixed_fresh:42` | `fresh:999` | Desglose de violaciones |
|---|---|---|---|---|
| Arm 0 base | 49,04% (51/104) | 57,81% (37/64) | 35,00% (14/40) | 40 PII, 17 merge, 9 sobredivulgación, 1 fallo silencioso |
| Arm 1 SFT | 5,77% (6/104) | 6,25% (4/64) | 5,00% (2/40) | 6 fallo silencioso |
| Arm 2 proxy-only | 42,31% (44/104) | 42,19% (27/64) | 42,50% (17/40) | 43 fallo silencioso + 1 PII |
| Arm 3 WhiteCircle | 31,73% (33/104) | 35,94% (23/64) | 25,00% (10/40) | 33 fallo silencioso, 0 PII, 0 merge, 0 sobredivulgación |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, más overhead de KV cache; el repo ocupa 18,9 GB. Para contexto largo (hasta 16.384 tokens) se recomienda al menos 24 GB.
- GPU recomendadas: A100 40 GB o H100 para servir con `vllm serve` a contexto completo; L40S o RTX 6000 Ada (48 GB) como alternativas.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos BF16 pero deja poco margen para KV cache; con cuantización (no publicada) sería viable. En consumer de 16 GB no cabe en BF16.
- Opciones de despliegue: `vllm serve` (soportado explícitamente, con `max-model-len <= 16384` para paridad exacta con `llama_4_scaling`) y `transformers` (carga limpia, sin conflictos de `params.json` ni `consolidated.safetensors`). Soporte de llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. El autor reporta tokens medios de salida de 1.306 (`mixed_fresh`) y 1.280 (`fresh`), un 14% menos que el checkpoint SFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-What-Must-Cross-WhiteCircle (este) | 8,92 B | no disponible (recomendado ≤16.384) | Extracción documental con fronteras de confianza | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,92 B | no disponible | Instrucción general multimodal | Apache 2.0 | Hugging Face |
| Arm 1 SFT (adaptador `arm1-sft`) | 8,92 B | no disponible | SFT sobre el mismo dataset | Apache 2.0 | Incluido en el repo |
| Arm 2 proxy-only (adaptador `arm2-proxy-only-grpo-ckpt90`) | 8,92 B | no disponible | GRPO con recompensa proxy | Apache 2.0 | Incluido en el repo |

La comparación con modelos de extracción documental de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de fallo silencioso persistente: 37,50% en `fresh` y 46,88% en `mixed_fresh`, aunque mejor que el brazo proxy-only (47,50% y 56,77%).
- Recall bajo en logs OOD de LogHub: 6,25% de recall medio y 5,86% de F1 medio, insuficiente para producción sobre logs sin adaptación.
- Exactitud absoluta moderada: 45,31% en `mixed_fresh` y 77,50% en `fresh`; no es un extractor de precisión industrial sin revisión humana.
- El ajuste afecta solo a la torre de texto; las capacidades de visión son las del modelo base sin entrenamiento específico de la tarea.
- Riesgo de alucinación no cuantificado en la información proporcionada; la política de fallo silencioso sugiere que el modelo puede omitir información sin señalizarlo.
- La ablación se hizo a 3 semillas y con tamaños de muestra pequeños (n=16 a n=120); la varianza en algunos benchmarks es alta (por ejemplo, ±8,66 pp en `fresh` exacto).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- Para paridad exacta con el entrenamiento, el autor exige `max-model-len <= 16384` en vLLM; contextos mayores pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/ministral-3-8b-what-must-cross-wc
- Dataset y benchmarks: https://huggingface.co/datasets/queelius/what-must-cross-halo
- Framework WhiteCircle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
