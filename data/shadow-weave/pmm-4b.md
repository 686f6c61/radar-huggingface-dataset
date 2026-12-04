# Shadow-Weave/PMM-4B

## Resumen

PMM-4B es el modelo Root de Programmatic Multimodal Memory (PMM), un sistema para la comprensión de vídeos largos desarrollado por Shadow-Weave. Se trata de un ajuste fino (SFT y RL) del modelo base Qwen3.5-4B, con 4.659.865.088 parámetros, especializado en leer la memoria de un vídeo largo escribiendo código: busca en la memoria textual, invoca la función `see` sobre fragmentos de vídeo y delega sub-tareas a la función `ask`. El modelo no procesa el vídeo directamente, sino que orquesta un sistema de memoria multimodal programática.

El modelo resuelve el problema de la ventana de contexto limitada en la comprensión de vídeos de larga duración: en lugar de intentar meter horas de vídeo en el contexto, el Root aprende a consultar una memoria estructurada mediante llamadas a herramientas. Es relevante porque combina razonamiento agéntico con comprensión multimodal de vídeo, una combinación poco frecuente en modelos de 4B parámetros.

La ficha se basa en la model card, los tags de Hugging Face y los datos de safetensors. El modelo tiene pocas descargas (6) y ningún like en el momento de la consulta, lo que indica una publicación muy reciente (1 de diciembre de 2026) y una adopción todavía incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-4B), sistema agéntico con memoria programática |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.538 tokens (configurada en el servidor SGLang de referencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PMM-4B parte de Qwen3.5-4B, un transformer denso de 4B parámetros, y se ajusta mediante supervisión (SFT) y aprendizaje por refuerzo (RL). La innovación principal no está en la arquitectura del transformer, sino en el paradigma de "memoria multimodal programática": el modelo Root aprende a escribir código que consulta una memoria externa del vídeo. Las operaciones disponibles son la búsqueda en memoria textual, la función `see` (que devuelve fragmentos visuales de vídeo) y la función `ask` (que delega sub-tareas a un submodelo, en la configuración de referencia un Qwen3-VL-8B-Instruct).

El entrenamiento se documenta en el paper arXiv:2611.41408. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí referencia el conjunto de memoria utilizado en el paper (Shadow-Weave/PMM-Memory). El sistema requiere servir el modelo con SGLang (versión 0.5.22) y aplicar la plantilla de chat desde el código de PMM, enviando IDs de tokens al endpoint nativo `/generate`.

## Capacidades

- Comprensión de vídeos largos mediante consulta programática a una memoria multimodal.
- Generación de código para orquestar llamadas a herramientas (`see`, `ask`, búsqueda en memoria).
- Razonamiento agéntico multi-paso: planificación de sub-tareas y delegación.
- Tool calling / function calling integrado en el flujo de memoria.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Capacidad conversacional multi-turno.
- No se documentan capacidades de audio ni un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Análisis de vídeos de vigilancia o grabaciones extensas: el modelo consulta la memoria del vídeo por fragmentos en lugar de cargar horas de metraje en contexto, lo que permite responder preguntas sobre eventos concretos en grabaciones de larga duración.
- Resumen de reuniones o clases grabadas: el Root busca en la memoria textual y visual para localizar los momentos relevantes y delegar la descripción detallada al submodelo visual.
- Asistentes de investigación sobre archivos audiovisuales: permite formular preguntas en lenguaje natural sobre un corpus de vídeo indexado, con trazabilidad de las consultas realizadas.
- Moderación de contenido en plataformas de vídeo: el flujo programático permite localizar y verificar segmentos específicos sin procesar el vídeo completo en cada consulta.
- Automatización de tareas de anotación de vídeo: el modelo genera las consultas necesarias para extraer descripciones de clips concretos y construir anotaciones estructuradas.
- Sistemas de preguntas y respuestas sobre documentación multimedia: combinando la memoria textual y la visual, el Root puede responder preguntas que requieren tanto información escrita como visual del mismo material.
- Evaluación de agentes multimodales: el modelo sirve como Root de referencia para experimentar con arquitecturas de memoria programática en investigación.

## Benchmarks y rendimiento

Resultados de precisión (%) sobre un subconjunto fijo de 1.000 preguntas (200 por benchmark), según la tabla suplementaria del paper para el Root de 4B. MLVU usa M-Avg.

| Root | EgoLifeQA | HippoVlog | MLVU | LongVideoBench | VideoMME Long | Media |
|---|---|---|---|---|---|---|
| Qwen3.5-4B (zero-shot) | 46,00 | 73,00 | 55,23 | 64,00 | 61,50 | 59,95 |
| PMM-4B | 63,50 | 78,50 | 62,39 | 75,50 | 69,50 | 69,88 |

La mejora media es de 9,93 puntos porcentuales respecto al modelo base zero-shot, con el mayor incremento en EgoLifeQA (+17,50 puntos) y LongVideoBench (+11,50 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,66B parámetros, en FP16 rondaría los 9,3 GB de pesos, más overhead de KV cache.
- GPU recomendadas: no especificadas; el ejemplo de despliegue usa `--tensor-parallel-size 1`, lo que sugiere que cabe en una sola GPU.
- Cabe en GPU de consumo: no confirmado explícitamente, pero el tamaño del repo (9,3 GB) y el tensor-parallel de 1 apuntan a que es viable en GPUs de consumo con suficiente VRAM.
- Despliegue: SGLang 0.5.22 es el backend de referencia (endpoint nativo `/generate`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- El sistema completo requiere además un servidor de submodelo Qwen3-VL-8B-Instruct.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| PMM-4B | 4,66B | 65.538 | Vídeo largo con memoria programática | Apache-2.0 |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo generalista | Apache-2.0 |
| Qwen3-VL-8B-Instruct | ~8B | no disponible | Visión-lenguaje generalista | no disponible |

La comparación directa con otros sistemas de comprensión de vídeo largo no está disponible en la información proporcionada. El modelo base Qwen3.5-4B sirve como referencia de rendimiento zero-shot en los benchmarks de la tabla anterior.

## Limitaciones y advertencias

- El modelo requiere un stack específico (SGLang 0.5.22 más el código de PMM) y no funciona como un modelo transformers estándar de generación directa.
- Necesita un servidor de submodelo Qwen3-VL-8B-Instruct adicional, lo que incrementa los requisitos de infraestructura.
- Depende de una memoria multimodal preconstruida; sin el pipeline de indexación de PMM el modelo no puede procesar vídeo por sí solo.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un modelo agéntico que delega en submodelos, los errores pueden propagarse a través de la cadena de llamadas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Adopción muy baja (6 descargas, 0 likes) y publicación reciente; no hay evidencia de uso en producción.
- El contexto máximo configurado en el ejemplo (65.538 tokens) es menor que el del modelo base si este soporta más; conviene verificar la configuración real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow-Weave/PMM-4B
- Paper: https://arxiv.org/abs/2611.41408
- Página del proyecto: https://shadow-weave.github.io/PMM/
- Código: https://github.com/Shadow-Weave/PMM
- Dataset de memoria: https://huggingface.co/datasets/Shadow-Weave/PMM-Memory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
