# vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw

## Resumen

Cyber-Frost-35B SAGE REXL3 2.70 bpw es una cuantización EXL3/REXL3 del checkpoint `Blackfrost-AI/Cyber-Frost-35B`, un modelo de lenguaje de arquitectura MoE derivado de `Qwen/Qwen4-35B-A3B` y especializado en ciberseguridad (red-team y purple-team), generación de código, razonamiento y uso de herramientas. Lo publica el usuario vcruz305 en colaboración con Blackfrost AI, y su propósito principal es hacer viable en GPUs de consumo (16 GB y 24 GB de VRAM) un modelo de 35B con ventana de contexto nativa de 262.144 tokens.

La arquitectura es `Qwen4MoeForConditionalGeneration`: un transformer híbrido de 40 capas que combina Gated DeltaNet (GDN) con atención completa dispersa QSA, con 256 expertos enrutados top-8 más un experto compartido, una cabeza MTP de decodificación especulativa y una tabla hashed n-gram (PLE) en BF16 sin cuantizar. El pack ocupa 12,83 GiB residentes en GPU más 38,15 GiB de tabla n-gram en host, lo que permite ejecutarlo en una RTX 4080 o RTX 4090 con streaming desde NVMe.

La relevancia de esta ficha está en su método de cuantización SAGE (mixed-precision propietario, no publicado) y en las métricas de fidelidad declaradas frente al checkpoint BF16 original: 92,63 % de acuerdo top-1 y KLD medio de 0,0575. Es un artefacto de despliegue, no un modelo entrenado desde cero, y su utilidad depende enteramente de la calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (40 capas, híbrido Gated DeltaNet + QSA sparse full-attention, MoE) |
| Parametros totales | 6.886.295.296 (según safetensors del repo cuantizado); el modelo base se etiqueta como 35B-A3B |
| Parametros activos | MoE con 256 expertos enrutados top-8 + 1 experto compartido (número exacto de activos no disponible) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M en GPUs de 24 GB+ o DGX Spark |
| Tipos de cuantizacion | EXL3 / REXL3 a 2,70 bits por peso (SAGE mixed-precision); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3); 2 shards de tronco + parche MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 capas que alterna capas de Gated DeltaNet (atención lineal recurrente) con capas de atención completa dispersa QSA, lo que reduce el coste del KV cache: solo 10 capas QSA más 1 capa MTP mantienen caché completa, con un coste medido de aproximadamente 6.195 B/token en Q4, 11.827 B/token en Q8 y 22.528 B/token en FP16. La capa MoE usa 256 expertos enrutados con top-8 más un experto compartido, e incorpora una cabeza MTP (multi-token prediction) que actúa como decodificador especulativo integrado. Además, incluye una tabla hashed n-gram (PLE) en BF16 sin cuantizar de 38,15 GiB que se transmite desde host.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de datos ni si hubo etapas de RLHF o DPO. La model card del cuantizado no documenta el proceso de entrenamiento del modelo base. La innovación técnica destacable del artefacto es el método SAGE de cuantización mixta sobre EXL3, que asigna distintos valores de `K` por tensor (autodescritos en el trellis) y que, según el autor, no está publicado. También destaca la integración de decodificación especulativa MTP/DFlash2 en el recetario de despliegue.

## Capacidades

- Generación de texto conversacional y de un solo turno, con orientación a dominios de ciberseguridad.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), según los tags del modelo.
- Generación y análisis de código, con soporte para tareas de red-team y purple-team.
- Capacidades multilingües (inglés y otros idiomas, sin listado detallado).
- Decodificación especulativa integrada mediante cabeza MTP y compatibilidad con el draft model DFlash2.
- Contexto largo de hasta 262K tokens nativos y hasta 1M en configuraciones de 24 GB+.
- No se declaran capacidades de visión ni audio; el pack es explícitamente text-only.

## Casos de uso

- Análisis de código y revisión de seguridad: el modelo puede procesar repositorios completos dentro de su ventana de 262K tokens y señalar patrones de vulnerabilidad, gracias a su orientación a ciberseguridad y su contexto largo.
- Asistencia en red-team: generación de hipótesis de ataque, payloads de prueba y guiones de explotación en entornos controlados, apoyándose en el ajuste específico del modelo base.
- Ejercicios purple-team: simulación de conversaciones multi-turno entre atacante y defensor con contexto persistente, aprovechando la ventana extendida y el soporte de tool calling.
- Agentes de automatización con herramientas: integración en pipelines que requieran function calling para consultar APIs de escaneo, SIEM o ticketing, con decodificación especulativa para reducir latencia.
- Generación de código en producción: asistencia en IDE o CI/CD para tareas de parcheo y refactorización, desplegable en una RTX 4090 con contexto completo en Q4.
- Despliegue en estación de trabajo de 16 GB: inferencia local de un modelo de 35B en una RTX 4080 o 5070 Ti con contexto de 65K–131K tokens en Q4, útil para prototipado sin infraestructura cloud.
- Procesamiento de documentos extensos: resumen y extracción sobre contratos, informes o logs de gran tamaño aprovechando el contexto de 262K–1M tokens.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al checkpoint BF16 de origen, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Top-1 Agreement (vs. BF16) | 92,63 % |
| Mean KLD (vs. BF16, float64, vocab completo) | 0,0575 |
| Top-1 Agreement (pack 5.64 bpw) | 96,16 % |
| Mean KLD (pack 5.64 bpw) | 0,0148 |
| Top-1 Agreement (pack 3.89 bpw) | 95,11 % |
| Mean KLD (pack 3.89 bpw) | 0,0256 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 12,83 GiB residentes en GPU (13,78 GB) para el tronco text-only.
- Tabla n-gram: 38,15 GiB en host (RAM o streaming desde NVMe); no consume VRAM discreta.
- GPU de 16 GB (RTX 4080, RTX 5070 Ti, RTX 5080): contexto de 131K–262K con KV en Q4, 65K con KV en Q8.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo de 262K–1M con KV Q4/Q8 y DFlash2/MTP; 262K con KV FP16.
- 32 GB+ o DGX Spark: contexto completo de 1M con KV FP16, n-gram en RAM y DFlash2.
- Coste de KV cache: ~6.195 B/token (Q4), ~11.827 B/token (Q8), 22.528 B/token (FP16), más ~0,25 GiB de estado GDN/conv y ~1,5 GiB de scratch de runtime.
- Despliegue: ExLlamaV3 (fork del recetario) con TabbyAPI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B SAGE REXL3 2.70 bpw (este) | 6,89B en safetensors (base 35B-A3B) | 262K nativo, hasta 1M | EXL3 2,70 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Cyber-Frost-35B SAGE REXL3 3.89 bpw | mismo base | 262K nativo | EXL3 3,89 bpw | Apache 2.0 | Hugging Face |
| Cyber-Frost-35B SAGE REXL3 5.64 bpw | mismo base | 262K nativo | EXL3 5,64 bpw | Apache 2.0 | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 35B-A3B | 262K nativo | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría; la comparación se limita a los packs hermanos del mismo autor y al checkpoint base.

## Limitaciones y advertencias

- El método de cuantización SAGE es propietario y no está publicado, lo que impide auditar cómo se asignan los bits por tensor.
- La fidelidad top-1 del 92,63 % implica que aproximadamente 7 de cada 100 tokens predichos difieren del modelo BF16; en tareas sensibles puede acumularse deriva.
- El pack es text-only; no hay soporte de visión ni audio.
- La tabla n-gram de 38,15 GiB debe residir en RAM o transmitirse desde NVMe, lo que añade requisitos de almacenamiento y puede penalizar la latencia si el disco es lento.
- El contexto de 1M solo es alcanzable en configuraciones de 24 GB+ o DGX Spark; en 16 GB el contexto máximo práctico baja a 65K–131K.
- No se documentan sesgos conocidos ni evaluación de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a ciberseguridad ofensiva; su uso en red-team debe limitarse a entornos autorizados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El despliegue requiere un fork específico de ExLlamaV3 y TabbyAPI; no hay soporte estándar en otros runtimes.

## Enlaces

- Hugging Face del cuantizado: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-2.70bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Pack hermano 5.64 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Pack hermano 3.89 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Recetario de despliegue: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
