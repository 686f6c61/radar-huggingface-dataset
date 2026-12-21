# YanFang/VisionWeave-Qwen3.5-4B-BF16

## Resumen

VisionWeave-Qwen3.5-4B-BF16 es un fine-tune personal y no oficial de Qwen/Qwen3.5-4B desarrollado por el usuario YanFang, que implementa la técnica VisionWeave de compresión de tokens visuales. El modelo incorpora un router aprendido que examina cada bloque elegible de 2 × 2 tokens visuales y decide si envía los cuatro tokens originales o un único token agrupado (pooled) al modelo de lenguaje, reduciendo así el coste computacional en tareas de imagen y vídeo sin degradar el rendimiento de forma significativa.

El checkpoint exportado corresponde al paso 1.625 de la etapa 3 de entrenamiento e incluye los pesos en BF16 (con cinco tensores en FP32), tokenizador, plantilla de chat y procesadores necesarios para inferencia. Se distribuye en cinco shards de SafeTensors que ocupan aproximadamente 8,83 GiB y contiene 867 tensores en total.

Su relevancia radica en que demuestra que es posible comprimir tokens visuales de forma adaptativa (con ahorros del 21-45 % según la modalidad) manteniendo o incluso mejorando ligeramente las puntuaciones en benchmarks de vídeo, lo que resulta útil para despliegues con presupuesto de contexto limitado o para acelerar la inferencia multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con router de compresión de tokens visuales (fine-tune de Qwen3.5-4B) |
| Parametros totales | No disponible (el repo indica "4B" en el nombre, pero el conteo no está verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de hasta 24.576 tokens) |
| Tipos de cuantizacion | BF16 (exportación principal); FP32 en 5 tensores; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (5 shards, 867 tensores: 862 BF16 y 5 FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como estudiante y utiliza una copia congelada del mismo como profesor. La innovación principal es el router de VisionWeave: para cada bloque elegible de 2 × 2 tokens visuales, un router aprendido calcula una puntuación y, si supera el umbral por defecto de 0,5, agrupa el bloque en un único token pooled antes de pasarlo al modelo de lenguaje. El sesgo calibrado ya está integrado en los pesos exportados.

El entrenamiento se dividió en tres etapas. La etapa 1 actualizó solo el pooler visual durante 5.257 pasos con batch global de 32 secuencias empaquetadas. La etapa 2 entrenó el router y la cabeza de puntuación con routing suave, KL forward y una pérdida de balance por ejemplo (coeficiente 0,02) durante 2.500 pasos con batch de 64. La etapa 3 ajustó el pooler y el modelo de lenguaje completo (incluidas las embeddings atadas y los pesos de salida) con routing duro y KL forward durante 1.625 pasos con batch de 512 trayectorias, sobre 831.585 trayectorias únicas de entrenamiento. Esta etapa se ejecutó en 32 GPUs H20 con 16 pasos de acumulación de gradiente, cómputo BF16, pesos entrenables y estados del optimizador en FP32, secuencias sin empaquetar de hasta 24.576 tokens, presupuesto de imagen de 2.048 tokens visuales nativos y un máximo de 32 fotogramas de vídeo. El profesor congelado puntuaba las respuestas en línea, normalizando las probabilidades sobre los 512 tokens principales del profesor a temperatura 1 y promediando la KL forward.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Compresión adaptativa de tokens visuales mediante router aprendido con umbral configurable (por defecto 0,5).
- Procesamiento de vídeo con presupuesto de píxeles configurable y alineación de 64 píxeles.
- Razonamiento multimodal (seis tareas de razonamiento evaluadas con thinking habilitado).
- Modo thinking desactivable (las evaluaciones de imagen usaron decodificación greedy con thinking desactivado).
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Integración con SGLang mediante un fork fijado que gestiona el routing y las posiciones visuales `routed_native`.
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Atención al cliente con imágenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotografías, y el router reduce el número de tokens visuales enviados al LLM, abaratando el coste por consulta en despliegues con muchas imágenes pequeñas.
- Análisis de documentos escaneados: para tareas de OCR y comprensión de documentos, la compresión de tokens visuales permite procesar páginas con menos contexto consumido, lo que facilita encajar más páginas en la ventana del modelo.
- Procesamiento de vídeo a gran escala: con ahorros de tokens del 45 % en vídeo, el modelo es adecuado para pipelines de análisis de fotogramas (detección de eventos, resumen de clips) donde el presupuesto de contexto es el cuello de botella.
- Evaluación de razonamiento visual: en tareas como MMMU-Pro o CharXiv, el modo thinking permite obtener respuestas razonadas manteniendo un ahorro de tokens del 15-35 %.
- Despliegue en servidores con GPUs de gama media: al reducir el número de tokens visuales, el modelo puede servirse con menor memoria de caché y mayor throughput en GPUs como H20 o A100.
- Investigación en compresión de tokens: el checkpoint sirve como referencia reproducible para estudiar routing adaptativo de tokens visuales, con scripts de verificación (`verify_checkpoint.py`) y runtime incluidos.
- Prototipado de asistentes multimodales: la inclusión de tokenizador, plantilla de chat y procesadores en el export facilita montar demos de image-text-to-text con SGLang.

## Benchmarks y rendimiento

| Suite | Entrada | Preguntas | Base Qwen3.5-4B | VisionWeave | Δ | Ahorro |
|---|---:|---:|---:|---:|---:|---:|
| Imagen, 14 configuraciones | `exact512`, 512 tokens por imagen | 22.168 | 73,08 | 72,19 | -0,89 | 21,28 % |
| Imagen, 14 configuraciones | `native4096`, hasta 4.096 tokens por imagen | 22.168 | 72,58† | 78,00 | — | 23,17 % |
| Vídeo, 3 benchmarks | `exact512`, 512 tokens por paso temporal de dos fotogramas | 6.037 | 63,73 | 63,86 | +0,12 | 45,81 % |
| Vídeo, 3 benchmarks | `original`, presupuesto de píxeles por defecto | 6.037 | 63,47 | 63,53 | +0,06 | 45,16 % |

† La decodificación difiere: en `native4096` el modelo base usó thinking en las 14 tareas, mientras que VisionWeave lo usó en las seis tareas de razonamiento. En las seis tareas de razonamiento con ajustes de generación emparejados (9.400 preguntas), el modelo base promedió 71,26 y VisionWeave 70,45 (Δ -0,81).

En `native4096`, MMMU-Pro vision-only obtuvo 64,80 con un 35,35 % de ahorro de tokens, y CharXiv reasoning obtuvo 68,80 con un 15,33 % de ahorro. Ocho configuraciones de imagen usaron decodificación greedy con thinking desactivado; seis configuraciones de razonamiento muestrearon con thinking activado. Un Qwen3.8-27B denso separado sirvió como extractor de respuestas para tareas de imagen seleccionadas y sustituyó al juez oficial en 50 preguntas de traducción VideoOCR. La evaluación de vídeo muestreó a 2 fps objetivo con un máximo de 64 fotogramas y decodificación greedy con thinking desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia: el export BF16 ocupa aproximadamente 8,83 GiB en pesos; hay que sumar memoria para activaciones del encoder y caché del modelo de lenguaje (no cuantificada en la información disponible).
- GPUs recomendadas: las evaluaciones históricas se ejecutaron en NVIDIA H20; el ejemplo de despliegue asigna GPU 0 al encoder visual y GPU 1 al modelo de lenguaje, por lo que se recomienda un mínimo de dos GPUs.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el runtime requiere CUDA 12.9 y compilador C++ para kernels JIT.
- Opciones de despliegue: runtime VisionWeave incluido con fork fijado de SGLang (`visionweave.serve`), con parámetros `--encoder-gpus`, `--gpus`, `--image-tokens` y `--route-threshold`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entorno verificado: Linux x86-64, Python 3.12, CUDA 12.9, PyTorch 2.13.0+cu129 y Transformers 5.12.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionWeave-Qwen3.5-4B-BF16 | No disponible (nombre indica 4B) | No disponible | 72,19 (`exact512`) / 78,00 (`native4096`) | No disponible | Hugging Face (repo personal) |
| Qwen/Qwen3.5-4B (base) | 4B (según nombre) | No disponible | 73,08 (`exact512`) / 72,58† (`native4096`) | No disponible | Hugging Face |
| Qwen3.8-27B denso | 27B | No disponible | No disponible (usado como extractor/juez) | No disponible | No disponible |

La comparativa directa más relevante es contra el modelo base Qwen3.5-4B: VisionWeave sacrifica 0,89 puntos en `exact512` a cambio de un 21,28 % de ahorro de tokens, y en `native4096` mejora 5,42 puntos con un 23,17 % de ahorro, aunque con ajustes de decodificación distintos. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una reproducción personal y no oficial; no cuenta con el respaldo del equipo de Qwen ni de un proceso de revisión formal.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- El modelo requiere un runtime específico (VisionWeave con fork fijado de SGLang) y no funciona con pilas estándar de inferencia sin adaptación.
- El umbral de routing (0,5) y el sesgo calibrado están integrados en los pesos; cambiarlos puede alterar el equilibrio entre ahorro de tokens y calidad.
- En `native4096` las comparaciones con el base no son estrictamente equivalentes porque la configuración de thinking difiere entre ambos.
- En las seis tareas de razonamiento con ajustes emparejados, VisionWeave rinde ligeramente peor que el base (Δ -0,81), lo que indica un pequeño coste en razonamiento puro.
- El checkpoint corresponde a un paso intermedio (1.625 de la etapa 3), no necesariamente al óptimo final.
- Riesgo de alucinación inherente a los modelos de lenguaje multimodal; no se documentan mitigaciones específicas.
- El despliegue requiere al menos dos GPUs según el ejemplo oficial, lo que limita su uso en entornos de una sola GPU.

## Enlaces

- Hugging Face: https://huggingface.co/YanFang/VisionWeave-Qwen3.5-4B-BF16
- Paper (arXiv): https://arxiv.org/abs/2610.07987
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de benchmark (referenciado en la model card): BENCHMARK_RESULTS.en.md
- Guía de inferencia (referenciada en la model card): inference/README.md
- Documentación de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli#download-to-a-local-folder
