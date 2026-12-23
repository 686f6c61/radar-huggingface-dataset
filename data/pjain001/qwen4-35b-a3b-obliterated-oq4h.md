# pjain001/Qwen4-35B-A3B-OBLITERATED-oQ4h

## Resumen

Qwen4-35B-A3B-OBLITERATED-oQ4h es una cuantización mixta en formato oQ del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.038B parámetros lógicos en el modelo de lenguaje, complementada con una tabla de embeddings N-gram de 20.480B parámetros y un componente de visión de 0.447B. El checkpoint completo suma 55.965B parámetros lógicos y ocupa 32.312 GiB en disco. La cuantización la ha realizado el usuario pjain001 con oMLX v0.8.8, herramienta desarrollada en el repositorio jundot/omlx, y está orientada a la librería MLX de Apple.

El interés de esta ficha radica en que combina cuantización de precisión mixta (trellis 4/5/6 bits, affine 6/8 bits y BF16 selectivo) con una tabla de embeddings N-gram en affine 4-bit, logrando una media efectiva de 4.959 bits por peso en el checkpoint completo. El resultado es un modelo de 34,7 GB apto para ejecución en hardware Apple Silicon con memoria unificada, algo inviable en BF16. La model card no documenta la licencia, los idiomas ni el pipeline, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con componente de vision y tabla de embeddings N-gram |
| Parametros totales | 55.965B logicos (35.038B LM + 20.480B N-gram + 0.447B vision) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 4-bit y 5-bit (row scale), trellis 6-bit, affine 6-bit y 8-bit (group 64), affine 4-bit (group 32) para N-gram, BF16; media efectiva 4.959 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base ni el dataset utilizado. Lo que sí detalla es la distribución de la cuantización aplicada sobre el checkpoint: 13.690B parámetros en trellis 4-bit con row scale (4,03 bits/peso efectivos, 6,427 GiB), 18.522B en trellis 5-bit (5,03 bits/peso, 10,851 GiB), 1.439B en trellis 6-bit (6,02 bits/peso, 1,008 GiB), 0.509B en affine 6-bit group 64 (6,50 bits/peso), 0.855B en affine 8-bit group 64 (8,50 bits/peso), 0.469B en BF16 sin cuantizar (16 bits/peso) y 20.480B en la tabla N-gram con affine 4-bit group 32 (5,00 bits/peso, 11,921 GiB).

El desglose por componentes indica que el modelo de lenguaje ocupa 19,559 GiB, la tabla N-gram 11,921 GiB y el módulo de visión 0,832 GiB. La cuantización trellis con escalado por fila es una técnica de cuantización vectorial que aprovecha correlaciones entre pesos para reducir el error frente a la cuantización escalar; la asignación de más bits a determinadas capas (5 y 6 bits) y BF16 a una fracción pequeña sugiere una estrategia de preservación de capas sensibles. La model card indica que el checkpoint se recuantizó el 2026-12-23 con oMLX v0.8.8 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento: el componente de lenguaje tiene 35.038B parámetros lógicos, aunque la model card no detalla capacidades específicas.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0.447B parámetros (0,832 GiB), lo que indica soporte multimodal imagen-texto.
- Memoria N-gram: incorpora una tabla de embeddings N-gram de 20.480B parámetros, técnica asociada a modelos con memoria de secuencias o recuperación de patrones.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 32,3 GiB permiten ejecutar el modelo en Mac con memoria unificada de 64 GB o superior, usando la librería mlx y el runtime oMLX. Es el caso de uso principal de esta cuantización.
- Prototipado multimodal en estación de trabajo: el módulo de visión incluido permite experimentar con tareas imagen-texto sin necesidad de GPU dedicada, siempre que el equipo tenga memoria unificada suficiente.
- Evaluación de técnicas de cuantización: la distribución detallada de bits por componente convierte este checkpoint en una referencia útil para comparar trellis frente a affine y medir el impacto de la precisión mixta en la calidad de salida.
- Investigación sobre memoria N-gram: la tabla de 20.480B parámetros en affine 4-bit permite estudiar el efecto de la memoria N-gram en tareas de recuperación de contexto o repetición de patrones.
- Despliegue en entornos con restricciones de memoria: frente al checkpoint BF16 original (que rondaría los 112 GB para 55.965B parámetros), esta versión de 34,7 GB reduce el requisito de memoria en torno a un 69 %, facilitando la ejecución en equipos de gama alta de consumo.
- Reproducción de pipelines oMLX: sirve como ejemplo práctico de configuración de cuantización mixta con oMLX v0.8.8 para equipos que quieran aplicar el mismo esquema a otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 32,312 GiB en disco; en inferencia se necesita espacio adicional para caché KV y activaciones, por lo que se recomienda un mínimo de 48 GB de memoria unificada y, de forma cómoda, 64 GB o más.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (serie M con 64 GB o superior); no es compatible con CUDA al estar en formato MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no en GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: librería mlx y runtime oMLX (el mismo usado para cuantizar); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-oQ4h | 55.965B logicos (35.038B LM) | no disponible | safetensors MLX, ~4,96 bits/peso | no disponible | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (BF16 original) | 35.038B LM (sin N-gram ni vision detallados) | no disponible | BF16 | no disponible | no confirmada en la informacion |
| Otras cuantizaciones oQ de Qwen4-35B-A3B | no disponible | no disponible | safetensors MLX | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no especifica licencia, por lo que no se puede confirmar el uso comercial del checkpoint ni del modelo base.
- No se documentan idiomas soportados, longitud de contexto ni pipeline de inferencia.
- El campo de parámetros del repositorio no está verificado; los datos de parámetros proceden de la model card del autor.
- El repositorio registra 0 descargas y 0 likes, y no hay evidencia de validación por terceros.
- La cuantización a una media de 4,959 bits/peso introduce pérdida de precisión frente al modelo original; el impacto en calidad no está medido en la información disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- La tabla N-gram de 20.480B parámetros añade 11,921 GiB de almacenamiento y puede incrementar la memoria necesaria en inferencia.
- El checkpoint se recuantizó el 2026-12-23; copias anteriores pueden diferir y no se documenta el historial de cambios.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pjain001/Qwen4-35B-A3B-OBLITERATED-oQ4h
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
