# nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink es un modelo multimodal denso de 27.854.794.240 parámetros (etiquetado como 30B), desarrollado por el usuario nerkyor como post-entrenamiento sobre el checkpoint base `meta-models/Muse-Glimmer-1.5-30B`. Está orientado a razonamiento, ingeniería de software y generación de código, con un énfasis explícito en la eficiencia del razonamiento: la variante "EfficientThink" reduce el consumo de tokens de cadena de pensamiento un 37,5 % (de 3.181.216 a 1.988.512 tokens en 798 ítems de evaluación) manteniendo o mejorando las puntuaciones.

El modelo parte de un backbone de texto denso de 30B con 39 capas de atención de ventana deslizante (SWA, ventana de 2048, RoPE) y 13 capas de atención global completa (NoPE, theta=0), GQA 16:1 (32 cabezas Q / 2 KV × 128), Output Sigmoid Gate, QK-Norm sin parámetros, Logit Softcapping de 20,0 y una torre de visión multimodal congelada de 50 capas. El post-entrenamiento se realizó con RLOO (reinforcement learning con optimización de ventaja) en dos etapas, con una etapa 1 de shaping mediante triple-gate y una etapa 2 con π_ref re-anclado a `s1_r08`.

Su relevancia actual radica en la combinación de rendimiento alto en código (LiveCodeBench 96/100) con un empaquetado de cuantizaciones exhaustivo (nueve niveles, desde BF16 hasta GGUF Q3_LynnStyle de 12,865 GiB) que permite ejecutar el modelo en GPUs de consumo de 16 GB y 24 GB, con drafters especulativos DFlash-2 incluidos y un `mmproj` de visión en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal; 39 capas SWA (ventana 2048, RoPE) + 13 capas de atención global completa (NoPE, theta=0); GQA 16:1 (32 Q / 2 KV × 128); Output Sigmoid Gate; QK-Norm sin parámetros; Logit Softcapping 20.0; torre de visión congelada de 50 capas |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 102.400 tokens (ventana de evaluación indicada en la model card); el repositorio menciona guías de contexto 256K-500K en GPUs de 16 GB |
| Tipos de cuantizacion | BF16, FP8 (block128), INT8 (w8a8, compressed-tensors), NVFP4-W4A16, NVFP4-W4A4, GGUF (Q8_0, Q4_K_M, Q4_LynnStyle 5.136 bpw, Q3_LynnStyle 3.964 bpw), MLX; calibración con imatrix de 256 chunks y método cholesky-hessian |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX, compressed-tensors; incluye drafters DFlash-2 en BF16, Q8_0 y Q4_K_M, y mmproj de visión BF16 (3,60 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina atención de ventana deslizante en 39 de las 52 capas totales con atención global completa sin codificación posicional (NoPE, theta=0) en las 13 restantes, un patrón híbrido que reduce el coste de atención en contexto largo manteniendo capacidad de recuperación global. El ratio GQA de 16:1 (32 cabezas de consulta frente a 2 de clave/valor con dimensión 128) reduce drásticamente el tamaño de la caché KV, lo que explica la viabilidad de contextos de 102.400 tokens en GPUs de 16 GB. Sobre el backbone de texto se acopla una torre de visión congelada de 50 capas para tareas image-text-to-text.

El post-entrenamiento se realizó con RLOO (REINFORCE Leave-One-Out) en dos etapas. La etapa 1 aplicó shaping con triple-gate (`--traj-mean-loss`) para comprimir las trayectorias de razonamiento; la etapa 2 re-ancló la política de referencia π_ref al checkpoint `s1_r08` y aplicó RLOO on-policy. El resultado es el checkpoint campeón `s2_r04`. La evaluación de paridad se hizo en BF16 puro con semilla 20260519, `reasoning_effort=xhigh`, ventana de 102.400 y tope de generación de 94.208 tokens en sandbox aislado SafeProc. Como innovaciones destacables, el repositorio incluye decodificación especulativa con drafters DFlash-2 (BF16, Q8_0 y Q4_K_M) y cuantizaciones calibradas con imatrix homólogo de 256 chunks y protección de las 13 capas NoPE y de `attn_gate/QKV` en Q4_K–Q6_K.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento con etiquetas think, con modo de esfuerzo de razonamiento configurable (`reasoning_effort=xhigh` en las evaluaciones).
- Generación de código y algoritmia competitiva: LiveCodeBench 96/100 en BF16.
- Razonamiento matemático y científico: AIME 2026 Avg@4 119/120 (99,17 %), GPQA Diamond 181/198 (91,41 %), MMLU 454/500 (90,80 %).
- Multimodal image-text-to-text mediante torre de visión congelada de 50 capas, con `mmproj` en BF16 incluido en el paquete GGUF.
- Compresión de cadena de pensamiento ("EfficientThink"): reducción del 37,5 % de tokens de razonamiento con 0/918 truncamientos en el tope de 94K.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints y pipeline `image-text-to-text`; el repositorio está marcado como `endpoints_compatible` y `conversational`.
- Soporte de decodificación especulativa mediante drafters DFlash-2 empaquetados en cada subdirectorio de cuantización.

## Casos de uso

- Generación de código en producción: el modelo alcanza 96/100 en LiveCodeBench y puede integrarse en pipelines de revisión o generación de parches, con cuantizaciones FP8 o INT8 para servir en GPUs de datacenter y GGUF Q4/Q3 para entornos de desarrollo locales.
- Asistente de programación en estación de trabajo con GPU de 16 GB: la cuantización GGUF Q3_LynnStyle (12,865 GiB, 3.964 bpw) ofrece 171,2 tok/s con drafter en GPU o 83,5 tok/s sin drafter, suficiente para autocompletado y chat de código interactivo.
- Razonamiento matemático y científico de alto nivel: con AIME 2026 en 99,17 % y GPQA Diamond en 91,41 %, es adecuado para tutores o validadores de problemas de competición y preguntas de posgrado.
- Análisis de documentos con imágenes: al ser image-text-to-text con torre de visión de 50 capas, puede extraer información de capturas, diagramas o figuras en informes técnicos y combinarla con razonamiento textual.
- Evaluación de agentes con contexto largo: la ventana de 102.400 tokens y el GQA 16:1 permiten mantener conversaciones multi-turno o sesiones de depuración con repositorios extensos en GPUs de consumo.
- Despliegue en Apple Silicon: el subdirectorio MLX permite ejecutar el modelo en Macs con memoria unificada, útil para prototipado local sin GPU dedicada.
- Servicio con decodificación especulativa: los drafters DFlash-2 incluidos en cada subdirectorio de SGLang permiten reducir latencia en serving con `--speculative-draft-model-path`.

## Benchmarks y rendimiento

| Benchmark | BF16 (s2_r04) | GGUF Q4_LynnStyle (24 GB) | GGUF Q3_LynnStyle (16 GB) |
|---|---|---|---|
| LiveCodeBench | 96/100 (96,00 %) | 91/100 | 94/100 |
| GPQA Diamond | 181/198 (91,41 %) | 184/198 (92,93 %) | 182/198 |
| MMLU | 454/500 (90,80 %) | 458/500 | 460/500 |
| AIME 2026 Avg@4 | 119/120 (99,17 %) | no disponible | no disponible |
| Macro 3 suites | 92,74 % | 91,84 % | 92,64 % |
| Total 798 ítems | 731/798 (91,60 %) | 733/798 | 736/798 |
| Tokens de pensamiento | -37,5 % (1.192.704 menos) | -33,8 % | -32,6 % |
| Throughput | no disponible | 133,8 tok/s | 171,2 tok/s con drafter; 83,5 tok/s sin drafter |

Datos adicionales de la model card: P50 de MMLU reducido un 60,5 % (896 → 354 tokens), P90 de GPQA reducido un 42,7 % (17.797 → 10.192 tokens), P50 de LCB reducido un 32,9 % (3.486 → 2.338 tokens). Truncamientos en el tope de 94K: 0/918.

## Requisitos de hardware

- BF16 completo: ~56 GiB de pesos (el repositorio completo ocupa 302,3 GB con todas las cuantizaciones y artefactos); requiere GPU de datacenter como A100 80 GB o H100.
- FP8 e INT8: aptos para GPUs de 40-48 GB (A100 40 GB, L40S, H100).
- NVFP4-W4A16 y NVFP4-W4A4: orientados a GPUs Blackwell (SM120) con soporte NVFP4.
- GGUF Q4_LynnStyle (16,65 GiB, 5.136 bpw): cabe en GPU de 24 GB (RTX 3090, RTX 4090, RTX 5090).
- GGUF Q3_LynnStyle (12,865 GiB, 3.964 bpw): cabe en GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 5070 Ti, etc.), con 171,2 tok/s con drafter o 83,5 tok/s sin drafter.
- Torre de visión: `mmproj` BF16 de 3,60 GiB adicionales en el paquete GGUF; drafters DFlash-2 de 2,76 GiB (Q8_0) o 1,53 GiB (Q4_K_M).
- Opciones de despliegue: SGLang (con `--speculative-draft-model-path`), llama.cpp (GGUF con imatrix), MLX para Apple Silicon, transformers para BF16.
- Contexto: guías del repositorio para 256K-500K en GPUs de 16 GB; la evaluación oficial usó 102.400 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 27,85B denso | 102.400 (evaluación) | LCB 96/100, macro 92,74 % | apache-2.0 | Hugging Face, ModelScope |
| Muse-Glimmer-1.5-30B (base) | 30B denso | no disponible | GPQA 91,92 %, MMLU 91,40 % | no disponible | Hugging Face (meta-models) |
| Qwen3.8-27B-Coder390-EfficientThink (misma familia, autor) | 27B | no disponible | superado por Coder393 en FP8 según la model card | no disponible | Hugging Face |
| Qwen4-35B-A3B-Agentic387 (misma familia, autor) | 35B (MoE, 3B activos) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de las alternativas fuera de las referencias del autor.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Alucinación: no hay datos específicos de tasas de alucinación; como modelo de razonamiento con cadena de pensamiento, puede generar justificaciones plausibles pero incorrectas.
- Licencia: apache-2.0, lo que permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-1.5-30B` tiene licencia no especificada en la información disponible; conviene verificar la compatibilidad antes de uso comercial.
- Repositorio muy grande (302,3 GB): la descarga completa de todas las cuantizaciones no es práctica; hay que seleccionar el subdirectorio necesario.
- Las puntuaciones de benchmarks proceden de la model card del autor y no han sido verificadas de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién publicado sin validación comunitaria.
- Las cuantizaciones Q3/Q4 con protección de capas NoPE y calibración imatrix son específicas del autor; otros métodos de cuantización pueden degradar más el rendimiento.
- El contexto efectivo en GPUs de 16 GB con cuantizaciones Q3/Q4 puede verse limitado por la memoria disponible para la caché KV, pese a las guías de 256K-500K del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- ModelScope: https://modelscope.cn/models/Merkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo relacionado (familia Coder390): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Modelo relacionado (familia Agentic387): https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
