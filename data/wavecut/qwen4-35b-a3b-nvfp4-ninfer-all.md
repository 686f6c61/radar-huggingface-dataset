# WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all

## Resumen

Qwen4-35B-A3B NVFP4 NInfer-all es un artefacto de inferencia en formato propietario `.ninfer` (versión v3) que empaqueta la cuantización NVFP4 oficial de NVIDIA (Model Optimizer) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token. Lo publica el usuario WaveCut en Hugging Face como fork de ingeniería orientado a ejecutar el checkpoint en el motor NInfer-all, un fork comunitario de NInfer.

El modelo base combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados con 8 activos más un experto compartido, un bloque MTP (multi-token prediction), una torre de visión y una tabla de embeddings de n-gramas con hashing. La variante NVFP4 reduce el peso del checkpoint a unos 22 GiB, lo que permite decodificación de más de 400 tokens por segundo sin borradores y cerca de 700 con decodificación especulativa automática en una RTX 5090 D.

Su relevancia radica en que es la única conversión de Qwen4-35B-A3B cuyos pesos fueron cuantizados y evaluados por NVIDIA, y en que incluye drafters (MTP ajustado y DFlash2) dentro del propio fichero, algo que las conversiones GGUF comparables no ofrecen en todos los casos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados + 1 compartido, bloque MTP, torre de visión, embedding de n-gramas con hashing |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados con códigos NVFP4 y escalas por bloque, más multiplicador FP32 por matriz); atención, Gated DeltaNet y tabla de tokens en Q8; cabeza en Q6; expertos compartidos en Q8_0; n-gramas de la release (no FP8 del checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (dos ficheros: 22,27 GiB con matrices hyper-connection en BF16 y 21,96 GiB con HC8) |
| Modelo base | nvidia/Qwen4-35B-A3B-NVFP4 (cuantización ModelOpt de Qwen/Qwen4-35B-A3B) |
| Motor de inferencia | NInfer-all (fork de iamwavecut/ninfer, rama master) |
| Tamano del repo | 47,5 GB |

## Arquitectura y entrenamiento

El checkpoint subyacente es una cuantización NVFP4 realizada por NVIDIA con Model Optimizer sobre Qwen4-35B-A3B. La arquitectura es un MoE de 40 capas donde 30 son Gated DeltaNet (mecanismo de atención lineal recurrente) y 10 son atención dispersa, con 256 expertos enrutados de los que se activan 8 por token más un experto compartido. Se añade un bloque MTP (multi-token prediction) para decodificación especulativa, una torre de visión (el pipeline es image-text-to-text) y una tabla de embeddings de n-gramas con hashing.

Los artefactos de este repositorio conservan los expertos enrutados tal como los almacena el checkpoint: códigos NVFP4 y escalas por bloque, con el multiplicador FP32 de cada matriz, que el motor multiplica en sitio. Las matrices hyper-connection se guardan en BF16 en el fichero principal o como filas ggml Q8_0 en la variante HC8 (un redondeo de los valores del checkpoint). El repositorio incluye dos drafters en el propio fichero: un cabeza MTP ajustada por fussraider y DFlash2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento de nivel avanzado, con modo de esfuerzo configurable (los benchmarks de NVIDIA se obtuvieron con effort `xhigh`).
- Comprensión de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida.
- Razonamiento matemático y científico, con resultados destacados en GPQA Diamond, SciCode y MMMU-Pro.
- Generación y edición de código, evaluada en Terminal-Bench 2.1 y SciCode.
- Decodificación especulativa integrada mediante MTP y DFlash2, con ganancia de rendimiento de ~60-65 % en RTX 5090 D.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de alta velocidad en GPU de consumo: el checkpoint NVFP4 ocupa unos 22 GiB y alcanza 403,6 tok/s sin borradores (445,8 con HC8) y 670,3 tok/s con borradores automáticos en una RTX 5090 D, lo que permite servir un MoE de 35B en un único equipo de escritorio.
- Asistente multimodal de escritorio: la torre de visión y el pipeline image-text-to-text permiten consultas sobre capturas, documentos escaneados o diagramas en un flujo local sin depender de la nube.
- Evaluación y benchmarking de cuantizaciones: al ser la única conversión con pesos cuantizados y puntuados por NVIDIA, sirve como referencia para comparar perplejidad (6,629401 en 65.304 objetivos con tabla IQ4_NL) frente a GGUF como UD-IQ4_XS (6,551992) o GSQ-RCO Q4_K_S.
- Investigación en arquitecturas híbridas: las 30 capas Gated DeltaNet más 10 de atención dispersa convierten este checkpoint en un banco de pruebas para estudiar el equilibrio entre atención lineal y atención dispersa en producción.
- Procesamiento de tareas de razonamiento científico y matemático: los resultados de GPQA Diamond (86,70 en NVFP4), SciCode (46,27) y MMMU-Pro (73,36) lo hacen adecuado para pipelines de evaluación de razonamiento con modo de esfuerzo alto.
- Despliegue en entornos con restricciones de memoria: la variante HC8 reduce el tamaño a 21,96 GiB y acelera la decodificación un 10 % sin borradores y un 5-6 % con borradores automáticos, útil cuando la VRAM disponible es ajustada.
- Integración en pipelines de agentes de terminal: Terminal-Bench 2.1 con 85,67 en NVFP4 sugiere buen comportamiento en tareas de ejecución de comandos y edición de código, aunque el soporte de tool calling no está documentado en la información disponible.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint (vLLM, effort `xhigh`); NInfer no los ejecutó:

| | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

Rendimiento medido por el autor en RTX 5090 D:

| | Este repositorio | NVFP4 Abliterated | UD-IQ4_XS | GSQ-RCO Q4_K_S |
|---|---:|---:|---:|---:|
| Tamano (GiB) | 22,27 (HC8: 21,96) | 21,77 (HC8: 21,46) | 20,15 | 20,99 |
| tok/s sin borradores | 403,6 (HC8: 445,8) | no ejecutado | 396,1 | 371,2 |
| tok/s con borradores automáticos | 670,3 (HC8: 709,9) | no ejecutado | 643,5 | 620,5 |
| Perplejidad (65.304 objetivos, tabla IQ4_NL) | 6,629401 (HC8: 6,637881) | no ejecutado con esta tabla | 6,551992 | no ejecutado |

Advertencia del autor: estos benchmarks cubren el checkpoint, no estas conversiones, ya que en los artefactos la atención, Gated DeltaNet y la tabla de tokens (BF16 en el checkpoint) están en Q8, la cabeza en Q6 y los expertos compartidos en Q8_0, y la tabla de n-gramas es la de la release, no la FP8 del checkpoint.

## Requisitos de hardware

- VRAM estimada: unos 22 GiB para los pesos en NVFP4 (21,96 GiB en la variante HC8), más overhead de contexto y KV cache no cuantificado en la información disponible.
- GPU recomendada: RTX 5090 D (donde se midieron los 403,6-709,9 tok/s); el tag `rtx-5090` indica que es el objetivo principal.
- Cabe en GPU de consumo de 24 GB o más (RTX 5090, RTX 4090 con margen ajustado); no cabe en GPUs de 16 GB o menos sin offload.
- Motor de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta, y no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 403,6 tok/s sin borradores y 670,3 tok/s con borradores automáticos en RTX 5090 D (445,8 y 709,9 tok/s respectivamente con HC8). Latencia no disponible.

## Comparativa con modelos similares

| | Este repositorio | NVFP4 Abliterated | UD-IQ4_XS | GSQ-RCO Q4_K_S |
|---|---|---|---|---|
| Origen | Checkpoint NVFP4 ModelOpt de NVIDIA | Edición de satellitedown sobre ModelOpt NVFP4 (sin rechazos) | GGUF de Unsloth | GGUF de ISTA-DASLab |
| Tamano (GiB) | 22,27 (HC8: 21,96) | 21,77 (HC8: 21,46) | 20,15 | 20,99 |
| Drafters incluidos | MTP (cabeza ajustada) y DFlash2 | MTP del bloque de Qwen (2026-12-07) | MTP del bloque de Qwen (2026-12-07) | MTP (cabeza ajustada) y DFlash2 |
| tok/s sin borradores (RTX 5090 D) | 403,6 (HC8: 445,8) | no ejecutado | 396,1 | 371,2 |
| tok/s con borradores | 670,3 (HC8: 709,9) | no ejecutado | 643,5 | 620,5 |
| Perplejidad (IQ4_NL) | 6,629401 (HC8: 6,637881) | no ejecutado | 6,551992 | no ejecutado |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el artefacto no funciona en NInfer upstream ni en otros motores (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- El texto generado depende de la forma de ejecución (borradores, expertos en dispositivo o en host), a diferencia de las conversiones GGUF, que producen los mismos tokens en todas las formas.
- La perplejidad de esta conversión (6,629401) es peor que la del GGUF UD-IQ4_XS (6,551992) con la misma tabla de evaluación, pese a decodificar más rápido.
- Los benchmarks de NVIDIA cubren el checkpoint original, no estos artefactos: la atención, Gated DeltaNet y la tabla de tokens están en Q8 en lugar de BF16, la cabeza en Q6 y los expertos compartidos en Q8_0.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto pide financiación para mantener las GPU de pruebas; no se documentan restricciones adicionales.
- El repositorio tiene 0 likes y 593 descargas, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se documenta soporte de tool calling ni de agentes multi-paso, pese a los buenos resultados en Terminal-Bench 2.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Variante NVFP4 Abliterated: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Variante GSQ-RCO Q4_K_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Contacto del autor: https://selit.ski/#contact
