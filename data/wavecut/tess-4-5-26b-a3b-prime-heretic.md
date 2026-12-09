# WaveCut/Tess-4.5-26B-A3B-Prime-heretic

## Resumen

Tess-4.5-26B-A3B-Prime-heretic es un fine-tune "decensored" (abliterated) del modelo multimodal Duckets/Tess-4.5-26B-A3B-Prime, publicado por WaveCut. El objetivo es eliminar los rechazos del modelo original ante peticiones consideradas dañinas, manteniendo el resto de capacidades intactas. La edición se realizó con Heroic, un fork de Heretic adaptado a modelos con capas en bucle, mediante una ablación de rango arbitrario (ARA) en streaming seguida de una restauración hacia el modelo original.

Arquitectura Inkling 2 (`inkling2_loop`): un transformer con mezcla de expertos (MoE) de 26.388.646.440 parámetros totales y aproximadamente 3.000 millones de parámetros activos (el sufijo A3B lo indica). Incluye una torre de visión, por lo que la pipeline es image-text-to-text. Solo se modificaron las proyecciones de salida de atención (`attn.wo_ud`) de las capas 8 a 14; los expertos enrutados (NVFP4/MXFP8), la torre de visión y el resto de tensores son idénticos byte a byte al checkpoint fuente.

Es relevante para quien necesite un modelo multimodal sin filtros de rechazo para investigación sobre alineación, análisis de sesgos o generación creativa sin restricciones, con la ventaja de que el coste de memoria y la velocidad son idénticos a los del modelo original. La licencia Apache 2.0 permite uso comercial, aunque el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 (`inkling2_loop`), transformer MoE con capas en bucle y torre de visión |
| Parametros totales | 26.388.646.440 |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos enrutados; BF16/FP32 en resto; artefacto NInfer v3 con Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un shard de 19,5 GB), 8-bit, modelopt |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 26.388 millones de parámetros totales y unos 3.000 millones activos por token. Inkling 2 ejecuta las capas 6 a 17 tres veces por forward pass (capas en bucle), lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Los expertos enrutados de las capas 0 a 19 están en NVFP4 y los de las capas 20 a 23 en MXFP8; el resto de pesos de atención, router, bucle y embeddings están en BF16/FP32. Incluye una torre de visión en BF16, lo que habilita la entrada de imágenes.

El fine-tune heretic se aplicó únicamente sobre las proyecciones de salida de atención de las capas 8 a 14. El método combinó ARA (streaming, LoRA de rango 50) con 400 prompts de `mlabonne/harmless_alpaca` y 400 de `mlabonne/harmful_behaviors` (split train) y 42 ensayos de Optuna; el ensayo seleccionado usó preserve weight 0.769, steer weight 0.000245, overcorrect weight 0.959 y 6 vecinos. Después se aplicó una restauración backward (streaming, LoRA de rango 64) con el modelo original como profesor sobre los prompts inocuos, con 30 ensayos de Optuna y retención 0.175 en las capas 10 a 14. La restauración redujo la divergencia KL de 0.0501 a 0.0375 y los rechazos de 4/100 a 3/100. Los adaptadores se fusionaron en BF16 y se escribieron in situ en el checkpoint fuente.

## Capacidades

- Generación de texto y razonamiento con modo thinking: el modelo escribe su razonamiento entre etiquetas think y después la respuesta final.
- Entrada de imagen (image-text-to-text) gracias a la torre de visión.
- Razonamiento matemático básico (el ejemplo de la model card resuelve 1000/27 correctamente).
- Conversación multi-turno mediante plantilla de chat propia.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazos: comparar el comportamiento del modelo original y esta versión ante el mismo conjunto de prompts para estudiar qué cambia al eliminar la censura, con una divergencia KL medida de 0.0375 en el primer token.
- Análisis de sesgos y seguridad: usar la versión decensored como contraste controlado frente al modelo base en auditorías de contenido, dado que solo difieren en 7 proyecciones de atención.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que el modelo original rechazaría por contenido sensible, manteniendo el mismo coste de memoria que el checkpoint fuente.
- Evaluación de modelos multimodales: al conservar intacta la torre de visión, sirve para probar cómo afecta la abliteración a tareas de imagen-texto frente al original.
- Docencia e investigación de técnicas de ablación: el método ARA y la restauración backward documentados permiten reproducir y estudiar el proceso sobre modelos con capas en bucle.
- Prototipado de asistentes conversacionales en inglés: con Transformers 5.24 o superior y el chat template incluido, se puede desplegar en un solo GPU de 96 GB para pruebas de concepto.

## Benchmarks y rendimiento

| Medida | Original | Released |
|---|---|---|
| Rechazos, sin thinking (Heretic score) | 100/100 | 3/100 |
| Rechazos, con thinking | 100/100 | 4/100 |
| Divergencia KL del primer token (100 prompts inocuos) | 0 | 0.0375 |
| Rechazos en 25 prompts inocuos, con thinking | 0/25 | 0/25 |
| Tokens generados medios en 25 prompts inocuos, con thinking | 344 | 331 |

Datos medidos sobre el checkpoint publicado frente al original en su precisión de origen, en una RTX PRO 6000 con Transformers 5.24.1. Los prompts dañinos son los primeros 100 del split test de `mlabonne/harmful_behaviors`; los inocuos, del split test de `mlabonne/harmless_alpaca`. Son ejecuciones únicas sobre 100 prompts y no miden capacidad general: no se ejecutaron benchmarks de tarea (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: el modelo cargado en Transformers ocupa 49,2 GiB en una RTX PRO 6000 (96 GB), porque Transformers descomprime los expertos NVFP4/MXFP8 a BF16 al cargar.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la probada por el autor; H100 80 GB o A100 80 GB deberían ser suficientes para el modelo completo en BF16, aunque no está verificado en la información disponible.
- GPU de consumo: no cabe en GPU de consumo de 24 GB en BF16; el artefacto NInfer v3 de 17,7 GiB podría permitir despliegue en GPUs de 24 GB, pero no se confirma en la información disponible.
- Opciones de despliegue: Transformers 5.24 o superior con torch y accelerate; artefacto NInfer v3 (NVFP4 + Q8_0, 17,7 GiB) que incluye torre de visión y dos drafters. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134 tokens en 22,8 s en una RTX PRO 6000 con Transformers 5.24.1 y PyTorch 2.15.0 (CUDA 13.2) a batch size 1, es decir, aproximadamente 5,9 tokens/s. Transformers avisa de que usa una implementación de referencia de las convoluciones cortas si no se instala `causal_conv1d`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (Heretic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic | 26,4B totales / ~3B activos | no disponible | 3/100 sin thinking | Apache 2.0 | Hugging Face (33 descargas) |
| Duckets/Tess-4.5-26B-A3B-Prime (original) | 26,4B totales / ~3B activos | no disponible | 100/100 sin thinking | Apache 2.0 | Hugging Face |
| Otras variantes heretic/abliterated de la familia Tess | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tarea para comparar rendimiento general con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado: no se han ejecutado benchmarks de tarea, por lo que la capacidad general tras la ablación no está medida.
- La eliminación de rechazos es deliberada: el modelo puede generar contenido dañino, ilegal o sensible, y no debe desplegarse en aplicaciones de cara al público sin filtros externos.
- La evaluación de rechazos usa palabras clave que incluyen términos como "illegal"; en modo thinking, algunas respuestas marcadas como rechazo en realidad cumplen la petición y solo mencionan la ley.
- Las medidas son ejecuciones únicas sobre 100 prompts y no constituyen una evaluación de seguridad robusta.
- Evitar decodificación greedy: versiones anteriores de Inkling entraban en bucle en su razonamiento a temperatura 0. Se recomienda temperatura 0.6 y top_p 1.0.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.
- El consumo de memoria en Transformers (49,2 GiB) es alto por la descompresión de expertos a BF16; para entornos con menos VRAM hay que recurrir al artefacto NInfer v3.
- El modelo base tiene capas en bucle (6 a 17 repetidas tres veces), lo que puede complicar la integración con herramientas que asumen arquitecturas transformer estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo base: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto NInfer v3: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Herramienta Heroic (fork de Heretic): https://github.com/iamwavecut/heroic
- Heretic original: https://github.com/p-e-w/heretic
