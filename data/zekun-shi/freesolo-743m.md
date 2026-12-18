# zekun-shi/FreeSolo-743M

## Resumen

FreeSolo-743M es un modelo de lenguaje base de 743 millones de parámetros desarrollado por Zekun Shi, aceptado en ICLR 2027. Su propuesta principal es una arquitectura de atención de largo alcance libre de RoPE (rotary position embeddings) que permite extrapolación de longitud zero-shot: el modelo se entrena con una ventana de contexto de 4.096 tokens, pero puede procesar secuencias más largas sin ajuste adicional. La técnica FS puntúa las claves medias de todos los chunks completados y lee cuatro chunks seleccionados por consulta y cabeza de atención, manteniendo RoPE únicamente en la ventana local.

El modelo se entrenó sobre FineWeb-Edu con un contexto de 4.096 tokens y está orientado a investigación en extrapolación de longitud y atención dispersa. Es un modelo base sin ajuste de instrucciones, por lo que su uso principal es como punto de partida para experimentación en contextos largos y como referencia académica en la escala de 800M parámetros. Su relevancia actual radica en que propone una alternativa a las técnicas habituales de extensión de contexto (como el escalado de RoPE o el ajuste fino con ventanas largas) mediante un mecanismo de recuperación jerárquica por chunks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa por chunks libre de RoPE (FS: chunk mean keys + selección de 4 chunks por consulta y cabeza) |
| Parametros totales | 742.863.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento a 4.096 tokens; extrapolación zero-shot evaluada hasta 16k |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

FreeSolo-743M emplea un transformer con un mecanismo de atención denominado FS (FreeSolo). En lugar de aplicar RoPE a todas las posiciones, RoPE se restringe a la ventana local, mientras que la atención de largo alcance lee tokens originales seleccionados sin rotar sus queries y keys. El mecanismo aprende claves medias por chunk que soportan búsqueda, poda por norma y resumen jerárquico; para cada consulta y cabeza se leen cuatro chunks seleccionados. La variante FS-L añade poda y FS-B implementa recuperación con dos bosques (two-forest retrieval).

El entrenamiento se realizó sobre el dataset FineWeb-Edu con una longitud de contexto de 4.096 tokens. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo es un checkpoint base sin ajuste de instrucciones. La innovación técnica destacable es la extrapolación de longitud zero-shot: el modelo generaliza a contextos de 8k y 16k sin entrenamiento adicional en esas longitudes.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Extrapolación de longitud zero-shot: entrenado a 4k, evaluado hasta 16k sin ajuste.
- Recuperación de información en contexto largo (evaluado con RULER).
- Atención dispersa jerárquica mediante chunk mean keys y selección de chunks.
- No dispone de ajuste de instrucciones, por lo que no está optimizado para seguir instrucciones conversacionales.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación en extrapolación de longitud: el modelo sirve como referencia reproducible para estudiar cómo generalizan las arquitecturas libres de RoPE a contextos más largos que los de entrenamiento, con resultados RULER publicados de 2k a 16k.
- Evaluación de atención dispersa: permite comparar mecanismos de selección de chunks (FS, FS-L, FS-B) frente a atención densa en tareas de recuperación en contexto largo.
- Recuperación de hechos en documentos largos: el ejemplo de la model card pide recuperar un número oculto (5437923), lo que ilustra su uso en tareas de needle-in-a-haystack y recuperación de valores concretos.
- Base para ajuste fino: al ser un modelo base de 743M con licencia MIT, puede servir como punto de partida para fine-tuning en tareas específicas de dominio en inglés.
- Experimentación académica a escala 800M: adecuado para reproducir experimentos de ICLR con recursos moderados, ya que el tamaño permite iterar en una sola GPU.
- Benchmarking de métodos de extensión de contexto: útil como línea base para comparar técnicas como escalado de RoPE, YaRN o ajuste con ventanas largas frente a la propuesta libre de RoPE.
- Prototipado de pipelines de resumen jerárquico: las chunk mean keys aprendidas pueden aprovecharse para resumir documentos largos por chunks antes de generar una respuesta.

## Benchmarks y rendimiento

Resultados RULER publicados en la model card (100 ejemplos por tarea, semilla 42; 12 tareas a 2k/4k y 13 a 8k/16k, donde QA-2 está disponible):

| Contexto | 2k | 4k | 8k | 16k |
|---|---:|---:|---:|---:|
| RULER mean | 39.61 | 34.07 | 27.79 | 23.23 |

Son resultados de evaluación del checkpoint, no de la comparativa de familia de modelos que aparece en las figuras del paper. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 742.863.744 parámetros, en fp16 serían aproximadamente 1,5 GB de pesos, y en fp32 unos 3 GB (el tamaño del repo es de 3,0 GB).
- GPU recomendadas: no disponible; la model card indica que se necesita PyTorch con CUDA.
- Cabe en GPU consumer: por el tamaño de parámetros es viable en GPUs consumer con suficiente VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: el autor proporciona el comando `freesolo-generate` tras instalar el paquete `freesolo-source.zip`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card menciona un comando de replicación de velocidad en USAGE.md, pero no se incluyen cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. El paper incluye una comparativa de familia de modelos a escala 800M en sus figuras, pero no se detallan los modelos alternativos ni sus resultados en el material disponible.

| Modelo | Parámetros | Contexto | RULER mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeSolo-743M | 742.863.744 | 4k entrenamiento, extrapolación a 16k | 39.61 (2k) / 23.23 (16k) | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable y no está pensado para uso conversacional directo.
- La recuperación es dependiente de la tarea, especialmente cuando deben combinarse varios hechos o valores.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El rendimiento en RULER decrece con el contexto: de 39.61 a 2k hasta 23.23 a 16k, lo que indica degradación en la extrapolación a longitudes mayores.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo base entrenado con FineWeb-Edu, hereda los sesgos del corpus.
- Licencia MIT: permite uso comercial, pero al ser un modelo base sin ajuste, su utilidad en producción requiere fine-tuning previo.
- No se documenta soporte de cuantización ni de motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue en producción.
- La model card indica `inference: false` en los metadatos, aunque proporciona un comando de generación propio.
- Las fechas de creación y actualización del repositorio (2026) y la aceptación en ICLR 2027 son datos del material proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-743M
- Paper (arXiv): https://arxiv.org/abs/2610.17191
- GitHub: https://github.com/zekun-shi/freesolo
- Colección de modelos FreeSolo: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Guía de uso (USAGE.md): https://huggingface.co/zekun-shi/FreeSolo-743M/blob/main/USAGE.md
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
