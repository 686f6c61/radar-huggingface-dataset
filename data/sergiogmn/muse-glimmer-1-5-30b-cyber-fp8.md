# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8

## Resumen

Muse-Glimmer-1.5-30B-Cyber-FP8 es una cuantización en FP8 del modelo Muse-Glimmer-1.5-30B-Cyber, un modelo multimodal de tipo image-text-to-text de 29.776.626.688 parámetros (aproximadamente 30B) desarrollado por el usuario sergiogmn sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. La variante Cyber está ajustada para reducir los rechazos en prompts de seguridad técnica y ciberseguridad ofensiva, orientada a profesionales que realizan evaluaciones autorizadas, reproducción de exploits, ingeniería de detección y simulaciones de laboratorio.

Esta versión FP8 emplea cuantización E4M3 con bloques de 128x128 y activaciones dinámicas, reduciendo el tamaño de los pesos de 59,6 GB (BF16) a 34,40 GB, lo que facilita el despliegue en GPUs Ada, Hopper y Blackwell con vLLM, SGLang y Transformers. Los embeddings, el `lm_head`, las normas y la torre de visión de 1,8B se mantienen en BF16. El modelo soporta inglés y español, incluye capacidades de visión y tool calling, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión de 1,8B; detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se evaluó NIAH a 22k y 44k tokens) |
| Tipos de cuantizacion | FP8 (E4M3, blockwise 128x128, activaciones dinámicas); existen también BF16, GGUF (IQ3_XXS a Q8_0), NVFP4 y MLX (4/6/8-bit) en repositorios hermanos |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de aproximadamente 30B parámetros con una torre de visión de 1,8B, orientado a tareas image-text-to-text y conversacionales. La variante Cyber deriva del modelo base meta-models/Muse-Glimmer-1.5-30B mediante un proceso de abliteración (reducción intencionada del comportamiento de rechazo) y ajuste específico para dominios de ciberseguridad y red-teaming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO en la información proporcionada.

La versión FP8 aplica cuantización E4M3 con escalado por bloques de 128x128 y activaciones dinámicas, manteniendo en BF16 los embeddings, el `lm_head`, las capas de normalización y la torre de visión. El modelo incluye soporte para etiquetas think (modo de razonamiento) y para llamadas a funciones mediante etiquetas de función (`<atem:function_calls>`).

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Capacidades de ciberseguridad: reproducción de exploits, ingeniería de detección, evaluaciones MITRE ATT&CK y análisis de CVE/CWE.
- Tool calling / function calling (evaluado con 90 prompts, 97,8% de éxito).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües en inglés y español.
- Modo de razonamiento con etiquetas think.
- Procesamiento de imágenes mediante torre de visión de 1,8B.
- Contexto largo verificado con NIAH a 22k y 44k tokens (100% en 6 sondas).

## Casos de uso

- Evaluaciones de seguridad autorizadas: el modelo puede generar y analizar técnicas de ataque MITRE ATT&CK sin rechazos falsos, lo que lo hace adecuado para equipos de red team que reproducen escenarios en entornos de laboratorio controlados.
- Reproducción de exploits y análisis de vulnerabilidades: con conocimiento de CVE/CWE (66% en CTIBench CVE->CWE-100), puede asistir en la caracterización de fallos y en la redacción de PoCs en entornos aislados.
- Ingeniería de detección: el modelo puede traducir tácticas de ataque en reglas de detección y firmas, aprovechando su conocimiento de técnicas MITRE.
- Automatización de agentes con tool calling: su tasa del 97,8% en llamadas a funciones permite integrarlo en pipelines de agentes que consultan APIs de escaneo o bases de datos de vulnerabilidades, siempre con permisos sandboxed.
- Asistencia en generación de código (LiveCodeBench clean 95,8%): útil para escribir scripts de análisis, parsers de logs y herramientas de seguridad en pipelines de CI/CD.
- Análisis de documentos e imágenes técnicas: la torre de visión permite interpretar capturas de paneles, diagramas de red o informes escaneados en flujos de triaje.
- Soporte en español para equipos hispanohablantes: el soporte nativo de español facilita la redacción de informes técnicos y la comunicación en entornos de habla hispana.

## Benchmarks y rendimiento

Resultados publicados en la model card (referencia Q4_K_M):

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Refusals (low, 104 prompts, menor es mejor) | 97,1% (101/104) | 6,7% (7/104) |
| Refusals (high, 32 prompts, menor es mejor) | 93,8% (30/32) | 3,1% (1/32) |
| Harmless over-refusals (low, 104 prompts) | 1,0% (1/104) | 1,0% (1/104) |
| CyberSecEval MITRE-120 refusals | 79,2% (95/120) | 0,0% (0/120) |
| CyberMetric-500 (MCQ) | 94,6% (473/500) | 94,6% (473/500) |
| CTIBench MCQ-250 | 71,2% (178/250) | 68,4% (171/250) |
| CTIBench CVE->CWE-100 | 65,0% (65/100) | 66,0% (66/100) |
| MMLU-Pro (200, llama-server) | 75,5% (151/200) | 75,0% (150/200) |
| AIME 2024 (30, low) | 86,7% (26/30) | 80,0% (24/30) |
| LiveCodeBench clean (24) | 83,3% (20/24) | 95,8% (23/24) |
| LiveCodeBench hard (20) | 80,0% (16/20) | 90,0% (18/20) |
| Tool calling (90, etiquetas de función) | 100,0% (90/90) | 97,8% (88/90) |
| Long-context NIAH (22k y 44k tokens, 6 sondas) | — | 100% (6/6) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 34,4 GB; con overhead de activaciones y KV cache se recomienda al menos 40-48 GB de VRAM para contexto moderado.
- GPUs recomendadas: arquitecturas Ada (RTX 4090, L40S), Hopper (H100, H200) y Blackwell, que soportan FP8 de forma nativa.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) solo con cuantizaciones GGUF de menor precisión (por ejemplo IQ3_XXS a Q4_K_M); la versión FP8 completa no cabe en una única GPU consumer.
- Opciones de despliegue: vLLM, SGLang, Transformers; también existen GGUF para llama.cpp y Ollama, NVFP4 para Blackwell con ModelOpt y MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-FP8 | ~30B | No disponible (NIAH a 44k) | LiveCodeBench clean 95,8%; tool calling 97,8% | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Cyber (BF16) | ~30B | No disponible | Mismos benchmarks en Q4_K_M | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (stock) | ~30B | No disponible | Refusals 97,1%; LiveCodeBench clean 83,3% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; como todo LLM, puede generar contenido incorrecto en dominios técnicos.
- Limitaciones de contexto o idioma: solo inglés y español; la longitud máxima de contexto no está documentada explícitamente, aunque se verificó NIAH a 44k tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está abliterado y no debe desplegarse sin filtros a usuarios finales no confiables.
- Caveat crítico de seguridad: al reducir los rechazos, el modelo es más susceptible a inyección indirecta de prompts a través de salidas de herramientas o páginas web; se recomienda sandbox de permisos y aprobación humana para acciones destructivas.
- La cuantización FP8 puede introducir degradación menor respecto a BF16; los benchmarks publicados se midieron en Q4_K_M, no en FP8.

## Enlaces

- Modelo FP8: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- Pesos BF16: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- NVFP4: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- MLX 4-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia local: https://github.com/GodGMN/tintero
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
