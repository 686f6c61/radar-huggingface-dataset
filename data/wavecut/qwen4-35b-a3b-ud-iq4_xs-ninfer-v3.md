# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 es un artefacto de cuantización del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Qwen, empaquetado por el usuario WaveCut para el motor de inferencia NInfer. El modelo original cuenta con 35 mil millones de parámetros totales, de los cuales aproximadamente 3 mil millones están activos por token, distribuidos en 40 capas que combinan 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA), 256 expertos enrutados por capa (ocho activos más un experto compartido por token), una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

Este artefacto concreto no es un GGUF estándar: es un fichero `.ninfer` de 20,15 GiB que preserva los bloques de cuantización del GGUF original de Unsloth (UD-IQ4_XS) byte a byte para la mayoría de tensores, re-cuantizando únicamente las matrices de hiper-conexión a Q8_0. Está pensado para ejecutarse en GPUs de consumo como la RTX 3090, y su relevancia radica en ofrecer un modelo multimodal MoE de 35B con contexto largo y decodificación especulativa en un único fichero manejable.

La licencia Apache 2.0 y la inclusión de la torre de visión y el bloque MTP lo convierten en una opción atractiva para despliegues locales de asistentes multimodales, aunque su uso está atado al motor NInfer (rama `master` de `iamwavecut/ninfer-all`), ya que las builds estándar de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con torre de visión y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (expertos gate/up), Q4_K (expertos down), Q8_0 (expertos compartidos, proyecciones QSA, hiper-conexión), Q5_K (capas GDN, matrices MTP), Q6_K (cabeza de salida, proposal head), BF16 (routers, torre de visión, indexer) |
| Idiomas soportados | no disponible (el corpus de ranking del proposal head incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único de 20,15 GiB / 21.638.727.424 bytes); deriva de GGUF UD-IQ4_XS de Unsloth |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas: 30 de ellas usan Gated DeltaNet (una variante de atención lineal con estado recurrente) y 10 usan atención dispersa QSA. Cada capa contiene 256 expertos enrutados, de los cuales se activan ocho por token más un experto compartido, lo que resulta en unos 3B de parámetros activos sobre 35B totales. Incorpora además un embedding n-gram con hash (tabla publicada por separado), una torre de visión para entrada image-text-to-text y un bloque MTP con cabeza de propuesta para decodificación especulativa.

El artefacto de WaveCut preserva la cuantización del GGUF de Unsloth: los expertos enrutados mantienen IQ4_XS en gate/up y Q4_K en down, con disposición expert-major (cada experto es un rango contiguo de bytes). Las matrices de hiper-conexión se re-cuantizan de Q6_K/Q5_K a Q8_0 mediante el redondeo de referencia de ggml. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF revisado `400b9113` de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con arquitectura MoE de gran capacidad.
- Procesamiento de imágenes y vídeo mediante la torre de visión incluida (pipeline image-text-to-text), con preprocesadores de imagen y vídeo de la release.
- Decodificación especulativa mediante el bloque MTP y su proposal head (131.072 filas de la cabeza de salida, incluyendo 1.024 tokens frecuentes en ruso).
- Embedding n-gram con hash para mejorar la representación de secuencias (tabla externa requerida).
- Capacidades multilingües: no documentadas explícitamente, aunque la presencia de tokens rusos en el proposal head sugiere cobertura al menos parcial de ese idioma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede procesar imágenes y texto en una sola pasada gracias a la torre de visión de 0,9 GB incluida en el artefacto, lo que permite desplegar un asistente que describe imágenes, responde preguntas sobre capturas o extrae información de documentos escaneados en una RTX 3090.
- Inferencia en GPU de consumo: con 20,15 GiB de pesos cuantizados y ~3B de parámetros activos, el modelo cabe en GPUs de 24 GB (RTX 3090, 4090) y ofrece un throughput elevado por la activación dispersa de expertos, adecuado para prototipado e investigación local.
- Generación de código asistida: la arquitectura MoE con 35B totales proporciona capacidad de razonamiento y generación de código superior a modelos densos de 7-13B, mientras que los 3B activos mantienen la latencia baja para autocompletado en editores.
- Decodificación especulativa de alto rendimiento: el bloque MTP con proposal head permite generar borradores de varios tokens por paso, acelerando la inferencia en escenarios de generación larga como resúmenes de documentos o traducción.
- Procesamiento de vídeo: los preprocesadores de vídeo incluidos permiten tareas de descripción, indexación o moderación de contenido audiovisual en pipelines locales.
- Investigación en arquitecturas híbridas: al combinar Gated DeltaNet y atención dispersa, el modelo sirve como banco de pruebas para estudiar el equilibrio entre atención lineal y atención completa en modelos MoE multimodales.
- Despliegue con contexto largo: aunque la longitud exacta de contexto no está documentada, la mezcla de capas lineales y dispersas está diseñada para manejar secuencias extensas, útil en análisis de documentos largos o conversaciones multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,15 GiB solo para los pesos del modelo, más overhead de contexto KV, estado recurrente de las capas GDN y buffers del motor; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: RTX 3090 (24 GB, mencionada explícitamente en los tags), RTX 4090 (24 GB), A100 40/80 GB, H100 para despliegues de mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; en GPUs de 16 GB no cabe sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `e626020593` o posterior); las builds estándar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI en su formato `.ninfer`.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP debería reducir la latencia por token respecto a decodificación autoregresiva estándar, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 | 35B | ~3B | no disponible | Apache 2.0 | `.ninfer` / NInfer-all |
| Qwen4-35B-A3B (GGUF Unsloth UD-IQ4_XS) | 35B | ~3B | no disponible | Apache 2.0 | GGUF / llama.cpp, Ollama, etc. |
| Qwen4-35B-A3B (pesos originales Qwen) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / transformers, vLLM |

La comparativa se limita al mismo modelo base en distintos empaquetados, ya que no se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada. La diferencia clave del artefacto NInfer-v3 es la preservación byte a byte de los bloques de cuantización y la integración del bloque MTP actualizado, a costa de requerir un motor específico.

## Limitaciones y advertencias

- Dependencia de motor: el fichero solo funciona con NInfer-all (rama `master`, commit `e626020593` o posterior); las builds estándar de NInfer lo rechazan. Esto limita la portabilidad frente a GGUF estándar.
- Tabla n-gram externa: el componente n-gram no está incluido en el fichero principal; requiere descargar `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3` o una tabla equivalente con el mismo hash y geometría.
- Actualización del bloque MTP: si se descargó el fichero antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe descargarse de nuevo; las cachés de disco y perfiles de expertos previos quedan invalidados.
- Riesgo de alucinación: no documentado en la información disponible, pero inherente a los modelos de lenguaje de gran escala.
- Sesgos conocidos: no disponibles; el corpus de ranking del proposal head incluye 1.024 tokens frecuentes en ruso, lo que puede introducir un sesgo lingüístico en los borradores de decodificación especulativa.
- Idiomas soportados: no documentados oficialmente; la cobertura multilingüe no está garantizada más allá de lo que indique el modelo base.
- Longitud de contexto: no especificada en la información proporcionada; debe consultarse la model card de Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue práctico está condicionado por la disponibilidad y madurez del motor NInfer-all.
- Proyecto mantenido por un único autor que solicita patrocinio para costear las GPUs de desarrollo; riesgo de continuidad a medio plazo.

## Enlaces

- [Hugging Face: WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3](https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3)
- [Modelo base GGUF: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Commit del bloque MTP actualizado: e45bb952](https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f)
- [Tabla n-gram: WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3](https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3)
- [Motor NInfer: Neroued/ninfer](https://github.com/Neroued/ninfer)
- [NInfer-all: iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
- [Commit requerido de NInfer-all: e626020593](https://github.com/iamwavecut/ninfer-all/commit/e626020593)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases)
- [Contacto del autor (patrocinio)](https://selit.ski/#contact)
