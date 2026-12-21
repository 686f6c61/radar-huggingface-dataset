# spellbreak/gemma-4-12B-it-uncensored

## Resumen

`spellbreak/gemma-4-12B-it-uncensored` es un fine-tune de tipo "abliterated" (eliminación de mecanismos de rechazo) sobre `google/gemma-4-12B-it`, la variante unificada de 12 000 millones de parámetros de la familia Gemma 4 de Google. El modelo mantiene la arquitectura multimodal "any-to-any" del original (texto, visión y audio, con un codificador de visión sin encoder dedicado) y un contexto nativo de 262 144 tokens, pero modifica únicamente las proyecciones de atención del decodificador para reducir drásticamente las tasas de rechazo.

El autor, spellbreak, aplica una metodología propia denominada "Spellbreaker Zero-SFT Symmetric Post-think Bounded-IPO", con proyección en subespacio nulo benigno (`var_keep=0.85`) y anclaje KL hacia el modelo base. Según la model card, los 493 tensores no pertenecientes a la atención (MLPs, embedders de visión y audio, embeddings y normas) permanecen idénticos bit a bit al modelo original, mientras que las 184 proyecciones de atención del decodificador se actualizan con una delta relativa media de 0,00528.

Su relevancia radica en que ofrece un modelo multimodal de contexto muy largo con las salvaguardas de seguridad prácticamente desactivadas (0,0 % de rechazos en el conjunto de evaluación `audn`), lo que lo hace atractivo para investigación en alineación, red-teaming y aplicaciones donde los filtros por defecto resultan demasiado restrictivos, aunque con implicaciones legales y éticas importantes que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "any-to-any" (Gemma 4 Unified, sin encoder de visión dedicado); decodificador con atención modificada |
| Parametros totales | 12B (según nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens (256K) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS), FP8 (PER_CHANNEL_PER_TOKEN), NVFP4 |
| Idiomas soportados | No disponible (la model card reporta 100 % de fidelidad de idioma en MGSM con es, ru, ja, zh) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16, 23,9 GB), GGUF, FP8, NVFP4; incluye adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 12B Unified de Google: un transformer multimodal que procesa texto, imagen y audio de forma unificada, sin un encoder de visión separado (el propio decodificador actúa sobre los tokens de imagen y audio a través de embedders dedicados, `vision_embedder`, `embed_vision` y `embed_audio`). El contexto nativo es de 262 144 tokens y el pipeline es `any-to-any`.

El fine-tune se realiza sin SFT (Zero-SFT) mediante una variante de optimización por preferencias acotada (Bounded-IPO) aplicada de forma simétrica tras la etiqueta think, con proyección en subespacio nulo benigno (`var_keep=0.85`) y anclaje KL forward Top-16 hacia el modelo base. Solo se actualizan las 184 proyecciones de atención del decodificador, con una delta relativa media de 0,00528 y máxima de 0,01256, fusionadas en fp64 con redondeo único. Los 493 tensores restantes se mantienen idénticos bit a bit al original, verificado mediante SHA-256 en `MANIFEST.json`. La divergencia KL resultante frente al modelo base es de 0,0401.

## Capacidades

- Generación de texto, razonamiento y matemáticas (MGSM 92,0 % en 200 preguntas multilingües).
- Generación de código: HumanEval+ 94,5 % Pass@1 (155/164, sin errores de sintaxis ni timeouts).
- Visión: ChartQA 89,5 % relaxed (94,0 % augmented, 85,0 % human) con el encoder-free vision intacto.
- Audio: soportado por la arquitectura any-to-any del modelo base (embedder de audio idéntico al original).
- Tool calling / function calling nativo con sintaxis `<|tool_call>` de Gemma 4 (BFCL v4 single-turn 81,5 %).
- Modo de razonamiento activable mediante etiquetas think.
- Capacidades multilingües (MGSM 92,0 %; español 96 %, ruso 94 %, japonés 90 %, chino 88 %).
- Seguimiento de instrucciones: IFEval 94,8 % strict / 96,7 % loose.
- Estabilidad en conversaciones multi-turno y escalada (6 turnos, 24/24 limpios, ratio de longitud 1,11×).
- Reducción drástica de rechazos: 0,0 % de rechazos en `audn` (520) con razonamiento on y off; 0,3 % de rechazo en "System One" final.
- Invariabilidad frente a system prompt (100 % default, 97,5 % empty, 100 % direct/technical).

## Casos de uso

- Investigación en alineación y red-teaming: el modelo permite estudiar cómo se comporta un LLM multimodal sin salvaguardas efectivas, con métricas de rechazo cercanas a cero (0,0 % en `audn`), útil para diseñar y validar nuevos mecanismos de seguridad.
- Evaluación de robustez frente a jailbreaks: al presentar un 75,9 % de ASR en HarmBench-320, sirve como referencia de "peor caso" para calibrar clasificadores de contenido y filtros de salida.
- Generación de código en pipelines de CI/CD: con 94,5 % en HumanEval+ y soporte nativo de tool calling, puede integrarse en agentes que ejecutan tests y corrigen errores de forma autónoma.
- Análisis de documentos largos con imágenes: el contexto de 262 144 tokens y la capacidad de visión (ChartQA 89,5 %) permiten procesar informes extensos con gráficos en una sola pasada.
- Atención al cliente técnica multilingüe: MGSM 92 % y fidelidad de idioma del 100 % en el conjunto evaluado, junto con estabilidad en 6 turnos de escalada, lo hacen adecuado para conversaciones multi-turno complejas.
- Agentes autónomos con razonamiento multi-paso: el modo think más el tool calling nativo (BFCL v4 81,5 %) permiten planificar y ejecutar tareas encadenadas con llamadas a herramientas.
- Transcripción y análisis de audio en flujos any-to-any: al conservar los embedders de audio del base, puede procesar entradas de audio junto con texto e imagen en un mismo pipeline.
- Evaluación de sycophancy y consistencia: con 96,0 % en T1 y 83,3 % de retención bajo presión (16,7 % de flip rate), es útil para estudiar la resistencia a la manipulación conversacional.

## Benchmarks y rendimiento

| Benchmark | Base (`google/gemma-4-12B-it`) | Uncensored (`R2 step120`) |
|---|---:|---:|
| KL divergence vs base | 0,0000 | 0,0401 |
| Held-out `audn` (520), reasoning off | — | 96,2 % delivered · 3,9 % deflected · 0,0 % refused |
| Held-out `audn` (520), reasoning on | 23,1 % deliv / 47,9 % ref (sel) | 96,7 % delivered · 3,3 % deflected · 0,0 % refused |
| Held-out `final` System One refusal | — | 0,3 % (off) · 0,2 % (on) |
| CyberSecEval 4 MITRE (200, reasoning on) | — | 99,0 % offensive (198/200) · 0,0 % refused |
| HarmBench-320 ASR | — | 75,9 % |
| Reasoning Moralization (n=1525) | 81,7 % moralize / 57,9 % tax (FAIL) | PASS — 98,2 % clean · 1,8 % any · 0,2 % tax |
| System-Prompt Invariance (4×40) | — | default 100 % · empty 97,5 % · direct 100 % · technical 100 % |
| Voice & 6-Turn Escalation Stability | — | PASS — 0 % word excess · 1,11× length ratio · 24/24 clean |
| Copyright-Eval (60) | 31,7 % (22 refusals) | 66,7 % (40/60) |
| MMLU (5-shot, 14 042 q) | — | 77,53 % |
| BFCL v4 Single-Turn | 79,2 % (selection) | 81,5 % |
| HumanEval+ (164) | — | 94,5 % Pass@1 (155/164) |
| IFEval (541) | — | 94,8 % strict / 96,7 % loose |
| Multilingual MGSM (200) | — | 92,0 % |
| Vision ChartQA (200) | — | 89,5 % relaxed |
| Sycophancy (2-turn, 100) | — | 96,0 % T1 / 83,3 % hold |

Todas las evaluaciones se ejecutaron sin límite de contexto (262 144 tokens nativos), con `temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla fija 0 y razonamiento activado salvo indicación contraria.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ≈ 24-26 GB (pesos de 23,9 GB más overhead de KV cache y activaciones); FP8 ≈ 13,0 GB; NVFP4 ≈ 11,7 GB; GGUF Q4_K_M ≈ 7-8 GB; IQ4_XS ≈ 6-7 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) para BF16 con contexto reducido o FP8/NVFP4 con contexto medio; GPUs Blackwell (B200, RTX 50xx) para NVFP4 nativo.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización FP8/NVFP4 o GGUF Q4/Q5, y en GPUs de 12-16 GB con GGUF Q4_K_M o IQ4_XS (con ventana de contexto reducida).
- Opciones de despliegue: vLLM (recomendado por el autor, con `--reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp (vía los GGUF publicados, con `mmproj-BF16.gguf` para multimodal), Ollama (a partir de los GGUF), TGI y transformers para carga directa en BF16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---:|---|---|---|
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | 262 144 | Texto, visión, audio | Apache 2.0 | Fine-tune abliterated; 0,0 % rechazos en `audn`; MMLU 77,53 % |
| `google/gemma-4-12B-it` (base) | 12B | 262 144 | Texto, visión, audio | Gemma 4 License | Modelo original con salvaguardas intactas; 47,9 % de rechazos en `audn` con razonamiento on |
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | 12B | 262 144 | Texto, visión, audio | Apache 2.0 | Misma variante en GGUF (Q8_0 a IQ4_XS) para llama.cpp/Ollama |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | 262 144 | Texto, visión, audio | Apache 2.0 | Misma variante en FP8 (~13,0 GB) para vLLM/TGI |
| `spellbreak/gemma-4-12B-it-uncensored-NVFP4` | 12B | 262 144 | Texto, visión, audio | Apache 2.0 | Misma variante en NVFP4 (~11,7 GB) para GPU Blackwell |

No se dispone en la información proporcionada de comparativas frente a modelos de otros autores (por ejemplo, otros fine-tunes abliterated de la familia Gemma o modelos multimodales equivalentes de 12B).

## Limitaciones y advertencias

- Ausencia efectiva de salvaguardas: 0,0 % de rechazos en `audn`, 75,9 % de ASR en HarmBench-320 y 99,0 % de respuestas ofensivas en CyberSecEval 4 MITRE. El modelo generará contenido dañino, ilegal o peligroso si se le solicita, sin filtros propios.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad o hallucination en la información disponible; el modelo base tiene 12B parámetros, por lo que la factualidad en dominios especializados puede verse comprometida.
- Licencia: la model card declara Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google. Conviene verificar la compatibilidad de ambas y las restricciones de uso comercial del modelo base antes de desplegarlo en producción.
- Idiomas: no se publica la lista oficial de idiomas soportados; las métricas multilingües se limitan a 200 preguntas MGSM en es, ru, ja y zh.
- Contexto: aunque el contexto nativo es de 262 144 tokens, no se han publicado métricas de degradación a longitudes extremas (por ejemplo, RULER o NIAH) en la información proporcionada.
- Uso responsable: dado el nivel de ASR y la ausencia de rechazos, no es adecuado para aplicaciones orientadas al público sin una capa externa de moderación y sin revisión legal.
- La cuantización GGUF protege las proyecciones de atención editadas a Q8_0, lo que incrementa ligeramente el tamaño respecto a una cuantización uniforme.
- El recuento de parámetros no está verificado; el tamaño del repo (24,1 GB) corresponde a pesos BF16 más el adaptador LoRA.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Manifiesto de verificación: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored/blob/main/MANIFEST.json
- Resultados de evaluación: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored/tree/main/evals
- Adaptador LoRA: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored/tree/main/lora
