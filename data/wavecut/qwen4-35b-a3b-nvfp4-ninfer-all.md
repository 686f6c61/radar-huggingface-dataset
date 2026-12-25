# WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all

## Resumen

Qwen4-35B-A3B-NVFP4-NInfer-all es un artefacto de inferencia publicado por WaveCut que contiene los pesos cuantizados en NVFP4 del modelo Qwen4-35B-A3B de Qwen, en la versión que NVIDIA generó con Model Optimizer. El modelo es un mixture of experts de 35 000 millones de parámetros totales con unos 3000 millones activos por token, y combina 40 capas (30 de tipo Gated DeltaNet y 10 de atención dispersa) con 256 expertos enrutados, de los que se activan ocho más un experto compartido. Incluye además una torre de visión, una tabla de embeddings de n-gramas con hash y un bloque MTP (multi-token prediction).

La relevancia de este repositorio es que empaqueta el checkpoint NVFP4 de NVIDIA en el formato v3 de NInfer, el motor de inferencia de Neroued, en una variante concreta mantenida por el autor (NInfer-all) que añade soporte para decodificación especulativa con cabezales MTP ajustados y DFlash2. Según las mediciones del autor sobre una RTX 5090 D, alcanza 403,6 tokens por segundo sin drafts y 670,3 tokens por segundo con drafts automáticos, por encima de las conversiones GGUF comparables (396,1 y 371,2 tokens por segundo sin drafts).

Se distribuye en dos ficheros de entre 22,27 GiB y 21,96 GiB, con licencia Apache 2.0 y pipeline image-text-to-text. No obstante, el artefacto solo funciona con el fork NInfer-all: el NInfer upstream no lo soporta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa), 256 expertos enrutados, 8 activos + 1 compartido, torre de visión, bloque MTP, hyper-connection matrices |
| Parámetros totales | 35B (según nombre del modelo y model card) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (códigos NVFP4 + escalas de bloque con multiplicador FP32 por matriz para expertos enrutados); atención, Gated DeltaNet y tabla de tokens en Q8; head en Q6; expertos compartidos en Q8_0; dos variantes de hyper-connection matrices (BF16 y ggml Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3), dos ficheros: `Qwen4-35B-A3B-NVFP4-ninfer-v3.ninfer` (22,27 GiB) y `Qwen4-35B-A3B-NVFP4-HC8-ninfer-v3.ninfer` (21,96 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con mezcla de expertos: 40 capas repartidas en 30 bloques de Gated DeltaNet (una arquitectura de estado recurrente linealizada) y 10 capas de atención dispersa. El enrutado selecciona 8 de los 256 expertos más un experto compartido por token, lo que da unos 3000 millones de parámetros activos sobre 35 000 millones totales. Incorpora además una tabla de embeddings de n-gramas con hash (hashed n-gram embedding), una torre de visión para entrada multimodal y un bloque de multi-token prediction (MTP).

El checkpoint original procede de NVIDIA, que aplicó Model Optimizer para cuantizar los pesos en NVFP4. Este repositorio no reentrena ni modifica los expertos enrutados: los conserva tal y como los almacena NVIDIA (códigos NVFP4, escalas de bloque y multiplicador FP32 por matriz) y el motor NInfer realiza la multiplicación en sitio. Las capas de atención, Gated DeltaNet y la tabla de tokens se almacenan en Q8; el head en Q6 y los expertos compartidos en Q8_0. En el fichero HC8 las hyper-connection matrices se redondean a filas Q8_0 de ggml.

El autor indica dos cabezales de draft incluidos en el fichero: el MTP ajustado por fussraider y DFlash2. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe, aunque la lista de idiomas no está publicada.
- Razonamiento y cadenas de pensamiento (la model card de NVIDIA evalúa con esfuerzo `xhigh`).
- Comprensión de imágenes y texto (pipeline image-text-to-text, con torre de visión).
- Generación y edición de código.
- Matemáticas y problemas científicos (benchmarks SciCode, GPQA Diamond en la tabla del checkpoint).
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Agentes y razonamiento en varios pasos: evaluado en Terminal-Bench 2.1 sobre el checkpoint.
- Decodificación especulativa mediante cabezales MTP y DFlash2 integrados en el fichero.
- Seguimiento de instrucciones (benchmark IFBench en la model card de NVIDIA).

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto y mantiene razonamiento multi-turno; sería adecuado para agentes de soporte que reciben capturas o documentos del usuario y responden con texto, siempre que la ventana efectiva de contexto se confirme (no publicada aquí).
- Asistente de programación local en RTX 5090: con 403,6 tokens/s sin drafts y 670,3 tokens/s con drafts automáticos, un único usuario puede generar código interactivamente a velocidad mayor que la lectura humana, sin depender de la nube.
- Análisis de capturas y documentos técnicos: la torre de visión permite extraer información de imágenes, gráficos o interfaces y combinarla con texto en la misma llamada.
- Evaluación de agentes en tareas de terminal: el checkpoint obtiene 85,67 en Terminal-Bench 2.1, lo que lo hace útil para prototipos de agentes que ejecutan comandos o editan ficheros.
- Resolución de problemas científicos y matemáticos en entornos de investigación: 46,27 en SciCode y 86,70 en GPQA Diamond sobre el checkpoint NVFP4 lo sitúan como alternativa desplegable en una GPU de consumo.
- Generación de código asistida en pipelines de CI/CD: con NInfer-all y cuantización NVFP4 cabe en 22 GiB de VRAM, por lo que puede ejecutarse en un nodo con una sola RTX 5090 para revisiones de código o generación de tests.
- Servicio de inferencia de baja latencia para un solo operador: los 3B activos y el formato NVFP4 permiten throughput alto con presupuesto de memoria moderado, apto para demos o estaciones de trabajo.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint NVFP4 (vLLM, effort `xhigh`); el autor indica que NInfer no los ejecutó:

| Benchmark | BF16 | NVFP4 |
|---|---:|---:|
| GPQA Diamond | 86,53 | 86,70 |
| AA-LCR | 82,41 | 82,44 |
| IFBench | 51,90 | 52,58 |
| SciCode | 45,58 | 46,27 |
| Terminal-Bench 2.1 | 83,71 | 85,67 |
| MMMU-Pro | 73,66 | 73,36 |

Nota: estas cifras corresponden al checkpoint de NVIDIA, no a las conversiones NInfer. En las conversiones, atención, Gated DeltaNet y tabla de tokens pasan a Q8, el head a Q6, los expertos compartidos a Q8_0 y la tabla de n-gramas es la del release (no la FP8 del checkpoint).

Rendimiento medido por el autor en RTX 5090 D (comparativa de artefactos propios):

| Artefacto | Tamaño (GiB) | tok/s sin drafts | tok/s con drafts automáticos | Perplejidad (65 304 objetivos, tabla IQ4_NL) |
|---|---:|---:|---:|---:|
| Este repo (NVFP4) | 22,27 (HC8: 21,96) | 403,6 (HC8: 445,8) | 670,3 (HC8: 709,9) | 6,629401 (HC8: 6,637881) |
| NVFP4 Abliterated | 21,77 (HC8: 21,46) | no ejecutado | no ejecutado | no ejecutado con esta tabla |
| GGUF UD-IQ4_XS | 20,15 | 396,1 | 643,5 | 6,551992 |
| GGUF GSQ-RCO Q4_K_S | 20,99 | 371,2 | 620,5 | no ejecutado |

El autor señala que este es el único artefacto cuyos pesos fueron cuantizados y evaluados por NVIDIA, y que tiene mayor perplejidad que las conversiones GGUF sobre la misma tabla.

## Requisitos de hardware

- VRAM estimada: la suma de los pesos es de 22,27 GiB (21,96 GiB en la variante HC8); con buffers de ejecución y contexto se recomienda al menos una GPU con 24-32 GiB.
- GPU recomendadas: RTX 5090 / RTX 5090 D (el autor mide sobre RTX 5090 D) para el escenario de consumo; GPUs con NVFP4 nativo o soporte de cuantización NVFP4 de NVIDIA para despliegue.
- Cabe en consumer GPU: sí, en GPUs de 24 GiB o más; el autor explícitamente menciona RTX 5090.
- Opciones de despliegue: únicamente NInfer-all (`ghcr.io/iamwavecut/ninfer-all:cuda13.4`, o `cuda12.9` para Pascal y Volta, y los releases de github.com/iamwavecut/ninfer-all). El NInfer upstream no soporta este artefacto.
- Latencia y throughput estimados: 403,6 tokens/s sin drafts y 670,3 tokens/s con drafts automáticos en RTX 5090 D; 445,8 y 709,9 tokens/s respectivamente con la variante HC8.

## Comparativa con modelos similares

| Dato | Este repo | NVFP4 Abliterated | GGUF UD-IQ4_XS | GGUF GSQ-RCO Q4_K_S |
|---|---|---|---|---|
| Origen | ModelOpt NVFP4 de NVIDIA | Edición de satellitedown (rechazos eliminados) | GGUF de Unsloth | GGUF de ISTA-DASLab |
| Tamaño (GiB) | 22,27 (HC8: 21,96) | 21,77 (HC8: 21,46) | 20,15 | 20,99 |
| Drafters incluidos | MTP (ajustado por fussraider) y DFlash2 | MTP (bloque de Qwen del 2026-12-07) | MTP (bloque de Qwen del 2026-12-07) | MTP (ajustado por fussraider) y DFlash2 |
| tok/s sin drafts en RTX 5090 D | 403,6 (HC8: 445,8) | no ejecutado | 396,1 | 371,2 |
| tok/s con drafts | 670,3 (HC8: 709,9) | no ejecutado | 643,5 | 620,5 |
| Perplejidad (misma tabla) | 6,629401 (HC8: 6,637881) | no ejecutado | 6,551992 | no ejecutado |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |

Modelos de la misma categoría fuera del ecosistema Qwen4-35B-A3B: no disponible en la información suministrada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all, el fork del autor; el NInfer upstream no lo soporta. Requiere descargar el motor desde los releases del fork o usar la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- El texto generado puede variar según la forma de ejecución (drafts, expertos en dispositivo o en host); las conversiones GGUF producen los mismos tokens en todas las formas. Es decir, la reproducibilidad determinista no está garantizada.
- La cuantización NVFP4 puede degradar ligeramente ciertas tareas; el autor reporta mayor perplejidad (6,63) que el GGUF UD-IQ4_XS (6,55) sobre la misma tabla de evaluación. Los benchmarks de NVIDIA no son de estas conversiones.
- Los datos de benchmarks de NVIDIA corresponden al checkpoint original y no miden esta reconversión a Q8/Q6, por lo que no deben extrapolarse directamente.
- Riesgo de alucinación inherente a los modelos de lenguaje de 35B con 3B activos: no se han publicado evaluaciones específicas de fidelidad o calibración para esta cuantización.
- Sesgos conocidos: no documentados para este artefacto.
- Idiomas soportados: no disponibles; no hay garantía documentada de rendimiento fuera de los idiomas del entrenamiento original.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se cumplan los términos del texto; no obstante, el autor del artefacto señala que paga las GPU de su bolsillo y ofrece términos de patrocinio individuales, sin que esto constituya una restricción adicional declarada.
- El repositorio tiene 0 likes y 1680 descargas en el momento de la consulta; es un artefacto reciente y con poca validación por parte de terceros.
- La lista de idiomas, la longitud de contexto efectiva y la existencia de tool calling no se documentan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- Modelo base en NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto/patrocinio del autor: https://selit.ski/#contact
- Otros artefactos comparados:
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
  - https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal y Volta)
