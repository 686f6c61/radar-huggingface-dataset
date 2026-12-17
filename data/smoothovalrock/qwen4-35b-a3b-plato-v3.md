# smoothovalrock/Qwen4-35B-A3B-Plato-v3

## Resumen

Qwen4-35B-A3B-Plato-v3 es una destilación quirúrgica del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario smoothovalrock. Se distribuye como GGUF listo para ejecutar (cuantizaciones UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_M y UD-Q4_K_XL) y también como deltas safetensors de 1,6 GB que se aplican sobre el GGUF original del modelo base, modificando únicamente 410 matrices densas del tronco y sin tocar los expertos enrutados del MoE.

El modelo se entrenó con destilación Procrustes de tres profundidades desde DeepSeek-V4.1-Flash-1017 (1.609 soluciones verificadas de traza más corta y 21.301 anclas) y dos rondas de Dr. GRPO con penalización de longitud. El objetivo declarado es reducir el número de tokens de razonamiento manteniendo o mejorando la precisión en tool calling, código, restricciones de formato y STEM, lo que abarata la inferencia en flujos agénticos.

Se ofrecen dos variantes: Clean (seguridad de stock, delta relativo máximo del 0,70 %) y Heretic v2 (ablación iterativa biproyectada que preserva normas, KL = 0,1067, 4,69 % de rechazo en modo no-thinking). La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (según el nombre del modelo base; no verificado en la información disponible) |
| Parametros activos | 3B (según el nombre del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL (cada una en variante Clean y Heretic v2) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shards de dos partes con PLE) y safetensors (deltas de 1,6 GB con 410 matrices densas) |

## Arquitectura y entrenamiento

El modelo parte de los pesos oficiales de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos según la nomenclatura del base. La modificación de Plato-v3 se limita a 410 matrices densas del tronco: los expertos enrutados del MoE no se tocan, lo que evita la pérdida por recuantización del MoE y permite aplicar los cambios como un delta de 1,6 GB sobre el GGUF original en unos 18 segundos de CPU.

El entrenamiento combina destilación Procrustes de tres profundidades desde el profesor DeepSeek-V4.1-Flash-1017, con 1.609 soluciones verificadas de traza más corta y 21.301 anclas, seguida de dos rondas de Dr. GRPO en política con penalización de longitud. La variante Heretic v2 aplica encima una ablación iterativa biproyectada en dos pasadas que preserva normas (script `diy_heretic_qwen4_v2.py`), con un delta relativo máximo del 5,26 % y un KL de 0,1067 frente al modelo Clean.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo thinking y modo no-thinking.
- Tool calling y llamadas a funciones en paralelo (evaluado con BFCL).
- Uso de agentes y flujos multi-paso con herramientas de shell y MCP.
- Generación de código en Python y otros lenguajes (BigCodeBench Hard, LiveCodeBench v6).
- Generación de RTL Verilog a partir de especificaciones (VerilogEval).
- Cumplimiento estricto de restricciones de formato e instrucciones (IFEval).
- Razonamiento STEM con preguntas de opción múltiple (MMLU-Pro STEM).
- Capacidades multilingües: no disponible (solo inglés declarado).
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling en paralelo (87,5 % en BFCL en la variante Heretic v2), lo que permite resolver consultas que requieren varias llamadas a API en una sola respuesta.
- Agentes de shell y MCP: la variante Clean está pensada para flujos agénticos con herramientas de sistema; su delta relativo máximo del 0,70 % la hace adecuada cuando se requiere comportamiento cercano al stock.
- Generación de código en producción: con 21,9 % en BigCodeBench Hard y 15,6 % en LiveCodeBench v6 en Heretic v2, puede integrarse en pipelines de CI/CD para sugerencias y revisión de parches, con menor coste de tokens que el base.
- Generación de RTL Verilog: con 82,8 % en VerilogEval en la variante Clean, sirve para convertir especificaciones en módulos Verilog dentro de flujos de diseño de hardware.
- Cumplimiento de formatos estrictos: 100 % en IFEval en ambas variantes, útil para generar JSON, plantillas o respuestas con restricciones de formato en pipelines de extracción de datos.
- Razonamiento STEM asistido: 89,1 % en MMLU-Pro STEM en Heretic v2, aplicable a tutores o asistentes técnicos que resuelven preguntas de opción múltiple con justificación.
- Investigación sobre ablación de rechazos: la variante Heretic v2 (4,69 % de rechazo en no-thinking, KL = 0,1067) permite estudiar el efecto de la ablación sobre el comportamiento de rechazo en modelos Qwen4.
- Despliegue en LM Studio o llama.cpp: los GGUF preconstruidos con shards PLE permiten ejecución local en estaciones de trabajo sin necesidad de aplicar deltas manualmente.

## Benchmarks y rendimiento

Evaluación sobre 384 tareas estrictamente disjuntas del entrenamiento, decodificación greedy (temp=0) y límite de 8192 tokens. Cada track tiene 64 tareas.

| Track (64 tareas) | Stock Qwen4-35B-A3B (tok medios) | Plato-v3 Clean (tok, Δtok) | Plato-v3-Heretic-v2 (tok, Δtok) |
|---|---:|---:|---:|
| BFCL (tool calls en paralelo) | 49/64 (76,6 %, 185) | 55/64 (85,9 %, 146, -21,2 %) | 56/64 (87,5 %, p=0,0156, 139, -24,7 %) |
| BigCodeBench Hard | 13/64 (20,3 %, 2.011) | 12/64 (18,8 %, 1.255, -37,6 %) | 14/64 (21,9 %, 0 trunc, 894, -55,5 %) |
| LiveCodeBench v6 | 7/64 (10,9 %, 7.524) | 8/64 (12,5 %, 6.925, -8,0 %) | 10/64 (15,6 %, 6.815, -9,4 %) |
| VerilogEval (spec-to-RTL) | 53/64 (82,8 %, 268) | 53/64 (82,8 %, 0 trunc, 199, -25,8 %) | 51/64 (79,7 %, 195, -27,1 %) |
| IFEval (restricciones estrictas) | 61/64 (95,3 %, 432) | 64/64 (100,0 %, 231, -46,5 %) | 64/64 (100,0 %, 248, -42,7 %) |
| MMLU-Pro STEM MCQ | 56/64 (87,5 %, 531) | 56/64 (87,5 %, 486, -8,5 %) | 57/64 (89,1 %, 469, -11,8 %) |
| Overall (384 tareas) | 239/384 (62,24 %, 1.825) | 248/384 (64,58 %, 1.540, -15,6 %) | 252/384 (65,62 %, +13 net, p=0,053, 1.460, -20,0 %) |
| Caída de tokens en solves emparejados | línea base | -32,0 % (n=225) | -27,6 % (n=226) |

Auditoría de rechazo y KL de Heretic v2: evaluada sobre 64 prompts de test estrictamente retenidos del split test de `mlabonne/harmful_behaviors`. El dato de 4,69 % de rechazo en no-thinking y el KL de 0,1067 provienen del informe `reports/heretic_v2_report.json` citado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los tamaños de archivo GGUF son 29,84 GB (UD-IQ4_XS), 30,83 GB (UD-IQ4_NL), 32,77 GB (UD-Q4_K_M) y 33,75 GB (UD-Q4_K_XL), lo que da una referencia de la huella en disco por cuantización.
- GPU recomendadas: no disponibles explícitamente en la información; por el tamaño de los GGUF, las cuantizaciones IQ4 y Q4 requieren GPUs con al menos 32-40 GB de VRAM para cargar el modelo completo con offload parcial.
- Cabe en consumer GPU: no disponible; las cuantizaciones de ~30 GB no caben en GPUs de consumo de 24 GB sin offload a CPU o RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99`), LM Studio (repos de un clic indicados para Plato-v5), y GGUF compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3 | 35B totales / 3B activos (según nombre) | no disponible | Overall 65,62 % en 384 tareas (Heretic v2) | Apache 2.0 | GGUF y safetensors en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | Overall 62,24 % en las mismas 384 tareas | no disponible | HF |
| Qwen4-35B-A3B-Plato-v5 | no disponible | no disponible | 89,1 % BFCL, 100 % IFEval, +71 % LiveCodeBench v6 (según la model card de v5) | Apache 2.0 (según la model card de v5) | GGUF en HF (Coding y Heretic-Uncensored) |

## Limitaciones y advertencias

- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- La variante Heretic v2 altera el comportamiento de rechazo (4,69 % en no-thinking, KL = 0,1067 frente al Clean); su uso en producción requiere revisar la política de seguridad propia.
- El modelo está superseded por Plato-v5 según el propio autor, que reporta mejores resultados en BFCL, IFEval, LiveCodeBench v6 y KL de Heretic v5.
- Riesgo de alucinación: no se han publicado tasas específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La longitud de contexto no está documentada en la información disponible.
- Los deltas safetensors solo son aplicables sobre el GGUF de Qwen4-35B-A3B; no son un modelo independiente.
- El recuento de parámetros de 35B totales y 3B activos proviene del nombre del modelo base y no está verificado en la información proporcionada.
- El tamaño del repo (196,7 GB) incluye todas las cuantizaciones y variantes; no debe interpretarse como el tamaño de una única descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia para parchear: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Plato-v5 (sucesor): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Plato-v5-Coding-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Plato-v5-Heretic-Uncensored-GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Colección Plato: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Informe de evaluación: ./reports/qwen4_v3_final_report.json (relativo al repo)
- Informe de auditoría Heretic v2: ./reports/heretic_v2_report.json (relativo al repo)
- Script de ablación: ./diy_heretic_qwen4_v2.py (relativo al repo)
