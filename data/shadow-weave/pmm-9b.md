# Shadow-Weave/PMM-9B

## Resumen

PMM-9B es el modelo raíz (Root) del sistema Programmatic Multimodal Memory (PMM), desarrollado por Shadow-Weave. Se trata de un ajuste fino (SFT más RL) del modelo Qwen3.5-9B, orientado a la comprensión de vídeo largo mediante memoria multimodal programática. En lugar de procesar directamente horas de vídeo en una única ventana de contexto, el modelo aprende a leer la memoria del vídeo escribiendo código: busca en la memoria textual, invoca la función `see` sobre fragmentos de vídeo y delega sub-tareas a `ask`.

El modelo resuelve un problema concreto: la comprensión de vídeos de larga duración donde la información relevante está dispersa y supera con creces la ventana de contexto de cualquier modelo multimodal convencional. Para ello, combina un modelo raíz (este PMM-9B) con un submodelo Qwen3-VL-8B-Instruct y una memoria estructurada construida previamente sobre el vídeo.

Con 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones), licencia Apache-2.0 y un pipeline `image-text-to-text`, el modelo es relevante para investigadores y desarrolladores que trabajan en agentes multimodales con memoria externa, ya que demuestra que un modelo de ~9B puede superar a su versión zero-shot en tareas de vídeo largo mediante razonamiento programático sobre memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-9B), con soporte de tool calling para memoria programática |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.538 tokens (configurado en el servidor SGLang de ejemplo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

PMM-9B parte de Qwen3.5-9B y se entrena mediante SFT y RL para actuar como modelo raíz de un sistema de memoria multimodal programática. La innovación principal no reside en la arquitectura base, sino en el paradigma de interacción: el modelo no consume el vídeo completo, sino que escribe código para consultar una memoria preconstruida. Las operaciones disponibles incluyen búsqueda en memoria textual, la llamada `see` sobre clips de vídeo y la delegación de sub-tareas a `ask`, que presumiblemente se resuelven con el submodelo Qwen3-VL-8B-Instruct.

El sistema completo requiere servir este modelo con SGLang (versión 0.5.22 en el ejemplo) y un servidor adicional del submodelo Qwen3-VL-8B-Instruct. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RL. El paper asociado (arXiv:2611.41408) contiene la descripción completa del método.

## Capacidades

- Comprensión de vídeo largo mediante memoria programática: el modelo lee la memoria de un vídeo escribiendo código en lugar de procesar el vídeo completo en contexto.
- Búsqueda en memoria textual del vídeo.
- Invocación de la operación `see` sobre fragmentos concretos de vídeo.
- Delegación de sub-tareas a un submodelo mediante `ask`.
- Razonamiento multi-paso y comportamiento de agente sobre herramientas definidas por el sistema PMM.
- Tool calling / function calling dentro del ecosistema PMM (búsqueda, `see`, `ask`).
- Capacidad conversacional (tag `conversational`).
- Procesamiento image-text-to-text (pipeline declarado).

## Casos de uso

- Análisis de vídeos de larga duración: el modelo permite responder preguntas sobre vídeos de horas de duración consultando la memoria preconstruida en lugar de cargar todo el vídeo en contexto, lo que hace viable el análisis en entornos con VRAM limitada.
- Investigación en agentes multimodales: sirve como modelo raíz de referencia para experimentar con memoria programática y comparar con enfoques de contexto largo.
- Asistentes de revisión de material audiovisual: búsqueda de momentos concretos en grabaciones extensas (clases, reuniones, conferencias) mediante consultas a la memoria textual y verificación visual con `see`.
- Evaluación de sistemas de memoria multimodal: el modelo y su memoria asociada (dataset PMM-Memory) permiten reproducir los experimentos del paper sobre EgoLifeQA, HippoVlog, MLVU, LongVideoBench y VideoMME Long.
- Automatización de anotación de vídeo: delegación de sub-tareas de descripción de clips a `ask` mientras el modelo raíz coordina la consulta a memoria.
- Prototipado de pipelines de razonamiento programático: al requerir SGLang y un submodelo Qwen3-VL-8B-Instruct, es adecuado para equipos que ya operan infraestructura de servido de LLM y quieren integrar comprensión de vídeo largo en sus flujos.

## Benchmarks y rendimiento

Resultados de precisión (%) reportados en el paper. HippoVlog usa las 960 preguntas de los 24 vídeos disponibles; MLVU usa M-Avg en el conjunto de test; en VideoMME Long la memoria se construye sin transcripciones ASR.

| Modelo | EgoLifeQA | HippoVlog | MLVU | LongVideoBench | VideoMME Long | Media |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (zero-shot) | 49,6 | 74,9 | 54,5 | 65,8 | 58,3 | 60,62 |
| PMM-9B | 68,4 | 80,8 | 68,6 | 75,1 | 70,6 | 72,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9,65 mil millones de parámetros en safetensors, los pesos en FP16 ocupan aproximadamente 19,3 GB (tamaño del repo), por lo que se necesita al menos esa cantidad más el espacio para caché KV y overhead del servidor.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una GPU de 24 GB (RTX 4090, L40S) podría alojar los pesos en FP16 con margen ajustado; A100 40/80 GB y H100 ofrecen holgura.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización o con margen limitado en FP16; no confirmado en la información disponible.
- Despliegue: el autor indica explícitamente servir con SGLang (`sglang==0.5.22`) usando `--tensor-parallel-size 1 --context-length 65538 --max-running-requests 16 --mem-fraction-static 0.7`. Además se requiere un servidor del submodelo Qwen3-VL-8B-Instruct.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| PMM-9B | 9,65B | 65.538 tokens (config. SGLang) | Memoria programática sobre vídeo largo | Apache-2.0 |
| Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | Modelo multimodal base zero-shot | Apache-2.0 (según base) |
| Qwen3-VL-8B-Instruct | ~8B | no disponible en esta ficha | Comprensión visual directa, usado como submodelo en PMM | no disponible |

La comparación directa más relevante es con su propio modelo base: PMM-9B supera a Qwen3.5-9B zero-shot en todas las tareas de vídeo largo evaluadas (media 72,70 frente a 60,62). No se dispone de datos de otros sistemas de memoria multimodal comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no funciona de forma autónoma: requiere el código de PMM, un servidor SGLang y un submodelo Qwen3-VL-8B-Instruct. No es un modelo multimodal de uso directo vía `transformers` pese a la librería declarada.
- La memoria del vídeo debe construirse previamente; el rendimiento depende de la calidad de esa memoria (y, según el paper, de si incluye transcripciones ASR: en VideoMME Long se construye sin ASR).
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- Idiomas soportados no especificados; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación en la interpretación de la memoria y en las respuestas derivadas de clips: no cuantificado.
- El repo tiene muy poca tracción (2 descargas, 0 likes al momento de la consulta), lo que implica escasa validación por parte de la comunidad.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B y del submodelo Qwen3-VL-8B-Instruct para uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow-Weave/PMM-9B
- Paper: https://arxiv.org/abs/2611.41408
- Página del proyecto: https://shadow-weave.github.io/PMM/
- Código: https://github.com/Shadow-Weave/PMM
- Dataset de memoria: https://huggingface.co/datasets/Shadow-Weave/PMM-Memory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
