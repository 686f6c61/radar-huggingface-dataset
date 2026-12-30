# nnopt-dev/embeddinggemma-2-QAIRT

## Resumen

`nnopt-dev/embeddinggemma-2-QAIRT` es un port del codificador de texto de `google/embeddinggemma-2` (modelo de embeddings de frases de Google) compilado para ejecutarse en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (SM8850) mediante Qualcomm QAIRT 2.50.0.260828, con un runner propio en C++ para Android. El repositorio no redistribuye el modelo original completo: contiene un único binario de contexto QNN (`models/encoder.bin`, 344 MB en FP16) con un grafo por cada longitud de entrada (32, 64, 128, 256, 384 y 512 tokens) que comparten una sola copia de los pesos, más scripts para obtener los pesos y el tokenizador desde el repositorio de Google y construir la aplicación.

El modelo resuelve la generación de embeddings de frases en el propio dispositivo (on-device), sin depender de la nube, y es relevante porque demuestra inferencia de un transformer de 24 capas íntegramente en NPU de móvil con precisión FP16 y sin cuantización, manteniendo las salidas casi idénticas a las del modelo original en FP32 (similitud coseno mínima de 0,99999 en los textos evaluados). El caso verificado es la búsqueda semántica multilingüe en un Samsung Galaxy S26 con Android 16, con latencias de 7,8 ms por embedding a 32 tokens y 87,2 ms a 512 tokens.

El modelo base es de Google; el port a QAIRT es trabajo de nnopt (job NN-91223E). La licencia declarada del repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 24 capas (codificador de texto de embeddinggemma-2; se excluyen las torres de visión y audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (los textos más largos se truncan, igual que `max_seq_length` 512 del original) |
| Tipos de cuantizacion | No hay cuantización: pesos y activaciones en FP16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario de contexto QNN (`models/encoder.bin`, 344 MB, FP16, un grafo por longitud de entrada); los pesos originales `model.safetensors` y el tokenizador se descargan de `google/embeddinggemma-2` mediante `fetch.sh` |

Otras especificaciones del port:

| Parametro | Valor |
|---|---|
| Dimensiones de salida | 768, 256 y 128 (recortes Matryoshka) |
| Dispositivo de referencia | Samsung Galaxy S26, Android 16, Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon HTP v81 |
| Runtime | Qualcomm QAIRT 2.50.0.260828 (backend QNN HTP), runner C++ propio; sin llama.cpp, LiteRT ni ONNX Runtime |
| Tokenizador | SentencePiece, ejecutado en CPU |
| Tamaño del repositorio | 0,3 GB |
| Tarea (pipeline) | feature-extraction / sentence-similarity |

## Arquitectura y entrenamiento

El modelo es el codificador de texto de `google/embeddinggemma-2`, un transformer encoder de 24 capas que produce un embedding de frase de 768 dimensiones y sus recortes Matryoshka de 256 y 128 dimensiones, calculados como lo hace `sentence-transformers`. En este repositorio, todas las operaciones del encoder (las 24 capas, el pooling, la proyección y la normalización) se ejecutan en la NPU Hexagon HTP v81 dentro de un único grafo por longitud de entrada, sin fallback a CPU; la CPU solo tokeniza, busca las filas de la tabla de embeddings y construye las máscaras y los vectores de pooling. Los pesos y las activaciones se mantienen en FP16, sin cuantización.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Sí se documenta el proceso de port: nnopt compiló los grafos a partir de una copia limpia de `google/embeddinggemma-2`, construyó la carpeta, la desplegó en el dispositivo y la verificó contra el código de referencia del modelo sobre entradas ocultas. El informe completo es `report.html` dentro de la carpeta `sm8850-npu-fp16/`.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda de pasajes, con salidas de 768, 256 o 128 dimensiones.
- Ejecución íntegra en NPU de móvil (Hexagon v81), con precisión FP16 y sin cuantización.
- Soporte multilingüe, verificado en inglés y español (100 consultas y 1.000 documentos por idioma).
- Procesamiento por lotes en un solo proceso: consultas cortas a 112-119 textos/s y documentos truncados a 512 tokens a 12,3-17,5 textos/s (5.300 tokens/s).
- Modos de ejecución del runner: `--query-file`/`--passages-file` con `--top-k` (búsqueda), `--text-file` (un texto a embeddings `.npy`), `--batch-file` (muchos textos) y `--bench-file` (medición de tiempos).
- No incluye torres de visión ni de audio: solo texto a embedding.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica local en aplicaciones Android: el modelo indexa pasajes y responde consultas en el dispositivo con latencias de 7,8 a 87,2 ms por embedding según la longitud, lo que permite búsqueda instantánea sin enviar datos a la nube. El ejemplo de la model card recupera pasajes en español sobre por qué el cielo es azul con coincidencia de rankings frente al modelo original.
- Clasificación y deduplicación de contenido en el dispositivo: generar embeddings de 256 o 128 dimensiones para agrupar noticias, correos o mensajes por similitud y detectar duplicados sin coste de servidor.
- Recuperación aumentada (RAG) en el móvil: usar los recortes Matryoshka de 256 y 128 dimensiones para almacenar índices compactos en el dispositivo y recuperar fragmentos relevantes antes de pasar la consulta a un LLM local o remoto.
- Filtrado de spam y detección de contenido similar: comparar la consulta o el mensaje entrante con un conjunto de referencia de pasajes mediante similitud coseno, aprovechando el procesamiento por lotes de 112-119 consultas cortas por segundo.
- Sistemas de recomendación de texto: calcular embeddings de títulos o descripciones en el dispositivo y ordenar candidatos por similitud con el perfil del usuario, manteniendo los datos en local.
- Evaluación de calidad de traducciones o respuestas: comparar la similitud semántica entre un texto generado y una referencia, con la ventaja de que las puntuaciones en el móvil coinciden con las del modelo original (coseno mínimo de 0,99999 en las pruebas).
- Automatización de pruebas en CI para aplicaciones Android: el runner con `--bench-file` permite medir latencia y throughput en el dispositivo de referencia antes de publicar una versión.

## Benchmarks y rendimiento

Rendimiento medido en un Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5, NPU Hexagon v81) con FP16, mediana de 20 ejecuciones:

| Tokens | 32 | 64 | 128 | 256 | 384 | 512 |
|---|---|---|---|---|---|---|
| Tiempo por embedding | 7,8 ms | 10,3 ms | 16,7 ms | 34,7 ms | 54,4 ms | 87,2 ms |

Otras métricas del port:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 0,63 s |
| Memoria pico | 345 MB |
| Benchmark del check | 7,79 ms por embedding |
| Throughput por lotes | 112-119 textos/s (consultas cortas); 12,3-17,5 textos/s con documentos a 512 tokens (5.300 tokens/s) |

Verificación de calidad frente al modelo original:

| Prueba | Resultado |
|---|---|
| Casos evaluados (públicos y ocultos) | 18 de 18 superados |
| Coseno mínimo | 0,999999 |
| Error relativo máximo | 0,19% |
| Embeddings en el móvil frente al original (10 entradas, con tokenizador) | Coseno 1,0 |
| Coseno en inglés y español (768, 256 y 128 dimensiones) | Mínimo 0,99999 |
| MTEB SciFact (inglés), nDCG@10 a 768 d | 0,9320 móvil frente a 0,9320 original |
| MTEB SpanishPassageRetrievalS2P, nDCG@10 a 768 d | 0,6598 móvil frente a 0,6597 original |

Ejemplo de puntuaciones de similitud para la consulta "¿Por qué el cielo es azul durante el día?" frente a pasajes en español:

| Rango | Puntuación en el móvil | Puntuación del modelo original |
|---|---|---|
| 1 | 0,8103 | 0,8103 |
| 2 | 0,7261 | 0,7263 |
| 3 | 0,6909 | 0,6913 |

## Requisitos de hardware

- Dispositivo de destino: Samsung Galaxy S26 con Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon HTP v81 y Android 16. No se documenta compatibilidad con otros chips.
- Memoria pico en el dispositivo: 345 MB. El repositorio ocupa 0,3 GB y `models/encoder.bin` pesa 344 MB en FP16.
- No se documenta requisito de VRAM en GPU ni ejecución en tarjetas de escritorio: el despliegue está pensado exclusivamente para la NPU del dispositivo móvil.
- No cabe ni está previsto su uso en GPU de consumo (RTX 4090, etc.) con este artefacto; el binario QNN es específico para el SoC SM8850.
- Despliegue: Qualcomm QAIRT 2.50.0.260828 (backend QNN HTP, binarios de contexto) con un runner C++ propio de nnopt (no usa llama.cpp, LiteRT ni ONNX Runtime). El flujo requiere NDK r27d, el QAIRT indicado y `adb` para desplegar al dispositivo (`bash fetch.sh`, `build.sh`, `deploy.sh`).
- Latencia y throughput: 10,3 ms por embedding a 64 tokens, 34,7 ms a 256 y 87,2 ms a 512; carga de 0,63 s; 112-119 textos/s para consultas cortas y 12,3-17,5 textos/s con documentos truncados a 512 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de salida | Ventana | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| nnopt-dev/embeddinggemma-2-QAIRT | Port en FP16 para NPU Hexagon v81 | 768 / 256 / 128 | 512 tokens | Apache 2.0 | Android, Snapdragon 8 Elite Gen 5 (SM8850) | 7,8-87,2 ms por embedding; sin cuantización |
| google/embeddinggemma-2 | Modelo original (referencia) | 768 / 256 / 128 | 512 tokens | no disponible en la información | GPU/CPU vía safetensors | Es la base; las puntuaciones del port coinciden con coseno ≥ 0,99999 |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (embeddings de frases multilingües en dispositivo), por lo que la comparativa con alternativas queda no disponible.

## Limitaciones y advertencias

- Soberanía y atribución: el modelo es de Google (`google/embeddinggemma-2`); el repositorio solo redistribuye el port a QAIRT. Conviene revisar la licencia del modelo base además de la Apache 2.0 declarada en este repositorio.
- Hardware único: el artefacto (`encoder.bin`) está compilado para el SoC SM8850 (Snapdragon 8 Elite Gen 5) y solo se ha verificado en un Samsung Galaxy S26. No hay garantía de funcionamiento en otros dispositivos, aunque compartan familia de NPU.
- Sin cuantización: el despliegue requiere FP16, por lo que el consumo de memoria (345 MB pico, binario de 344 MB) es mayor que el de alternativas cuantizadas; no se documenta una variante INT8 o INT4.
- Límite de longitud: los textos superiores a 512 tokens se truncan, lo que puede descartar información relevante en documentos largos.
- Solo texto: no hay torres de visión ni audio en este port, a diferencia de otras variantes del ecosistema embeddinggemma que sí las incluyen.
- Prefijos de tarea: el usuario debe añadir manualmente el prefijo de prompt del modelo (por ejemplo, "task: search result | query: ..."); la model card no detalla los prefijos disponibles.
- Sesgos y alucinación: no se han publicado análisis de sesgos en la información disponible. Al ser un modelo de embeddings, el riesgo de alucinación propiamente dicha no aplica, pero sí el de falsos positivos en la recuperación por similitud.
- Rigor de la verificación: la validación se hizo sobre 18 casos y subconjuntos pequeños de MTEB; no se han publicado evaluaciones completas de MTEB para este port.
- Repositorio reciente: el modelo se creó el 30 de diciembre de 2026 y no tiene descargas ni likes registrados en el momento de la consulta; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/embeddinggemma-2-QAIRT
- Carpeta del port: https://huggingface.co/nnopt-dev/embeddinggemma-2-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- nnopt: https://nnopt.dev
