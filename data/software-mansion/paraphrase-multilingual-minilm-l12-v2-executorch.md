# software-mansion/paraphrase-multilingual-MiniLM-L12-v2-ExecuTorch

## Resumen

`software-mansion/paraphrase-multilingual-MiniLM-L12-v2-ExecuTorch` es la exportación a formato ExecuTorch (`.pte`) del modelo de embeddings de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, mantenida por Software Mansion para su uso en la librería `react-native-executorch`. El objetivo es ejecutar inferencia de similitud semántica directamente en dispositivo (móvil y escritorio) sin depender de un servidor, mediante programas `.pte` compilados para distintos backends (CoreML, Vulkan y XNNPACK).

El modelo subyacente es un transformer tipo BERT de 12 capas, 12 cabezas y dimensión oculta 384, inicializado desde `xlm-roberta-base`, con pooling de media y normalización L2. Produce vectores de 384 dimensiones y cubre más de 50 idiomas, lo que lo hace adecuado para búsqueda semántica y minería de paráfrasis multilingüe en entornos con recursos limitados.

Su relevancia actual radica en que ofrece una alternativa on-device a los pipelines de embeddings en la nube: los `.pte` permiten integrar búsqueda semántica y similitud de frases en aplicaciones React Native sin exponer datos a servicios externos, con variantes cuantizadas para reducir el consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas y 12 cabezas, dimensión oculta 384 (inicializado desde `xlm-roberta-base`), con mean pooling y normalización L2 |
| Parametros totales | No disponible (el repositorio no declara el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 126 tokens (128 menos los tokens `<s>` y `</s>` añadidos por el exportador) |
| Tipos de cuantizacion | fp16 (CoreML y Vulkan), fp32 (XNNPACK), 8da4w (XNNPACK) |
| Idiomas soportados | 50+ (multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (variantes coreml, vulkan, xnnpack) |
| Dimension de salida | 384 |
| Vocabulario | 250 037 piezas SentencePiece |
| Runtime compatible | ExecuTorch v1.4.1 |
| Tamano del repositorio | 6.1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 12 capas, 12 cabezas de atención y dimensión oculta de 384, inicializado a partir de `xlm-roberta-base`. El exportador envuelve el transformer con el contrato estándar de sentence-transformers: recibe IDs de token, antepone `<s>` (id 0) y añade `</s>` (id 2) al estilo XLM-R, aplica mean pooling sobre el último estado oculto ponderado por la máscara de atención y normaliza el resultado con L2 para obtener un vector de 384 dimensiones. No hay cabeza de proyección densa adicional: la dimensión de salida coincide con la dimensión oculta del encoder.

No se dispone de información en el material proporcionado sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El exportador documenta dos combinaciones rechazadas: XNNPACK con fp16 (provoca desbordamiento en softmax y LayerNorm, con salida NaN) y CoreML con 8da4w (`coremltools` no tiene mapeo MIL para los tensores `torch.int8` de torchao). Para reducir más el tamaño en CoreML se recomienda cuantización nativa con `ct.optimize.coreml`.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones, normalizados con L2.
- Similitud semántica entre frases, incluida la similitud entre idiomas distintos (cross-lingual).
- Recuperación de frases de longitud media y minería de paráfrasis.
- Búsqueda semántica multilingüe sobre corpus de frases.
- Ejecución en dispositivo mediante ExecuTorch, sin servidor de inferencia.
- Soporte de más de 50 idiomas.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- Búsqueda semántica on-device en aplicaciones React Native: se indexan frases como vectores de 384 dimensiones y se consulta por similitud coseno localmente, sin enviar datos a un backend.
- Deduplicación de contenido multilingüe en el cliente: comparar títulos o mensajes contra una base local para detectar duplicados o casi duplicados antes de sincronizar.
- Clasificación de intenciones en asistentes móviles: comparar la consulta del usuario con un conjunto de frases de referencia por idioma y asignar la intención más cercana.
- Filtrado de reseñas o comentarios por temática: agrupar textos por similitud semántica en el dispositivo para moderación preliminar.
- Recomendación de contenidos relacionados: calcular la similitud entre la frase consultada y un catálogo de descripciones para sugerir elementos afines.
- Detección de paráfrasis en herramientas de edición: señalar frases repetidas o reformuladas dentro de un documento sin conexión.
- Búsqueda entre idiomas en aplicaciones de viaje o atención al cliente: una consulta en inglés puede recuperar frases en otro idioma gracias a su naturaleza multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada según variante: CoreML fp16 ~225 MB, Vulkan fp16 ~224 MB, XNNPACK 8da4w ~379 MB, XNNPACK fp32 ~448 MB. El repositorio completo ocupa 6.1 GB, pero en ejecución solo se carga una variante.
- Backends disponibles: CoreML (dispositivos Apple), Vulkan (GPU con soporte Vulkan, típico en Android) y XNNPACK (CPU).
- Cabe en GPU de consumo y en dispositivos móviles; las variantes fp16 y 8da4w están pensadas para memoria limitada.
- Opciones de despliegue: React Native ExecuTorch (librería `react-native-executorch`), o un runtime ExecuTorch propio compatible con la versión v1.4.1.
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia de compatibilidad: los `.pte` se publicaron para ExecuTorch v1.4.1 y ExecuTorch no garantiza compatibilidad hacia adelante; un runtime más antiguo puede fallar al cargarlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| paraphrase-multilingual-MiniLM-L12-v2-ExecuTorch (esta ficha) | No disponible (encoder de 12 capas, dim. 384) | 126 tokens | 50+ | Apache 2.0 | `.pte` (ExecuTorch) |
| paraphrase-multilingual-MiniLM-L12-v2 (upstream, sentence-transformers) | No disponible (mismo encoder) | 128 tokens | 50+ | Apache 2.0 | safetensors / PyTorch |
| Alternativas de embeddings multilingües de la familia MiniLM | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo upstream es el formato y el runtime: el original se ejecuta con PyTorch/sentence-transformers en servidor, mientras que esta versión está compilada para ExecuTorch y ejecución en dispositivo. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Las consultas de una sola palabra en idiomas distintos del inglés son el punto más débil del modelo; las frases más largas y las entradas en inglés ofrecen un ranking notablemente mejor.
- Longitud máxima de secuencia de 126 tokens: los textos más largos se truncan, lo que puede degradar la similitud.
- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede producir falsos positivos en frases cortas o ambiguas.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de `xlm-roberta-base` y de un corpus multilingüe, pueden existir sesgos de dominio e idioma no cuantificados.
- Restricción de runtime: los `.pte` solo están garantizados para ExecuTorch v1.4.1; versiones anteriores pueden no cargarlos.
- Combinaciones no soportadas por el exportador: XNNPACK con fp16 (salida NaN) y CoreML con 8da4w (error de mapeo de `torch.int8`).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/paraphrase-multilingual-MiniLM-L12-v2-ExecuTorch
- Modelo upstream: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/main
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
