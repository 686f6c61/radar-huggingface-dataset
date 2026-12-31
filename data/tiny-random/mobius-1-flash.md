# tiny-random/mobius-1-flash

## Resumen

Mobius-1-flash es un modelo multimodal de decisión bidireccional, no un modelo conversacional causal, desarrollado por el usuario vllm-sr y publicado con la librería transformers. Su propósito es responder llamadas del tipo `decide(state, questions, assets)` con salidas estructuradas y tipadas: elección entre opciones, noul (sí/no con valores numéricos), puntuación sobre criterios, conjunto de etiquetas y seis extensiones de tarea (extract, span, verify, relation, box y track). Acepta texto, imágenes, PDF y vídeo como entradas.

La variante publicada en `tiny-random/mobius-1-flash` es una inicialización aleatoria de tamaño mínimo derivada del checkpoint `vllm-sr/mobius-1-flash`, pensada para pruebas y depuración del flujo de datos: 4 capas de texto con una vuelta de recurrencia, ancho oculto de 1 y 16 en MLP, y una única capa de visión. El modelo original declara 8,39B de elementos en BF16 y 279,56M en F32 (17,90 GB repartidos en 18 ficheros safetensors), con 32 capas de texto de las cuales las capas 4 a 16 se recorren dos veces.

Su relevancia es de tipo procedimental más que de rendimiento: define un esquema de salida verificable y tipado para sistemas de decisión (clasificación, extracción, verificación, seguimiento de objetos en vídeo), ejecutable en un único dispositivo, en contraste con despliegues con tensor parallelism TP=4. Los pesos aleatorios no permiten ninguna afirmación sobre exactitud semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con recurrencia por capas (Qwen3.5): capas 4-16 repetidas dos veces en el modelo original; 4 capas y una vuelta en la variante tiny. Atención completa y gated-delta (atención lineal) |
| Parametros totales | Modelo original: 8,39B en BF16 y 279,56M en F32. Variante tiny: 399,33K en BF16 y 116,52K en F32. Recuento no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 para núcleo y visión, F32 para adaptadores, cabezas y readout) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (17,90 GB en 18 ficheros en el original; 1,31 MB en 15 ficheros en la variante tiny) |

Detalle adicional de la arquitectura original frente a la tiny: ancho oculto y MLP de 4.096/12.288 frente a 1/16; cabezas Q/KV de atención completa y dimensión de cabeza de 16/4/256 frente a 1/1/32; cabezas y dimensiones de clave/valor en gated-delta de 16/32 y 128/128 frente a 1/2 y 32/32; vocabulario de 248.320 con embeddings no ligados (igual en ambas); profundidad, anchura y cabezas de visión de 27/1.152/16 frente a 1/32/4; readout y rango de pointer de 255 opciones y 256 (igual en ambas).

## Arquitectura y entrenamiento

El modelo combina capas de texto con recurrencia explícita: las capas 4 a 16 se recorren dos veces en el checkpoint original, y la variante tiny reproduce el esquema con el bloque [1,3] recorrido dos veces. Mezcla atención completa (16 cabezas Q, 4 KV, dimensión 256 en el original) con gated-delta, un mecanismo de atención lineal con cabezas de clave y valor diferenciadas. La torre de visión tiene 27 capas, anchura 1.152 y 16 cabezas en el original. El readout tiene rango 255 para opciones y 256 para el pointer, y las seis extensiones de tarea incorporan adaptadores LoRA de rango 16. El campo MTP existe en la configuración, pero no hay pesos MTP en el backbone.

La precisión es BF16 en núcleo y visión y F32 en adaptadores, cabezas y readout, incluso en la variante tiny. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, si hubo RLHF o DPO, ni sobre ajuste de las extensiones. La variante publicada en este repositorio tiene inicialización aleatoria: no se ha entrenado y solo valida el esquema de entrada/salida y el flujo de datos.

## Capacidades

- Decisiones estructuradas tipadas mediante `decide`: `choice` (elegir entre criterios), `noul` (preguntas binarias), `score` (puntuación sobre criterios ordenados) y `set` (etiquetado multietiqueta).
- Extensiones de tarea: `extract` (extracción de valores tipados, por ejemplo números), `span` (localización de fragmentos de texto), `verify` (comprobación de si una respuesta está respaldada por un contexto), `relation` (relación entre cabeza y cola), `box` (cajas delimitadoras en imágenes) y `track` (seguimiento de objetos en vídeo).
- Entrada multimodal: texto, imágenes PIL, documentos PDF (requiere `pypdfium2==5.16.0`) y vídeo (requiere `opencv-python-headless`).
- Soporte de roles en la entrada (por ejemplo `context` y `answer` para tareas de verificación).
- Capacidad de pointer con rango de 256 y readout de 255 opciones.
- No es un modelo conversacional causal: no genera texto libre de forma autoregresiva.
- No hay información sobre tool calling, uso de agentes, capacidades multilingües ni modo thinking en la documentación disponible.

## Casos de uso

- Clasificación de tickets de soporte: una llamada `decide` con preguntas de tipo `choice` (por ejemplo "returns" frente a "billing") over el texto del ticket devuelve la etiqueta de equipo; el esquema fijo evita postprocesar texto libre.
- Enrutado y triaje de correo o formularios: combinar preguntas `noul` para decisiones binarias y `set` para etiquetas múltiples permite obtener en una sola llamada el equipo, la urgencia y los temas afectados.
- Extracción de campos en facturas en PDF: `extract` con valor `number` para el total y `span` para el nombre del vendedor, pasando el PDF como asset, tal como se muestra en el ejemplo verificado de la model card.
- Verificación de afirmaciones contra contexto: el tipo `verify` con roles `context` y `answer` devuelve si la respuesta está respaldada por el contexto, útil para pipelines de control de alucinaciones en RAG.
- Análisis de documentos con imágenes: localizar la región que responde a una pregunta (`box`) tras una pregunta de elección sobre el contenido visual.
- Seguimiento de objetos en vídeo: el tipo `track` con `rate` de muestreo devuelve cajas e índices de confianza por fotograma para clips concretos.
- Extracción de relaciones entre entidades: el tipo `relation` con `head` y `tail` determina si dos entidades mantienen una relación especificada en el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que las salidas de los pesos aleatorios no tienen ninguna pretensión de exactitud semántica: solo se han verificado el flujo de datos y el esquema de respuesta.

## Requisitos de hardware

- La model card indica que el modelo corre en un único dispositivo, sin necesidad de tensor parallelism TP=4.
- Tamaño de pesos del modelo original: 17,90 GB en BF16 (18 ficheros safetensors), según la model card; no se ha verificado el recuento de parámetros.
- No se ha publicado VRAM estimada por cuantización: la model card no menciona formatos cuantizados disponibles.
- No se indican GPU recomendadas ni si el modelo original cabe en GPU de consumo; la única referencia de hardware es el requisito de un solo dispositivo.
- La variante tiny del repositorio ocupa 1,31 MB en safetensors y puede ejecutarse en CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"` en el ejemplo).
- Opciones de despliegue: librería transformers `AutoModel.from_pretrained` con `trust_remote_code=True` y `extensions=True`; también existe un runtime oficial cuyas condiciones de tensor parallelism se mencionan en la model card, sin detalle sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Estado |
|---|---|---|---|---|---|
| tiny-random/mobius-1-flash | 399,33K BF16 + 116,52K F32 (no verificado) | no disponible | Decisión multimodal estructurada (test/debug) | no disponible | Repo público, 0 descargas |
| vllm-sr/mobius-1-flash | 8,39B BF16 + 279,56M F32 (declarados) | no disponible | Decisión multimodal estructurada | no disponible | Base del anterior |
| Otros modelos de decisión multimodal comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas de la misma categoría (modelos de decisión bidireccional con salida tipada y multimodalidad) para establecer una comparación con datos verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una inicialización aleatoria en este repositorio no se puede evaluar sesgo alguno.
- Riesgo de alucinación: no medible con pesos aleatorios; la model card declara que las salidas no tienen exactitud semántica.
- No es un modelo conversacional causal; usarlo como chat produce resultados fuera de su contrato de API.
- Longitud de contexto e idiomas soportados no publicados, lo que impide valorar el rendimiento en textos largos o multilingües.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor del checkpoint base `vllm-sr/mobius-1-flash`.
- El recuento de parámetros está marcado como no verificado en la documentación de Hugging Face, por lo que las cifras de tamaño de pesos deben tratarse como declaraciones del autor.
- La variante del repositorio solo sirve para probar el esquema de entrada/salida y el flujo de datos; no para tareas de producción.
- El campo MTP no tiene pesos en el backbone, por lo que no están disponibles las optimizaciones de decodificación predictiva asociadas.
- Dependencias obligatorias para ciertos assets: `opencv-python-headless` para vídeo y `pypdfium2==5.16.0` para PDF.
- El modelo requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del autor del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/mobius-1-flash
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
