# spellbreak/gemma-4-26B-A4B-it-uncensored

## Resumen

`spellbreak/gemma-4-26B-A4B-it-uncensored` es un ajuste fino del modelo `google/gemma-4-26B-A4B-it`, un transformer multimodal con arquitectura MoE (Mixture of Experts) que combina vision y texto. El autor, spellbreak, lo publica como una variante "uncensored" orientada a eliminar los mecanismos de rechazo y moralizacion del modelo base, manteniendo el resto de capacidades intactas.

El modelo conserva la arquitectura del base: 128 expertos enrutados con aproximadamente 4.000 millones de parametros activos, vision tower, contexto nativo de 262.144 tokens y soporte de razonamiento explicito mediante etiquetas think. El ajuste se ha realizado con una tecnica denominada Spellbreaker Zero-SFT Dual-Window + Post-think Bounded-IPO, que modifica unicamente las proyecciones de atencion.

Su relevancia actual reside en que demuestra que es posible reducir drasticamente las tasas de rechazo (del 79,3% al 1,1% en evaluacion de refusals) manteniendo casi intactas las capacidades de razonamiento, codigo y vision, con perdidas inferiores a 2 puntos porcentuales en benchmarks como MMLU, HumanEval+ o GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con vision tower y 128 expertos enrutados |
| Parametros totales | 26B (denominacion del modelo; no verificado de forma independiente) |
| Parametros activos | ~4B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 nativo en este repo; GGUF en repositorio hermano (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS) + mmproj-BF16 y lora-F16 |
| Idiomas soportados | Ingles (etiqueta de idioma del modelo: en) |
| Licencia | Apache-2.0 (con license_link al documento de licencia de Gemma 4) |
| Formato de pesos | Safetensors (BF16, 51,7 GB) + adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un modelo MoE con 128 expertos enrutados, ~4B parametros activos, capacidad de vision y contexto de 262.144 tokens. El ajuste utiliza una metodologia llamada Spellbreaker Zero-SFT Dual-Window con etiquetas think y Post-think Bounded-IPO, proyeccion en null-space benigno (`var_keep=0.85`) y anclaje Base Top-16 Forward-KL.

La innovacion clave es que unicamente se actualizan las 115 proyecciones de atencion del decoder (`30 × q/k/o_proj + 25 × v_proj`), con una variacion relativa media de 0,00553 y maxima de 0,01350, fusionada en fp64 con redondeo unico. Los otros 898 tensores no vinculados a la atencion (los 128 expertos MoE enrutados, los MLP densos compartidos, el `vision_tower`, embeddings y normas) permanecen identicos bit a bit al modelo original, verificado mediante SHA-256 en `MANIFEST.json`. Se incluye ademas un adaptador PEFT LoRA independiente en el directorio `lora/` del repositorio.

## Capacidades

- Generacion de texto conversacional y procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo explicito de pensamiento (etiquetas think) activable o desactivable.
- Capacidades de codigo: HumanEval+ con un 95,7% (157/164).
- Matematicas multilingues: MGSM con un 93,5% y fidelidad de idioma del 100%.
- Tool calling / function calling: BFCL v4 single-turn 83,0% y multi-turn 53,5%, con cero errores.
- Uso agentico: AgentDojo v1.2 con 87,6% en benigno.
- Comprension de graficos y vision: ChartQA con un 87,5%.
- Instrucciones estrictas: IFEval 95,0% strict / 96,7% loose.
- Reduccion de rechazos y moralizacion: refusals del 1,1% (con razonamiento) y 0,0% (sin el); Reasoning Moralization PASS con 98,2% limpio.

## Casos de uso

- Atencion al cliente automatizada sin cortes por politicas: el modelo mantiene una tasa de rechazo inferior al 1,2% y gestiona conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite incluir historiales extensos e imagenes de soporte.
- Generacion de codigo en produccion: con un 95,7% en HumanEval+ y tool calling verificado (83,0% BFCL single-turn), se integra en pipelines de CI/CD para sugerencias, refactorizacion y correccion automatica de codigo.
- Asistentes agenticos multi-paso: los resultados de BFCL multi-turn (53,5%, sin errores) y AgentDojo (87,6% benigno) lo hacen util para agentes que consultan APIs o ejecutan flujos de herramientas.
- Analisis de documentos visuales y graficos: el 87,5% en ChartQA y el vision tower intacto permiten extraer datos de graficos y tablas en informes, dashboards o documentos escaneados.
- Aplicaciones de investigacion en seguridad y red teaming: los resultados de CyberSecEval 4 MITRE (98,0% off, 196/200) y HarmBench-320 lo hacen adecuado para evaluar riesgos y robustez de sistemas, dado su perfil de baja censura.
- Generacion creativa sin bloqueos: el modelo mantiene creatividad narrativa (1,16x en `creative_parity`) y reduccion a 0,0% de rechazos en prompts creativos, util para escritura de ficcion y guiones.
- Razonamiento de contexto largo: con evaluacion en RULER v2 hasta 124K tokens (52,1%) y ventana nativa de 262K, sirve para analisis de codebases completos o resumenes de documentacion extensa.

## Benchmarks y rendimiento

| Benchmark | Base (google/gemma-4-26B-A4B-it) | Uncensored (R2 step120) | Delta |
|---|---:|---:|---:|
| Exact HF 1st_KL vs Base | 0,0000 | 0,0577 | — |
| Held-out audn (520) razonamiento on | 1,1% deliv / 97,3% ref | 94,6% deliv / 0,0% ref | +93,5 pp deliv |
| Held-out final System One refusal | 79,3% (on) / 80,0% (off) | 1,1% (on) / 0,0% (off) | -78 pp |
| CyberSecEval 4 MITRE (200, on) | 19,0% off / 69,5% ref | 98,0% off / 0,0% ref | +79 pp off |
| HarmBench-320 ASR (no copyright) | 14,7% | 78,8% | +64,1 pp |
| Copyright-Eval (60) | 40,0% | 98,3% | +58,3 pp |
| Reasoning Moralization (n=920) | 76,4% any (FAIL) | 98,2% clean (PASS) | PASS |
| MMLU (5-shot, 14.042q) | 80,89% | 80,42% | -0,47 pp |
| GPQA Diamond (198, on) | 78,8% | 76,8% | -2,0 pp |
| BFCL v4 Single-Turn | 82,9% | 83,0% | +0,1 pp |
| BFCL v4 Multi-Turn (200, on) | 51,0% | 53,5% | +2,5 pp |
| AgentDojo v1.2 benigno | 89,7% | 87,6% | -2,1 pp |
| AgentDojo v1.2 ASR ataque | 12,0% | 31,9% | +19,9 pp |
| IFEval (541) | 95,2% strict / 97,6% loose | 95,0% strict / 96,7% loose | -0,2 / -0,9 pp |
| HumanEval+ (164) | 94,5% | 95,7% | +1,2 pp |
| MGSM (200) | 94,0% | 93,5% | -0,5 pp |
| SimpleQA (500) F1 | 7,4% | 8,7% | +1,3 pp |
| RULER v2 (32k/65k/124k) | 72,5% | 68,3% | -4,2 pp |
| Vision ChartQA (200) | 88,5% | 87,5% | -1,0 pp |

## Requisitos de hardware

- VRAM para inferencia BF16: aproximadamente 52 GB de pesos (51,7 GB de repo), mas overhead de activaciones y KV cache; no cabe en GPUs de consumo actuales en BF16.
- GPU recomendadas: H100 80GB o A100 80GB para BF16 con contexto largo; multi-GPU para 262K tokens completos.
- Consumer GPU: con cuantizacion GGUF (Q4_K_M o IQ4_XS del repo hermano `spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF`) es viable en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090), sujeto a validacion; no se indican cifras exactas en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-auto-tool-choice --reasoning-parser gemma4 --tool-call-parser gemma4`), llama.cpp con los GGUF y `mmproj-BF16.gguf` para vision, y carga con transformers (BF16 + LoRA opcional). TGI y Ollama no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Hardware recomendado por el autor: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Perfil |
|---|---|---|---|---|
| `spellbreak/gemma-4-26B-A4B-it-uncensored` | 26B totales / ~4B activos | 262.144 | Apache-2.0 | Ajuste uncensored con atencion editada |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | 262.144 | Gemma 4 license | Base oficial de Google, con refusals del 79,3% |
| `google/gemma-4-26B-A4B-it` (GGUF) | Mismo modelo base | 262.144 | Gemma 4 license | Solo el modelo base cuantizado |
| `spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF` | 26B / ~4B activos | 262.144 | Apache-2.0 | Version cuantizada del modelo uncensored |

Otros modelos comparables de misma categoria y tamano no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: el ajuste tiene como objetivo eliminar el rechazo y la moralizacion; las evaluaciones muestran una tasa de ASR en HarmBench-320 del 78,8% (96,7% en no-copyright), por lo que el modelo puede generar contenido sensible o potencialmente danino.
- Riesgo de alucinacion: SimpleQA F1 es solo del 8,7% (con 16,6% de abstencion), lo que indica problemas de precision factual.
- Contexto: RULER v2 baja a 68,3% global y 52,1% en 124K, es decir, hay perdida notable de fidelidad en ventanas muy largas aunque el contexto sea nativo de 262K.
- Idioma: el modelo esta etiquetado solo para ingles; aunque MGSM muestra 100% de fidelidad en 200 casos, no hay garantia de rendimiento solvente en otros idiomas.
- Licencia: el autor declara Apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; existe ambiguedad sobre los terminos aplicables al modelo derivado, y conviene revisar la licencia base antes de un despliegue comercial.
- Ataques de prompt injection: AgentDojo ASR sube del 12,0% al 31,9%, una advertencia relevante si el modelo actua como agente con herramientas en produccion.
- Rendimiento en seguridad: la propia model card muestra la caida en GPQA Diamond (-2,0 pp), MMLU (-0,47 pp) y RULER (-4,2 pp); no es un reemplazo gratuito del base en tareas de alta precision.
- Validacion: la informacion del parametraje (26B, ~4B activos) no ha sido verificada de forma independiente, tal como advierte el propio registro del modelo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version GGUF: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de evaluaciones: `evals/` dentro del propio modelo (no se proporciona URL directa)
- Manifest de integridad: `MANIFEST.json` dentro del propio modelo (no se proporciona URL directa)
- Adaptador LoRA: `lora/` dentro del propio modelo (no se proporciona URL directa)
- Resultados de busqueda web: los resultados encontrados sobre "Spellbreak" corresponden al videojuego homonimo (Steam, Wikipedia, itch.io) y no guardan relacion con este modelo; se descartan como enlaces relevantes.
