# OsaurusAI/Naive-N0.5-Flash-JANGH2

## Resumen

Naive-N0.5-Flash-JANGH2 es una cuantización de 8 bits del modelo NaiveAI/Naive-N0.5-Flash, publicada por OsaurusAI para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un MoE de 309.000 millones de parámetros totales con 15.500 millones activos, 256 expertos enrutados y top-8, diseñado específicamente para código y trabajo agéntico, con una ventana de contexto nativa de 1 millón de tokens construida a partir de atención de ventana deslizante y atención dispersa. Es un modelo solo de texto, disponible en inglés y chino.

La relevancia de esta ficha concreta reside en que comprime los 575 GiB de pesos en bf16 del modelo original en un bundle de 91,31 GiB, lo que permite ejecutar un modelo de clase 300B en Macs de 128 GB de memoria unificada. La cuantización no es uniforme: combina formatos JANGT (código trellis de 2, 2,5 o 3 bits por peso) y JANGH (codebook Hadamard-32 de 2, 3 o 4 bits redondeado con GPTQ) para los expertos enrutados, y mantiene el resto en 8 bits afines o en la precisión de origen (routers en fp32, normas e indexador de atención dispersa).

El autor reporta que esta revisión (JANGHT2.5) es 4,6 GiB más pequeña que la entrega JANGH2 anterior y un 29% mejor en pérdida extra sobre el siguiente token real, acercándose al techo práctico que representa el formato FP8 oficial de NaiveAI. Requiere el runtime Osaurus 0.25.21 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención de ventana deslizante y atención dispersa (contexto nativo de 1M tokens) |
| Parametros totales | 29.031.273.408 (pesos cuantizados en safetensors); 308.900 millones en el modelo base bf16 |
| Parametros activos | 15.500 millones (256 expertos enrutados, top-8) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | Mixta: JANGT (trellis 2/2,5/3 bits, rotación Hadamard-128, estado de 12 bits, hasta 8 columnas outlier en fp16), JANGH (codebook Hadamard-32 a 2/3/4 bits con GPTQ) para expertos enrutados; 8 bits afines para el resto; routers en fp32; normas e indexador de atención dispersa en precisión de origen. Media de 2,5 bits por peso |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), bundle JANGHT con `osaurus.json` (model_version 2) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y selección top-8, lo que da 15.500 millones de parámetros activos sobre 309.000 millones totales. La ventana de contexto de 1 millón de tokens se construye combinando atención de ventana deslizante con atención dispersa, e incluye un indexador de atención dispersa que en esta cuantización se mantiene en su precisión original. El modelo es solo de texto y está orientado a código, razonamiento, uso de herramientas y flujos agénticos.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se proporciona información en la documentación disponible. La model card de esta cuantización se centra en el proceso de compresión: los expertos enrutados se asignan capa por capa a JANGT o JANGH según medición empírica, y los formatos JANGT aplican rotación Hadamard-128 con estado de 12 bits y retención de hasta 8 columnas outlier por capa en fp16. El bundle se valida contra el modelo bf16 ejecutado capa por capa desde disco, con 133.881 posiciones teacher-forced sobre 124 secuencias reservadas (código, ciberseguridad, agentico, general, chino, ciencia, académico, documentos largos y 96 conversaciones multi-turno de herramientas).

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento explícito con modo thinking (etiquetas think en la salida nativa).
- Generación de código y tareas de ciberseguridad, evaluadas en el conjunto de calibración y validación.
- Uso de herramientas y function calling, con decisiones puntuadas en el token posterior al cierre del bloque de razonamiento.
- Flujos agénticos multi-paso y prompts largos.
- Procesamiento de documentos largos y preguntas académicas de opción múltiple.
- Capacidades multilingües limitadas a inglés y chino.
- Sin soporte de visión ni audio (modelo solo de texto).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede autocompletar, refactorizar y explicar código dentro de una ventana de 1M tokens, lo que permite cargar repositorios completos en el contexto sin fragmentación y ejecutarse en un Mac de 128 GB sin GPU dedicada.
- Agentes autónomos de desarrollo: con soporte de tool calling y razonamiento multi-paso, encaja en bucles de agente que leen ficheros, ejecutan tests y aplican parches, aprovechando los 15.500 millones de parámetros activos para mantener latencia manejable.
- Análisis de documentos largos: informes, expedientes o bases de código de cientos de miles de tokens caben en el contexto nativo, útil para resumen, extracción y preguntas sobre el documento completo.
- Atención al cliente técnica multi-turno: las 96 conversaciones de herramientas usadas en la validación muestran que el modelo mantiene decisiones de uso de herramientas coherentes en diálogos largos, adecuado para asistentes que consultan APIs internas.
- Auditoría de seguridad y análisis de código malicioso: el conjunto de calibración incluye ciberseguridad y el modelo conserva un ΔNLL de +0,173 en ese dominio, lo que lo hace utilizable para triaje de vulnerabilidades y revisión de parches.
- Prototipado e investigación sin conexión: al ser MIT y ejecutable en Apple Silicon con MLX, permite experimentar con un MoE de clase 300B en estaciones de trabajo locales sin depender de servicios en la nube ni de clústeres de GPU.
- Evaluación comparativa de cuantizaciones: el bundle incluye métricas detalladas de fidelidad frente a bf16, útil para equipos que investigan técnicas de compresión extrema en modelos MoE.

## Benchmarks y rendimiento

Los datos publicados miden fidelidad frente al modelo bf16, no rendimiento en tareas estándar. Sobre 133.881 posiciones teacher-forced y KL renormalizada top-128:

| Modelo | Tamano | ΔNLL vs bf16 | KL mediana | KL media | p90 / p99 | top-1 | top-5 |
|---|---|---|---|---|---|---|---|
| FP8 oficial (pesos) | ~315 GB | +0,180 | 0,165 | 0,870 | 2,45 / 9,59 | 62,2% | 81,3% |
| FP8 W8A8 oficial | ~315 GB | +0,186 | 0,173 | 0,880 | 2,49 / 9,65 | 61,9% | 81,0% |
| JANGHT2.5 (esta ficha) | 91,31 GiB | +0,271 | 0,256 | 1,012 | 2,83 / 10,15 | 58,4% | 79,2% |
| JANGH2 (entrega anterior) | 95,89 GiB | +0,380 | 0,270 | 1,034 | 2,89 / 10,43 | 57,7% | 78,5% |

Comparación anterior sobre 68.370 posiciones y 28 prompts reservados (sin conversaciones de herramientas):

| Modelo | Tamano | KL mediana | KL media | p90 / p95 / p99 | top-1 | top-5 | top-10 |
|---|---|---|---|---|---|---|---|
| Techo: bf16 + ruido 0,001 | 575 GiB | 0,060 | 0,749 | 2,23 / 4,26 / 9,62 | 71,6% | 85,8% | 89,1% |
| JANGH2 | 95,89 GiB | 0,170 | 1,008 | 3,11 / 5,37 / 10,50 | 64,4% | 81,5% | 85,6% |
| MLX afín RTN, mismo tamano | 95,83 GiB | 1,552 | 2,976 | 8,04 / 11,06 / 16,78 | 48,2% | 64,1% | 68,6% |

Desglose por dominio de ΔNLL frente a bf16 (FP8 W8A8 oficial / JANGHT2.5 / JANGH2): conversaciones de herramientas +0,151 / +0,188 / +0,210; documentos largos +0,317 / +0,234 / +0,528; agentico con prompts largos +0,248 / +0,356 / +0,594; código con prompts largos +0,191 / +0,293 / +0,315; código +0,197 / +0,256 / +0,343; agentico +0,175 / +0,359 / +0,491; ciberseguridad +0,134 / +0,173 / +0,328; general +0,179 / +0,547 / +0,673; ciencia +0,077 / +0,381 / +0,697; chino +0,143 / +0,511 / +0,609; opción múltiple académica +0,284 / +0,461 / +0,606.

El autor señala que la concordancia top-1 con bf16 tiene un techo bajo en este modelo: ejecutar los mismos pesos bf16 en aritmética fp32 ya da solo un 79% de acuerdo top-1, porque la selección top-8 sobre 256 expertos es inestable ante perturbaciones mínimas. No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el bundle ocupa 91,31 GiB, por lo que requiere un Mac con 128 GB de memoria unificada para cargarse completo con margen para el contexto.
- GPU: Apple Silicon exclusivamente (MLX); no está pensado para GPU NVIDIA ni CUDA.
- No cabe en GPUs de consumo con VRAM discreta (RTX 4090, 24 GB); el modelo base bf16 (575 GiB) tampoco es viable fuera de clústeres.
- Despliegue: runtime Osaurus 0.25.21 o superior, con `osaurus.json` (`required_osaurus_version`, `model_version` 2). La librería es MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naive-N0.5-Flash-JANGHT2.5 (esta ficha) | 309B totales / 15,5B activos | 1M | MIT | Hugging Face, MLX | 91,31 GiB, ΔNLL +0,271 |
| Naive-N0.5-Flash-JANGH2 | 309B totales / 15,5B activos | 1M | MIT | Hugging Face, MLX | 95,89 GiB, ΔNLL +0,380 |
| Naive-N0.5-Flash FP8 oficial | 309B totales / 15,5B activos | 1M | MIT | NaiveAI | ~315 GB, ΔNLL +0,180, techo práctico |
| MLX afín RTN (control, no publicado) | 309B totales / 15,5B activos | 1M | MIT | No publicado | 95,83 GiB, ΔNLL no reportado, top-1 48,2% |

## Limitaciones y advertencias

- La concordancia con el modelo bf16 está limitada estructuralmente por la inestabilidad del enrutamiento top-8; el propio autor documenta un techo del 79% en top-1 incluso con aritmética fp32 sobre los mismos pesos.
- Pérdida de calidad desigual por dominio: general, ciencia y chino son los más afectados (ΔNLL +0,547, +0,381 y +0,511 respectivamente), porque la calibración prioriza código, uso de herramientas y ciberseguridad.
- Solo inglés y chino; no hay soporte documentado para castellano ni otras lenguas.
- Modelo solo de texto: sin visión ni audio.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de veracidad.
- Sesgos del modelo base no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero el despliegue está atado al runtime Osaurus y a Apple Silicon; no hay rutas de ejecución alternativas documentadas.
- El repositorio cambió de nombre el 2026-10-13; los pesos descargados antes de esa fecha corresponden a un bundle distinto (JANGH2), por lo que conviene verificar la versión.
- El tamaño del repo en Hugging Face es de 201 GB, muy superior a los 91,31 GiB del bundle, lo que sugiere que el repositorio contiene artefactos adicionales además de los pesos desplegables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Naive-N0.5-Flash-JANGH2
- Modelo base: https://huggingface.co/NaiveAI/Naive-N0.5-Flash
- Sitio del autor del runtime: https://osaurus.ai
