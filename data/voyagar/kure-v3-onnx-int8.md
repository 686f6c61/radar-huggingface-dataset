# voyagar/KURE-v3-onnx-int8

## Resumen

KURE-v3-onnx-int8 es una conversión a ONNX con cuantización de pesos a 8 bits del modelo de embeddings `nlpai-lab/KURE-v3`, publicada por el usuario voyagar. El modelo original es un encoder denso de tipo `Ministral3Model` con 1.100 millones de parámetros, derivado a su vez de `nvidia/Nemotron-3-Embed-1B-BF16`, especializado en recuperación de información y similitud semántica, con foco principal en coreano e inglés. Esta versión empaqueta el modelo en un único fichero `model.int8.onnx` de 1.397 MB pensado para inferencia local con ONNX Runtime en dispositivos sin GPU de altas prestaciones.

La relevancia de esta conversión reside en que mantiene una fidelidad prácticamente exacta respecto al modelo BF16 de referencia (similitud coseno mínima de 0,99958 en 2048 dimensiones) mientras reduce el peso y permite ejecución en CPU mediante operadores `MatMulNBits` de ONNX Runtime. Soporta dimensiones Matryoshka (2048, 1024, 512 y 256), lo que facilita el ajuste del coste de almacenamiento y búsqueda vectorial según la aplicación.

El modelo está pensado para tareas de feature extraction y sentence similarity: generación de embeddings de frases y documentos para búsqueda semántica, clustering, deduplicación y sistemas RAG. Su licencia Apache-2.0 (con avisos heredados OpenMDW-1.1) permite uso comercial, aunque conviene revisar los ficheros de terceros incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (`Ministral3Model`, bidireccional) |
| Parametros totales | 1,1 mil millones (1.1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (block-wise `MatMulNBits`, bits=8, block_size=64, simetrico, accuracy_level=4); embeddings en FP16; activaciones en FP32 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (con avisos heredados OpenMDW-1.1 de NVIDIA) |
| Formato de pesos | ONNX (`model.int8.onnx`, opset 17 + ops contrib `com.microsoft`) |
| Dimension de embedding | 2048 (Matryoshka: 2048, 1024, 512, 256) |
| Entrada | `input_ids` int64 [batch, seq_len], `attention_mask` int64 [batch, seq_len] |
| Salida | `sentence_embedding` float32 [batch, 2048] |
| Requisito de runtime | ONNX Runtime >= 1.18 (verificado en 1.32.0) |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer denso de tipo `Ministral3Model` con 16 capas y 7 proyecciones lineales por capa (112 proyecciones en total), según detalla la model card de la conversión. La atención es bidireccional, el pooling es de media sobre los tokens no de padding y la normalización final es L2, lo que produce un vector de 2048 dimensiones por frase o documento. La cuantización se aplica únicamente a los pesos de las proyecciones lineales mediante `MatMulNBits` con bloques de 64 elementos; las activaciones, RMSNorm, atención y pooling permanecen en FP32, y los embeddings de tokens se guardan en FP16.

El modelo original `nlpai-lab/KURE-v3` deriva de `nvidia/Nemotron-3-Embed-1B-BF16`, pero la información proporcionada no incluye detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO. Tampoco se documenta en la información disponible ninguna innovación de decodificación o atención específica más allá del esquema Matryoshka para truncar dimensiones de embedding.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Feature extraction a nivel de secuencia con pooling de media y normalización L2 integrados en el grafo ONNX.
- Soporte de dimensiones Matryoshka (2048, 1024, 512, 256) mediante truncado del vector y renormalización L2.
- Prefijos de prompt específicos: `"query: "` para consultas y `"passage: "` para documentos.
- Multilingüe limitado a coreano e inglés según los metadatos del modelo.
- Compatibilidad con `sentence-transformers` como librería de referencia y con ONNX Runtime para despliegue.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en coreano e inglés: el modelo genera embeddings normalizados de consultas y documentos que se indexan en una base vectorial; los prefijos `"query: "` y `"passage: "` permiten separar ambos tipos de vector y mejorar la precisión de recuperación.
- Sistemas RAG en local: al ejecutarse con ONNX Runtime en CPU, puede desplegarse en servidores sin GPU para indexar y recuperar fragmentos de documentación en aplicaciones de preguntas y respuestas.
- Deduplicación de contenidos: la similitud coseno entre embeddings de 2048 dimensiones permite detectar documentos o registros casi idénticos en corpus bilingües coreano-inglés.
- Clustering de documentos y tickets de soporte: los vectores truncados a 256 o 512 dimensiones reducen el coste de almacenamiento y aceleran el agrupamiento en pipelines de analítica.
- Recomendación de contenido: comparar embeddings de artículos o productos para sugerir elementos relacionados sin depender de etiquetas manuales.
- Clasificación zero-shot mediante similitud: comparar el embedding de un texto con embeddings de descripciones de categorías para asignar etiquetas sin entrenamiento adicional.
- Búsqueda en dispositivos con recursos limitados: el fichero único de 1.397 MB y la cuantización INT8 permiten integrar el modelo en aplicaciones de escritorio o edge con ONNX Runtime, siempre que se acepte el coste de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible. La model card únicamente aporta métricas de verificación de la conversión:

| Metrica | Valor |
|---|---|
| Similitud coseno vs referencia BF16 (2048-d, muestras de retrieval en coreano) | >= 0,9995 (minimo 0,99958) |
| Similitud coseno vs referencia BF16 (Matryoshka 1024-d) | >= 0,9995 (minimo 0,99950) |
| Consistencia batch=1 vs batch=4 con padding | 1,000000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 1.397 MB y las activaciones se ejecutan en FP32, por lo que el consumo de memoria es moderado y apto para CPU.
- GPU recomendadas: no especificadas en la información disponible; al ser un modelo de 1.1B cuantizado a INT8, es viable en GPUs consumer, aunque la model card está orientada a ejecución en CPU con ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4-8 GB de memoria, aunque no se aportan cifras oficiales.
- Opciones de despliegue: ONNX Runtime (>= 1.18) con el fichero `model.int8.onnx`; la model card menciona Tractus (`tractus-onnx`) como runtime de referencia; también puede usarse desde `sentence-transformers` cargando el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato |
|---|---|---|---|---|---|
| voyagar/KURE-v3-onnx-int8 | 1,1B | no disponible | 2048 (Matryoshka) | Apache-2.0 | ONNX INT8 |
| nlpai-lab/KURE-v3 | 1,1B | no disponible | 2048 (Matryoshka) | Apache-2.0 | BF16 (safetensors) |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1,1B | no disponible | no disponible | OpenMDW-1.1 | BF16 |

No se dispone de datos de rendimiento comparativo (MTEB u otros) en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto ni razona; cualquier expectativa de generación, tool calling o agentes queda fuera de su alcance.
- Idiomas limitados a coreano e inglés según los metadatos; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Longitud máxima de contexto no documentada en la información disponible; secuencias más largas de lo soportado podrían truncarse o degradar la calidad del embedding.
- Riesgo de sesgos heredados del corpus de entrenamiento original, no documentado en la información proporcionada.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede producir falsos positivos en recuperación cuando los textos comparten vocabulario pero difieren en significado.
- La licencia Apache-2.0 se acompaña de avisos OpenMDW-1.1 heredados de NVIDIA; es necesario revisar `LICENSE`, `LICENSE-OpenMDW-1.1`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de un uso comercial.
- Requiere ONNX Runtime >= 1.18 y soporte de operadores contrib `com.microsoft`; entornos con versiones anteriores o runtimes que no implementen `MatMulNBits` no podrán cargar el modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La fecha de creación indicada (2026-12-07) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voyagar/KURE-v3-onnx-int8
- Modelo base: https://huggingface.co/nlpai-lab/KURE-v3
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Runtime Tractus: https://github.com/sjoon21/Tractus
