# susana-witting/quiet-bert-base-cased

## Resumen
`susana-witting/quiet-bert-base-cased` es un fork de `google-bert/bert-base-cased`, el modelo encoder bidireccional de BERT desarrollado originalmente por Google Research y publicado en BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. El repositorio repite los pesos y la configuración del modelo base, fijados a la revisión `cd5ef92a9fb2f889e972770a36d4ed042daf221e`, bajo la misma licencia Apache 2.0. Cuenta con 108.932.934 parámetros totales en el Hub y un tamaño de repositorio de 1,8 GB.

No aporta innovaciones arquitectónicas ni un entrenamiento adicional documentado: la model card solo indica que es un fork y no describe entrenamiento, cuantizaciones ni datos de evaluación. Su relevancia es, por tanto, operativa: sirve como copia congelada de una revisión concreta de BERT-base-cased para reproducir experimentos o evitar cambios silenciosos en el modelo original.

Al tratarse de BERT-base y no de un modelo causal, su uso adecuado es de comprensión de texto y representaciones contextuales (clasificación, NER, extracción, reranking, embeddings), no de generación libre ni de diálogo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional BERT (BERT-base) |
| Parametros totales | 108.932.934 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; BERT-base estándar trabaja con 512 tokens (dato del modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en los metadatos del Hub; el modelo base es «cased» (sensible a mayúsculas) y se asocia tradicionalmente al inglés, pero no está declarado aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, TensorFlow, JAX y safetensors |

## Arquitectura y entrenamiento
El modelo es un fork de `google-bert/bert-base-cased`, es decir, un encoder Transformer bidireccional de 108.932.934 parámetros. No hay en la información proporcionada datos de arquitectura más allá de la etiqueta `bert` y del modelo base, ni detalles sobre capas, dimensiones ocultas o cabezas de atención. Tampoco se documenta ningún entrenamiento adicional, ajuste fino o proceso de RLHF/DPO posterior al modelo original; el repositorio referencia una revisión concreta del modelo base (`cd5ef92a9fb2f889e972770a36d4ed042daf221e`), lo que sugiere que el contenido es una instantánea de los pesos originales.

No se describe ninguna innovación técnica (decodificación especulativa, atención lineal, mezcla de expertos) ni la composición del dataset de entrenamiento. Cualquier dato sobre el preentrenamiento de BERT-base (corpus en inglés, objetivo de modelado de lenguaje enmascarado y predicción de frase siguiente) corresponde al modelo de Google y no está verificado en este repositorio.

## Capacidades
- Representaciones contextuales de tokens y de secuencia: extracción de embeddings para clasificación, regresión y recuperación.
- Comprensión de texto: clasificación de secuencias, análisis de sentimiento, detección de temas y similitud semántica.
- Etiquetado a nivel de token: reconocimiento de entidades nombradas, POS tagging, chunking y respuesta a preguntas extractiva mediante cabezas ajustadas.
- Reranking de candidatos en búsqueda y sistemas de recomendación basados en texto.
- Procesamiento sensible a mayúsculas (variante «cased»), relevante para entidades y acrónimos.
- No dispone de generación de texto autorregresiva, tool calling, capacidades de agente ni multimodalidad.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Clasificación de documentos internos: añadir una cabeza lineal sobre la salida de la secuencia para clasificar correos, tickets o incidencias; el modelo actúa como extractor de características congelado o ajustado.
- Reconocimiento de entidades en contratos y facturas: ajuste de una capa de etiquetado token a token para detectar fechas, importes y nombres, aprovechando la sensibilidad a mayúsculas del modelo «cased».
- Reranking en búsqueda corporativa: puntuar pares (consulta, documento) con la representación de la secuencia para reordenar los resultados de un motor léxico o vectorial.
- Respuesta a preguntas sobre bases de conocimiento: entrenar una cabeza extractiva que marque la posición de inicio y fin de la respuesta en el contexto.
- Sistemas de moderación y filtrado: clasificar mensajes en categorías de toxicidad o spam en un pipeline de alto rendimiento, donde un encoder de 109 M de parámetros ofrece bajo coste por petición.
- Extracción de relaciones y análisis de sentimiento en reseñas: combinar embeddings de secuencia con clasificadores ligeros para etiquetado fino a escala de lote.
- Reproducibilidad de investigaciones: al fijar una revisión concreta del modelo base, el fork permite repetir experimentos que dependían del estado exacto de `google-bert/bert-base-cased`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los metadatos de descargas (0) y likes (0) tampoco aportan señales de evaluación por pares.

## Requisitos de hardware
- Inferencia en FP32: aproximadamente 0,44 GB solo de pesos (108,9 M × 4 bytes), con un pico habitual de 1,5 a 2,5 GB incluyendo activaciones y batch.
- Inferencia en FP16/BF16: unos 0,22 GB de pesos; cabe con holgura en cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) y en portátiles con GPU integrada de menor capacidad usando lotes reducidos.
- CPU: es viable para lotes pequeños y tareas de clasificación o extracción de embeddings, con throughput de decenas a cientos de secuencias por segundo según longitud y núcleos; no se proporcionan mediciones concretas.
- GPU recomendadas: cualquier GPU moderna desde 8 GB; para entrenamiento o ajuste fino con lotes grandes, A100, H100, L40S o RTX 4090.
- Opciones de despliegue: vLLM no es la vía natural para un encoder; son adecuados Hugging Face Transformers, Text Embeddings Inference (TEI), TorchServe, ONNX Runtime y, para CPU, llama.cpp (si se dispone de conversión a GGUF) u OpenVINO.
- Latencia y throughput: no disponibles; dependen de la longitud de secuencia y del hardware.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| susana-witting/quiet-bert-base-cased | 108,9 M | No disponible (BERT-base estándar: 512) | Encoder BERT | Apache 2.0 | Hugging Face (fork, 0 descargas) |
| google-bert/bert-base-cased | 108,9 M | 512 | Encoder BERT | Apache 2.0 | Hugging Face, muy usado |
| google-bert/bert-base-uncased | 108,9 M | 512 | Encoder BERT | Apache 2.0 | Hugging Face, muy usado |
| roberta-base | 124,6 M | 512 | Encoder RoBERTa | MIT | Hugging Face, muy usado |

Frente a los originales, el fork no añade capacidades ni cambios de licencia; su única diferencia verificable es fijar una revisión concreta del modelo base.

## Limitaciones y advertencias
- Es un modelo de comprensión, no de generación: no debe usarse para completar texto, mantener conversaciones ni ejecutar herramientas.
- No hay información sobre idiomas soportados en el repositorio; si el comportamiento sigue al modelo base, el preentrenamiento es predominantemente en inglés y el rendimiento en castellano sería limitado.
- El límite de contexto de BERT-base es de 512 tokens; textos más largos requieren truncado o segmentación, con pérdida de información.
- Los sesgos del modelo base (género, raza, estereotipos en los embeddings) se heredan sin mitigaciones documentadas.
- No se documentan procesos de alineación ni evaluación de toxicidad; el riesgo de salidas sesgadas en clasificadores derivados es real.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y de licencia y documentar cambios si se redistribuye.
- El repositorio no documenta cuantizaciones ni verificación de integridad de los pesos; conviene validar la equivalencia con el modelo base antes de sustituirlo en producción.
- Descargas y likes son cero en el momento de la ficha: no hay evidencia comunitaria de uso ni de mantenimiento.

## Enlaces
- https://huggingface.co/susana-witting/quiet-bert-base-cased
- https://huggingface.co/google-bert/bert-base-cased
- https://arxiv.org/abs/1810.04805 (paper de BERT)
