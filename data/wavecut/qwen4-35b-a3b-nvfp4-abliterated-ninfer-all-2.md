# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal desarrollado por Qwen (Alibaba) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la model card del artefacto. WaveCut publica en este repositorio una conversión optimizada para NInfer-all, el fork del motor de inferencia NInfer mantenido por el propio autor, que exige ese fork porque las familias de modelos y formatos `gguf_*` de referencia no están soportadas en NInfer upstream.

La cadena de derivación es la siguiente: el checkpoint original Qwen/Qwen4-35B-A3B se cuantizó a NVFP4 con ModelOpt (Integral-Inference/Qwen4-35B-A3B-NVFP4), después se editaron siete matrices de salida de atención en BF16 para eliminar rechazos (satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated) y finalmente se generaron dos artefactos NInfer v3, que el autor recomienda usar conjuntamente. El resultado es un modelo multimodal (texto e imagen) que cabe en GPU de consumo de gama alta.

Es relevante porque permite ejecutar un MoE de 35B con ventana de contexto nativa y visión sobre tarjetas RTX 5090, RTX 4090 o incluso RTX 3090, con cuantización NVFP4 en los expertos enrutados y un bloque MTP (multi-token prediction) incluido en cada fichero para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa), 256 expertos enrutados, 8 activos más 1 compartido, MTP block y torre de visión |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (códigos NVFP4 + escalas por bloque + multiplicador FP32 por matriz); BF16 en el resto de matrices; capas de atención editadas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos NInfer v3 con códigos NVFP4 y `gguf_*` de NInfer-all; tamaño del repo 46,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas, de las cuales 30 son Gated DeltaNet (atención lineal) y 10 son capas de atención dispersa. Cada token activa 8 de los 256 expertos enrutados más un experto compartido, lo que da un cómputo efectivo de aproximadamente 3B parámetros sobre un total de 35B. Incluye además un embedding n-gram con hashing, una torre de visión y un bloque MTP con cabecera de propuesta. El bloque MTP fue actualizado el 7 de diciembre de 2026 tomando los tensores de Qwen/Qwen4-35B-A3B-FP8 (revisión `aeea6b31`); el resto de pesos permanece idéntico bit a bit, por lo que la generación sin borradores MTP no cambia.

Los detalles de datos de entrenamiento (tokens vistos, composición del corpus, RLHF o DPO) no están disponibles en la información consultada. La cuantización NVFP4 proviene de ModelOpt (Integral-Inference/Qwen4-35B-A3B-NVFP4). Sobre esa base se editaron siete matrices de salida de atención en BF16 para eliminar rechazos; la model card del checkpoint satélite reporta 21 rechazos sobre 340 prompts de evaluación frente a 285 de la cuantización sin editar, y una divergencia KL de 0,00816 en respuestas inocuas. Esos números los aporta el autor del checkpoint y NInfer no los ha medido de nuevo.

## Capacidades

- Generación de texto y de texto a partir de imágenes (pipeline `image-text-to-text`).
- Razonamiento multi-turno y generación de código (capacidades implícitas de la familia Qwen4).
- Decodificación especulativa mediante el bloque MTP incluido en cada artefacto.
- Inferencia acelerada en CUDA con NVFP4 sobre GPUs Ada, Blackwell y anteriores (compatibilidad declarada con RTX 5090, RTX 4090 y RTX 3090).
- Comportamiento con rechazos reducido gracias a la edición abliterada de siete matrices de salida de atención.
- Capacidades multilingües y de tool calling: no confirmadas en la información disponible.

## Casos de uso

- Inferencia local de alto rendimiento en una única RTX 5090: el artefacto NVFP4 con MTP permite ejecutar un MoE de 35B activando 3B por token, lo que reduce VRAM y latencia frente a un FP8 o BF16 equivalente.
- Análisis de imágenes en local para prototipado: la torre de visión incluida permite tareas de image-text-to-text sin dependencias de API externas.
- Despliegue en estaciones de trabajo con RTX 4090 o 3090: la cuantización NVFP4 y los artefactos NInfer-all están pensados para GPUs de consumo, más económicas que A100/H100.
- Evaluación de modelos "abliterated": útil para proyectos de investigación que necesiten medir el impacto de eliminar rechazos en tareas de generación abierta, con la caveat de que los números de reducción son del autor.
- Integración con pipelines de NInfer/NInfer-all: el formato `ninfer` y los `gguf_*` de NInfer-all encajan directamente en el runtime; no basta con vLLM o llama.cpp estándar.
- Experimentación con MTP/speculative decoding: cada artefacto incluye la cabecera de propuesta del bloque MTP, lo que facilita comparar throughput con y sin borradores.
- Uso multimodal con contexto largo: si el checkpoint base Qwen4-35B-A3B declara ventana amplia (no disponible aquí), encaja en tareas de resumen de documentos extensos con imágenes, aunque la ventana exacta no se documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente dos métricas del checkpoint abliterated (21 rechazos de 340 prompts frente a 285 sin editar, y KL de 0,00816) y las cifras de throughput del 7 de diciembre de 2026 asociadas a commits concretos de NInfer-all, sin valores numéricos detallados en el fragmento disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras exactas; el tamaño del repositorio es 46,4 GB y la cuantización NVFP4 reduce los expertos enrutados frente a FP8/BF16.
- GPU recomendadas por el autor: RTX 5090, RTX 4090, RTX 3090. No se mencionan A100, H100 ni otras placas de datacenter como objetivo.
- Cabe en consumer GPU: sí, en las tres anteriores según etiquetas y nota de la model card; también se menciona la imagen Docker con CUDA 12.9 para Pascal y Volta (por ejemplo, GTX 10-series y V100).
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, commit `114783843a` o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). NInfer upstream no soporta estos ficheros; vLLM, llama.cpp u Ollama no se listan como compatibles.
- Latencia y throughput: no disponibles. Se requiere al menos el commit `114783843a` para reproducir las velocidades medidas el 2026-12-07.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Cuantización | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all (este) | ~3B (sobre 35B totales) | NVFP4 en expertos, BF16 resto, abliterated en 7 matrices | Apache 2.0 | NInfer-all | Incluye visión y MTP actualizado; 46,4 GB |
| WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all | ~3B | NVFP4 (sin editar) | Apache 2.0 | NInfer-all | Cuantización de NVIDIA del release stock |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all | ~3B | IQ3_XXS | Apache 2.0 | NInfer-all | 16,10 GiB, conversión GGUF uncensored |
| WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all | ~3B | Q4_K_M | Apache 2.0 | NInfer-all | 22,31 GiB, conversión GGUF uncensored |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | ~3B | NVFP4, abliterated | Apache 2.0 | ModelOpt/otras | Base directa de este artefacto |

## Limitaciones y advertencias

- Requiere NInfer-all (fork de NInfer). NInfer upstream rechaza estos ficheros y otros runtimes como vLLM, llama.cpp u Ollama no están soportados según la model card.
- Los artefactos se distribuyen como dos ficheros complementarios; la model card indica que deben usarse juntos.
- El bloque MTP se actualizó el 7 de diciembre de 2026: si se descargaron ficheros antes, hay que volver a bajarlos; las cachés de contexto en disco o perfiles de expertos generados con la versión anterior deben recrearse.
- La edición abliterated degrada parcialmente la fidelidad de las respuestas (KL 0,00816 según el autor) y elimina rechazos de seguridad: no es apta para despliegues que requieran alineamiento estricto.
- Los datos de rechazos reducidos y divergencia KL no han sido verificados por NInfer.
- Idiomas soportados y contexto máximo no documentados en la información consultada.
- Licencia Apache 2.0: uso comercial permitido bajo los términos estándar, sin necesidad de acuerdo adicional con WaveCut.
- Sesgos conocidos: no disponibles más allá de las limitaciones genéricas de la familia Qwen4.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
- Checkpoint base (abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantización NVFP4 de ModelOpt: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de modelos de NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- Commit mínimo de soporte: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit para reproducir velocidades: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Otros artefactos comparables: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all
