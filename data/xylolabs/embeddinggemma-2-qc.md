# Xylolabs/embeddinggemma-2-QC

## Resumen
Xylolabs/embeddinggemma-2-QC es una version cuantizada y empaquetada como binario de contexto QNN de google/embeddinggemma-2 para la unidad de procesamiento neuronal (NPU) Qualcomm Hexagon. Se trata de un encoder de texto bidireccional de 24 capas con salida agrupada de 768 dimensiones, en precision W8A16, con longitud de secuencia de 512 y una tabla de embeddings FP16 mapeada en memoria en el host. El modelo mantiene la tarea de extraccion de caracteristicas (generacion de embeddings) del modelo base, que en su version original es multimodal y combina un backbone de texto de 270M parametros con encoders opcionales de vision (170M) y audio (300M), hasta 740M en total.

En esta version QC solo se incluye el encoder de texto (el modelo base google/embeddinggemma-2 presenta 740M parametros totales, con backbone de 270M; el binario QNN ocupa 176,31 MB). El modelo resuelve la necesidad de generar representaciones semanticas de baja latencia en dispositivos con NPU Qualcomm, como la placa QCS6490 DragonWing, para busqueda, RAG, clasificacion y clustering en el borde. Su relevancia actual radica en que permite ejecutar un encoder de embeddings de 768 dimensiones sin GPU, con un consumo medido de 344 MB de RSS y 45,7 °C en la plataforma de referencia.

La ficha describe el artefacto publicado en Hugging Face por Xylolabs, una comunidad independiente no afiliada a Qualcomm. La licencia es Apache 2.0, heredada de google/embeddinggemma-2, y el formato de distribucion es un binario QNN context (mas pesos y script de ejecucion) dentro de un repositorio ONNX Runtime de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 24 capas (encoder de texto); modelo base multimodal con encoders de vision y audio |
| Parametros totales | 740M en el modelo base (130M backbone + 140M embedder + 170M vision + 300M audio); binario QNN de 176,31 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens en el modelo base; secuencia de ejecucion del binario QNN: 512 tokens |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits); tabla de embeddings FP16 en host |
| Idiomas soportados | en, ko, zh, ja, de, fr, es (100+ idiomas en el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario de contexto QNN para Qualcomm Hexagon NPU; via ONNX Runtime QNN |

## Arquitectura y entrenamiento
El modelo base google/embeddinggemma-2 es un encoder multimodal de Google DeepMind con 740M parametros totales: un backbone de texto de 130M, un embedder de 140M y encoders modulares de vision (170M) y audio (300M). El backbone tiene 24 capas, dimension de modelo 512, dimension oculta 2048, ventana deslizante de 1024 tokens, vocabulario de 262.144 tokens, 4 cabezas de atencion, 2/1 cabezas KV (local/global), relacion local:global 5:1 y atencion GQA/MQA. Usa aprendizaje de representacion Matryoshka (MRL) con embeddings truncables a 128d, 256d, 512d y 768d, y prefijos de instruccion para orientar las representaciones a tareas (busqueda, clasificacion, clustering, similitud semantica).

La version QC de Xylolabs cuantiza y empaqueta solo el encoder de texto para la NPU Hexagon: 24 capas bidireccionales, W8A16, longitud de secuencia 512 y salida agrupada de 768 dimensiones. No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset) ni sobre si el modelo base empleo RLHF o DPO; el modelo base declara mejoras de aproximadamente un 14% en tareas de codigo frente a su predecesor. La innovacion de este artefacto es la exportacion a un binario de contexto QNN ejecutable en Hexagon HTP v68 con ONNX Runtime QNN.

## Capacidades
- Generacion de embeddings de texto (feature-extraction) en 768 dimensiones, con soporte de truncado MRL a 128, 256 y 512 dimensiones.
- Procesamiento de texto con ventana de contexto de 8K tokens en el modelo base; el binario QNN trabaja con seq_len=512.
- Multilingue: el modelo base soporta 100+ idiomas; la tarjeta del artefacto lista en, ko, zh, ja, de, fr y es.
- Representaciones orientadas a tarea mediante prefijos de instruccion (busqueda, clasificacion, clustering, similitud semantica).
- En el modelo base: multimodalidad nativa (texto, imagen, video y audio en un espacio vectorial unificado de 768 dimensiones) y manejo de codigo.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; es un encoder de embeddings, no un modelo generativo.

## Casos de uso
- Busqueda semantica en el borde: ejecutar el encoder en la NPU de dispositivos QCS6490 para indexar y consultar documentos sin depender de la nube, con embeddings de 768 dimensiones (o truncados a 256/128 para ahorrar almacenamiento).
- RAG en dispositivos moviles o empotrados: generar embeddings de fragmentos de hasta 512 tokens en local para alimentar un indice vectorial y recuperar contexto antes de invocar un LLM.
- Clasificacion y enrutado de texto: usar prefijos de instruccion de clasificacion para asignar etiquetas o categorias a tickets, correos o comentarios en el dispositivo, con latencia de 870,46 ms por lote de 512 tokens medido en QCS6490.
- Clustering de contenido para analitica local: agrupar noticias, reseñas o logs mediante similitud coseno de embeddings generados en la NPU, sin enviar datos sensibles fuera del dispositivo.
- Deduplicacion y deteccion de near-duplicates: comparar embeddings de documentos o registros para eliminar duplicados en pipelines locales de ingestión de datos.
- Asistente de busqueda multilingue en el dispositivo: soportar consultas y documentos en varios idiomas (el modelo base cubre 100+ idiomas) con un unico espacio vectorial de 768 dimensiones.
- Prototipado de aplicaciones de IA en el borde con Qualcomm: usar el binario QNN como referencia para medir consumo y latencia en placas DragonWing antes de integrar el encoder en una aplicacion final.

## Benchmarks y rendimiento
Datos de rendimiento del artefacto en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, seq_len=512, media de 20 ejecuciones tras 3 calentamientos):

| Hardware | Precision | Binario | Latencia mediana | Throughput | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 176,31 MB | 870,46 ms | 1,15 emb/s | 344 MB / 45,7 °C |

No se han publicado resultados de benchmarks de precision (por ejemplo, MTEB, MMLU o HumanEval) en la informacion disponible; la tarjeta remite a BENCHMARKS.md para la verificacion completa de precision.

## Requisitos de hardware
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68) en placa QCS6490 DragonWing; no esta pensado para GPU convencional.
- VRAM: no aplica; en la plataforma de referencia el consumo de memoria del proceso es de 344 MB (RSS).
- Binario QNN de 176,31 MB, mas los pesos del repositorio (0,5 GB en total).
- Cabe en hardware de borde/movil con NPU Qualcomm; no se indica compatibilidad con GPUs de consumo (RTX, A100, H100) en la informacion disponible.
- Despliegue mediante ONNX Runtime QNN (`onnxruntime-qnn`), con el script `run_embeddinggemma2_qcs6490.py`; en la placa con `fastrpc` 1.0.7 se requiere `sudo apt install fastrpc-dev`.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput medidos: 870,46 ms y 1,15 embeddings/s a seq_len=512 en QCS6490; no hay datos de otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/embeddinggemma-2-QC | 740M (base); binario QNN 176,31 MB | 8K (base); 512 (binario) | 768 (truncable a 128/256/512) | Apache 2.0 | Hugging Face, ONNX Runtime QNN |
| google/embeddinggemma-2 | 740M totales (130M+140M texto; 170M vision; 300M audio) | 8K | 768 (MRL) | Apache 2.0 | Hugging Face, multimodal |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con otros modelos de embeddings; por tanto, no se puede establecer una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias
- Es un modelo de embeddings (feature-extraction), no generativo: no produce texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La version QC solo incluye el encoder de texto; no incluye los encoders de vision y audio del modelo base.
- El binario QNN esta limitado a seq_len=512 y a hardware Qualcomm Hexagon; no hay evidencia de ejecucion en GPU o CPU convencionales.
- La tarjeta no documenta sesgos conocidos ni evaluaciones de robustez; al derivar de google/embeddinggemma-2, hereda los sesgos del modelo base, no cuantificados aqui.
- Riesgo de alucinacion no aplica de forma directa al ser un encoder, pero los embeddings pueden reflejar sesgos y errores semanticos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- La precision W8A16 puede introducir degradacion frente al modelo base en tareas sensibles; la tarjeta remite a BENCHMARKS.md para la verificacion, cuyo contenido no esta disponible en esta ficha.
- El script `run_embeddinggemma2_qcs6490.py` se reemplazo el 2026-12-29: la version anterior podia bloquear la placa si la NPU rechazaba un fichero de pesos; usar la version actual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-20).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/embeddinggemma-2-QC
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/embeddinggemma-2-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
