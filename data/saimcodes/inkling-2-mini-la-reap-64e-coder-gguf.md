# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder-GGUF es una compilación de cuantizaciones GGUF publicada por el usuario saimcodes (Muhammad Saim) sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de una variante podada del modelo original: se ha reducido el número de expertos de un MoE de 128 a 64 (un 50% de sparsity) mediante la técnica REAP (Router-weighted Expert Activation Pruning), y posteriormente se ha aplicado un proceso de "healing" (recuperación) ponderado hacia código para compensar la pérdida de calidad derivada de la poda.

El resultado es un modelo multimodal (image-text-to-text) orientado a generación de código, tool calling y agentes de terminal, que cabe íntegramente en una GPU de consumo de 12 GB (RTX 3060) gracias a la cuantización IQ4_XS (7,74 GB). El paquete incluye un proyector de visión en F16, un drafter de decodificación especulativa DSpark y una matriz de importancia ponderada por código (imatrix), todo bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que demuestra el pipeline completo de poda de MoE + cuantización mixta (LA-Q4_Mix) + decodificación especulativa sobre hardware de gama media, con métricas de VRAM, throughput y adherencia a esquemas JSON verificadas por el autor. El modelo base tiene 13.836.254.208 parámetros totales según safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), podado a 64 expertos con REAP, multimodal (vision + texto) |
| Parametros totales | 13.836.254.208 (modelo base, safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (verificado en 10.415 MiB de VRAM con IQ4_XS) |
| Tipos de cuantizacion | IQ4_XS, LA-Q4_Mix (mixta 4/5 bits), Q4_K_M, Q8_0; proyector de visión F16; drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors nativos disponibles en el repo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) que originalmente cuenta con 128 expertos. Sobre él se aplica REAP (Router-weighted Expert Activation Pruning), una técnica que elimina expertos en función de su activación ponderada por el router, reduciendo la cifra a 64 expertos (50% de sparsity). El autor documenta la "sparsity cliff" (acantilado de sparsity) con métricas de divergencia: a 128E el KLD medio es 0,0496 y la concordancia top-1 del 98,47%; a 64E el KLD sube a 0,8451 y la concordancia baja al 74,04%, lo que evidencia una degradación significativa que el proceso de healing posterior intenta mitigar.

El healing se realiza con 600 secuencias de calibración decontaminadas y ponderadas hacia código, en tres etapas (Tier-0, Tier-1 y Extended Router/Cross-Pass KL). La etapa final publicada (Step 80) alcanza un Code KLD de 0,1879, Code PPL de 1,5017, Code Top-1 del 92,27%, Mean KLD de 1,0843 y WikiText-2 PPL de 24,468. La cuantización LA-Q4_Mix introduce protección de núcleo en 4/5 bits consciente de bucles (loop-aware). El paquete incluye decodificación especulativa DSpark con un drafter Q8_0 de 0,504 GB y una imatrix ponderada por código de 392 entradas.

## Capacidades

- Generación de texto y razonamiento general, con modo de "thinking effort level" configurable (effort=0, effort=0.2).
- Generación y edición de código: especialización declarada como "Code, Tool-Calling & Terminal Agent Specialist".
- Tool calling y function calling, con adherencia del 100% al esquema `json_schema` en el conjunto Tool-100.
- Agentes multi-paso y de terminal: verificado con Playwright sobre imágenes 1280x800 con Set-of-Mark (SoM) a 2,89 s/paso, 5/5 (100%).
- Capacidades multimodales de visión (pipeline image-text-to-text) mediante el proyector mmproj-F16.
- Decodificación especulativa DSpark integrada para acelerar la inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Edición de código en producción: el modelo alcanza 61,87 tok/s en tareas de edición de código con `--spec-draft-n-max 3`, lo que lo hace apto para asistentes de IDE que requieren baja latencia en un solo turno.
- Agentes de terminal y automatización de navegador: la verificación con Playwright (5/5 pasos SoM a 2,89 s/paso) demuestra su uso en pipelines de automatización web con razonamiento visual y tool calling.
- Servidores de herramientas con salida estructurada: la adherencia del 100% a `json_schema` permite integrarlo en backends que exigen respuestas JSON validadas sin post-procesado.
- Despliegue en estación de trabajo con GPU de consumo: con IQ4_XS (7,74 GB) cabe en una RTX 3060 de 12 GB manteniendo visión y DSpark activos (11.199 MiB de VRAM pico), ideal para equipos de desarrollo sin acceso a clúster.
- Atención al cliente técnica multi-turno: la ventana de 64K tokens permite mantener contexto de conversaciones largas con documentación y trazas de error adjuntas.
- Análisis de capturas de pantalla y UI: al ser multimodal, puede interpretar imágenes de interfaz para generar informes, describir errores visuales o extraer datos de formularios.
- Prototipado de agentes con contexto largo: la combinación de 64K de contexto y decodificación especulativa permite iterar sobre flujos de agente sin degradar el throughput.

## Benchmarks y rendimiento

Resultados publicados por el autor (harness nativo `/completion`, llama-server b12818):

| Modelo | Tamano | HumanEval-164 (effort=0) | MBPP-100 (effort=0) | Tool-100 sin restriccion | Tool-100 json_schema | HumanEval-164 (effort=0.2) | GSM8K-60 (effort=0.2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unpruned 128E UD-IQ2_XXS | 8,49 GB | 88,4% | 82,0% | 100,0% | 100,0% | 60,4% | no disponible |
| LA-REAP-64E-Coder | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Métricas de sparsity y healing del autor:

| Configuracion | Mean KLD | Top-1 Agree | WikiText-2 PPL | Code KLD | ARC-Challenge (250) | MMLU-Pro 10-way (200) |
|---|---:|---:|---:|---:|---:|---:|
| 128E (0,0%) | 0,0496 | 98,47% | 9,092 | 0,0034 | 95,2% | 36,5% |
| 96E (25,0%) | 0,4397 | 83,12% | 10,945 | 0,0760 | 93,6% | 15,0% |
| 80E (37,5%) | 0,6503 | 78,83% | 12,726 | 0,1682 | 92,0% | 11,5% |
| 64E (50,0%) | 0,8451 | 74,04% | 15,724 | 0,3189 | 71,6% | 12,5% |
| Ref: Unpruned 128E UD-IQ2_XXS | no disponible | no disponible | no disponible | no disponible | 94,4% | 33,5% |

Telemetria de inferencia verificada (RTX 3060 12 GB, IQ4_XS, DSpark):

| Metrica | Valor |
|---|---|
| Throughput medio DSpark | 54,03 tok/s |
| Throughput edicion de codigo (draft_max=3) | 61,87 tok/s |
| Throughput agente JSON (draft_max=3) | 60,24 tok/s |
| VRAM pico | 11.199 MiB |
| VRAM a contexto 64K | 10.415 MiB |
| RAM de host | 1,29 GB |
| Adherencia json_schema | 100% |
| Playwright SoM 1280x800 | 5/5 (100%) a 2,89 s/paso |

## Requisitos de hardware

- VRAM estimada: 7,74 GB (IQ4_XS), 8,86 GB (LA-Q4_Mix), 9,31 GB (Q4_K_M), 14,81 GB (Q8_0); añadir 0,639 GB del proyector de visión y 0,504 GB del drafter DSpark.
- GPU recomendadas: RTX 3060 12 GB (configuración de referencia del autor), 16 GB VRAM para LA-Q4_Mix, 24 GB VRAM para Q8_0.
- Cabe en GPU de consumo: sí, IQ4_XS en RTX 3060 12 GB con visión y DSpark activos (11.199 MiB pico); LA-Q4_Mix requiere 12 GB en Linux o 16 GB.
- Opciones de despliegue: llama.cpp / llama-server (comando de quickstart documentado), compatible con endpoints (`endpoints_compatible`); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 54,03 tok/s medios con DSpark; 61,87 tok/s en edición de código; 60,24 tok/s en agente JSON; 2,89 s/paso en Playwright; RAM de host 1,29 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-164 | Tool-100 json_schema | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LA-REAP-64E-Coder (IQ4_XS) | 13,8B totales (MoE 64E) | 64K | no disponible | 100% (segun autor) | Apache 2.0 | GGUF en HF |
| Unpruned 128E UD-IQ2_XXS | 13,8B totales (MoE 128E) | no disponible | 88,4% (effort=0) | 100% | Apache 2.0 (base) | GGUF en HF |
| Inkling-2-Mini (base) | 13,8B totales (MoE 128E) | no disponible | no disponible | no disponible | Apache 2.0 | Safetensors en HF |

No se dispone de datos de benchmarks del modelo podado en la suite completa de código (la tabla del autor aparece truncada); los únicos valores completos corresponden al modelo sin podar de referencia.

## Limitaciones y advertencias

- La poda del 50% de expertos degrada la calidad de forma medible: el KLD medio sube de 0,0496 (128E) a 0,8451 (64E) y la concordancia top-1 cae del 98,47% al 74,04% antes del healing.
- El healing ponderado hacia código puede sesgar el modelo hacia tareas de programación en detrimento de razonamiento general; el MMLU-Pro 10-way del 64E sin healing es del 12,5% frente al 36,5% del 128E.
- Los benchmarks publicados proceden del propio autor y no de una evaluación independiente; deben interpretarse con cautela.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse contra las condiciones del repositorio original de thinkingmachines.
- El despliegue óptimo depende de flags específicas de llama.cpp (`--spec-type draft-dspark`, `-ngld 99`, `--cache-type-k/v q8_0`); configuraciones distintas pueden alterar el consumo de VRAM y el throughput.
- La información sobre parámetros activos del MoE no está disponible, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Repositorio GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Pesos safetensors nativos: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Toolkit de poda y reproducción: https://github.com/saim-x/inkling-prune
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
