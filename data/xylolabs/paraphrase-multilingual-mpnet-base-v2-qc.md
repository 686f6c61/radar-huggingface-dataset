# Xylolabs/paraphrase-multilingual-mpnet-base-v2-QC

## Resumen

`Xylolabs/paraphrase-multilingual-mpnet-base-v2-QC` es una versión cuantizada en formato QNN (Qualcomm Neural Network) del modelo de embeddings de frases `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`. Lo publica Xylolabs y su propósito es ejecutar el encoder directamente sobre la NPU Hexagon de los SoC Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), en lugar de hacerlo sobre CPU o GPU. El modelo original es un transformer XLM-RoBERTa de 12 capas orientado a generar embeddings de frases multilingües mediante mean pooling.

La relevancia de esta variante es de despliegue en el borde: permite obtener embeddings semánticos multilingües en hardware Qualcomm con cuantización W8A16, manteniendo una paridad de coseno de 0,9964 frente a FP32. El contexto de entrada está limitado a 256 tokens y el binario del encoder ocupa 126,6 MB, con una latencia medida de 69,3 ms (14,44 embeddings por segundo) en QCS6490.

No es un modelo generativo: es un encoder de características (`feature-extraction`) que produce vectores de 768 dimensiones para tareas de similitud semántica, búsqueda, clustering y recuperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa de 12 capas (encoder) con mean pooling |
| Parámetros totales | no disponible (modelo base de tipo base, ~278 M típico de la familia, dato no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantización | W8A16 (pesos int8, activaciones fp16) en binarios QNN |
| Idiomas soportados | en, ko, zh, ja, multilingual (el base es multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn); repositorio de 0,5 GB |
| Dimensión de embedding | 768 (`hidden=768`) |
| Librería | onnxruntime (con `onnxruntime-qnn`) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es `paraphrase-multilingual-mpnet-base-v2`, un encoder XLM-RoBERTa de 12 capas con dimensión oculta de 768, entrenado por Sentence-Transformers como modelo de embeddings de frases multilingüe. La variante publicada por Xylolabs no reentrena el modelo: cuantiza los pesos a W8A16 y los compila en context binaries QNN para el Hexagon HTP v68 de Qualcomm, preservando el pipeline de mean pooling sobre la salida del encoder.

La información disponible no detalla el dataset de entrenamiento del modelo base (número de tokens, composición ni si hubo etapas de ajuste con datos de paráfrasis), más allá de su naturaleza multilingüe y su orientación a similitud semántica de frases. La innovación destacable de esta ficha es el empaquetado QNN: reduce el encoder a un binario de 126,6 MB y habilita inferencia en NPU con una paridad de coseno de 0,9964 frente a FP32 en QCS6490.

## Capacidades

- Generación de embeddings de frases de 768 dimensiones para similitud semántica.
- Recuperación y búsqueda semántica multilingüe (en, ko, zh, ja y otros idiomas del modelo base).
- Clustering y deduplicación de textos por similitud de embeddings.
- Detección de paráfrasis y comparación de similitud entre oraciones.
- Ejecución en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- Inferencia en el borde con latencia de 69,3 ms por lote de 256 tokens en QCS6490.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder de características.

## Casos de uso

- Búsqueda semántica en dispositivos Qualcomm: indexar y consultar documentos o consultas de usuario localmente usando los embeddings de 768 dimensiones, aprovechando la NPU Hexagon para evitar depender de la nube.
- Deduplicación de contenidos multilingües: calcular embeddings de titulares o fichas en inglés, coreano, chino y japonés y agrupar por similitud coseno para eliminar duplicados en pipelines de datos.
- Clasificación de intenciones en asistentes de voz embebidos: convertir la transcripción en un embedding y compararlo contra prototipos de intención precalculados, con latencia inferior a 100 ms en QCS6490.
- Enrutamiento de consultas en atención al cliente: asignar tickets o mensajes a categorías mediante vecinos más cercanos sobre embeddings, ejecutándose en el propio terminal o gateway de borde.
- Sistemas de recomendación de contenido: generar embeddings de descripciones de artículos o productos y recuperar los más similares para el usuario en tiempo real sobre hardware Qualcomm.
- Detección de paráfrasis y plagio en el borde: comparar pares de oraciones con el encoder cuantizado para señalar coincidencias semánticas sin enviar el texto a servidores externos.
- Filtrado previo en pipelines RAG: usar el encoder como primera etapa de recuperación en dispositivos con NPU Qualcomm antes de invocar un LLM en la nube.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 126,6 MB | 69,3 ms (14,44 emb/s) | 0,9964 cos vs FP32 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, MTEB, etc.) para esta variante cuantizada.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing) como destino principal; requiere `onnxruntime-qnn`.
- El binario del encoder ocupa 126,6 MB en W8A16, por lo que cabe holgadamente en la memoria del SoC.
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para ejecución CUDA; el formato QNN es específico de Qualcomm.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn`, con el script `run_mpnet_qc.py` incluido en el repositorio.
- Latencia medida: 69,3 ms por inferencia de 256 tokens (14,44 embeddings/s) en QCS6490 en modo `burst`.
- No se dispone de datos de VRAM ni de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/paraphrase-multilingual-mpnet-base-v2-QC | Encoder de embeddings cuantizado W8A16 para NPU Qualcomm | 256 tokens | ONNX/QNN | Apache-2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | Encoder de embeddings FP32 original | 512 tokens (típico del base) | PyTorch/safetensors | Apache-2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Encoder de embeddings multilingüe más pequeño | 128-256 tokens | PyTorch/safetensors | Apache-2.0 | Hugging Face |

La ventaja diferencial de la variante QC es la ejecución en NPU Hexagon con un binario de 126,6 MB y paridad de coseno de 0,9964; el modelo original ofrece mayor contexto y portabilidad estándar, pero no está optimizado para NPU Qualcomm.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- La longitud de contexto está limitada a 256 tokens; textos más largos deben truncarse o dividirse.
- La cuantización W8A16 introduce una pérdida mínima pero no nula (paridad de coseno 0,9964 frente a FP32).
- El formato QNN está atado a hardware Qualcomm Hexagon; no es portable a GPU o CPU sin conversión.
- No se han publicado benchmarks estándar (MTEB u otros) para esta variante; solo la latencia y la paridad en QCS6490.
- Posibles sesgos heredados del modelo base multilingüe, no evaluados en la información disponible.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el archivo NOTICE del repositorio para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/paraphrase-multilingual-mpnet-base-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio de assets/scripts de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia y atribuciones: NOTICE (en el repositorio de Hugging Face)
