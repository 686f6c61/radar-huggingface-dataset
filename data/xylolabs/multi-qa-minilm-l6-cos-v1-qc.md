# Xylolabs/multi-qa-MiniLM-L6-cos-v1-QC

## Resumen

multi-qa-MiniLM-L6-cos-v1-QC es una version cuantizada del modelo de embeddings sentence-transformers/multi-qa-MiniLM-L6-cos-v1, publicada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un encoder de 6 capas con dimension oculta de 384, entrenado para recuperacion de informacion y busqueda semantica de preguntas y respuestas en ingles. Esta variante mantiene la arquitectura y el proposito del original, pero empaqueta los pesos en formato ONNX Runtime con el proveedor de ejecucion QNN para ejecutarse en hardware Qualcomm.

La relevancia de esta ficha radica en que permite ejecutar un encoder de embeddings en la NPU de un SoC Qualcomm con una latencia medida de 20,9 ms para secuencias de 256 tokens (47,83 embeddings por segundo) en un QCS6490 DragonWing, con una paridad coseno de 0,9477 frente al modelo en FP32. Es un ejemplo de despliegue en el borde (edge) de modelos de recuperacion, orientado a aplicaciones que necesitan embeddings locales sin depender de la nube.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que el contenido binario puede no estar completamente subido o que la metadata es incompleta. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 capas (MiniLM), hidden=384, mean pooling |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); tamano del encoder 20,5 MB |

## Arquitectura y entrenamiento

El modelo base sentence-transformers/multi-qa-MiniLM-L6-cos-v1 es un encoder Transformer de 6 capas derivado de MiniLM, con dimension oculta de 384 y una longitud maxima de secuencia de 256 tokens. Se entrena para producir embeddings de frases y preguntas mediante mean pooling sobre la salida del encoder, optimizados para similitud coseno en tareas de recuperacion de preguntas y respuestas. El modelo original se entrena con datos de pares pregunta-respuesta y pares de similitud semantica, aunque la informacion proporcionada no detalla el numero de tokens ni la composicion exacta del dataset.

La variante QC no reentrena el modelo: aplica cuantizacion W8A16 y lo compila a binarios de contexto QNN para la NPU Hexagon (HTP v68 en el caso medido). La innovacion tecnica principal es el despliegue en NPU con ONNX Runtime y el proveedor QNN, que permite inferencia local de embeddings con bajo consumo y latencia reducida. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que se trata de un modelo de extraccion de caracteristicas, no de generacion.

## Capacidades

- Generacion de embeddings de frases y preguntas para recuperacion de informacion y busqueda semantica.
- Similitud coseno entre consultas y documentos, adecuada para reranking y retrieval.
- Extraccion de caracteristicas (pipeline feature-extraction) con mean pooling.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime y QNN.
- Soporte de secuencias de hasta 256 tokens.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio.
- No es un modelo generativo: no produce texto, solo vectores.

## Casos de uso

- Busqueda semantica local en dispositivos moviles o embebidos: el modelo genera embeddings de consultas y documentos en la NPU Hexagon con 20,9 ms por secuencia de 256 tokens, lo que permite busqueda offline sin enviar datos a la nube.
- Recuperacion aumentada (RAG) en el borde: se usa para indexar y recuperar fragmentos de documentacion en ingles en dispositivos con SoC Qualcomm, reduciendo la dependencia de servidores externos.
- Reranking de resultados de busqueda: los embeddings coseno permiten reordenar candidatos recuperados por un indice aproximado, con una paridad de 0,9477 frente a FP32 que mantiene la calidad de ranking.
- Clasificacion de intenciones y preguntas frecuentes: se comparan embeddings de consultas de usuario con un conjunto de preguntas canonicas para enrutar solicitudes en sistemas de atencion al cliente.
- Deduplicacion y agrupacion de documentos: la similitud coseno permite detectar duplicados o agrupar textos similares en pipelines de ingestion de datos en ingles.
- Deteccion de similitud entre pares de textos en aplicaciones de moderacion o control de calidad: el modelo produce vectores comparables para decidir si dos fragmentos son semanticamente equivalentes.
- Indexacion de conocimiento en asistentes embebidos: integrado en un pipeline de ONNX Runtime con QNN, permite mantener un indice vectorial local en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos de benchmarks proporcionados corresponden a la variante cuantizada medida en un QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 20,5 MB | 20,9 ms (47,83 emb/s) | 0,9477 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon con un binario de 20,5 MB. En GPU o CPU, el modelo base de 6 capas y 384 dimensiones ocupa del orden de decenas de MB en FP32, pero no se proporciona una cifra exacta.
- GPU recomendadas: no disponible; el objetivo declarado es la NPU Qualcomm Hexagon (HTP v68 en el QCS6490 DragonWing).
- Cabe en consumer GPU: si, el modelo base es muy pequeno (6 capas, hidden=384), aunque la variante QC esta orientada a NPU Qualcomm y no a GPU de consumo.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (onnxruntime-qnn) para NPU Hexagon; el modelo base puede desplegarse con sentence-transformers, ONNX Runtime o llama.cpp en el caso de variantes GGUF, aunque no se proporcionan esos formatos en esta ficha.
- Latencia y throughput estimados: 20,9 ms por secuencia de 256 tokens y 47,83 embeddings por segundo en QCS6490 DragonWing con W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multi-qa-MiniLM-L6-cos-v1-QC (esta ficha) | no disponible (6 capas, hidden=384) | 256 tokens | 20,9 ms / 47,83 emb/s en QCS6490, paridad 0,9477 cos vs FP32 | Apache-2.0 | Hugging Face, formato QNN/ONNX Runtime |
| sentence-transformers/multi-qa-MiniLM-L6-cos-v1 | no disponible (6 capas, hidden=384) | 256 tokens | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, formato PyTorch/safetensors |
| Otras variantes cuantizadas de MiniLM-L6 | no disponible | 256 tokens | no disponible | Apache-2.0 (segun el modelo base) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion en castellano u otros idiomas.
- La longitud de contexto esta limitada a 256 tokens, insuficiente para documentos largos sin fragmentacion previa.
- La cuantizacion W8A16 introduce una perdida de paridad de 0,9477 en similitud coseno frente a FP32, lo que puede afectar a tareas de ranking muy sensibles.
- El repositorio muestra 0 descargas, 0 likes y un tamano de 0,0 GB, lo que indica que el contenido binario puede estar incompleto o no verificado; conviene comprobar la integridad antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se debe revisar el archivo NOTICE y las marcas registradas de Qualcomm mencionadas en la model card.
- Es un proyecto comunitario independiente no afiliado ni respaldado por Qualcomm; el soporte y el mantenimiento no estan garantizados.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero los embeddings pueden producir similitudes enganosas en dominios fuera de su distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/multi-qa-MiniLM-L6-cos-v1-QC
- Modelo base: https://huggingface.co/sentence-transformers/multi-qa-MiniLM-L6-cos-v1
- Revision del modelo base citada: https://huggingface.co/sentence-transformers/multi-qa-MiniLM-L6-cos-v1/tree/b207367332321f8e44f96e224ef15bc607f4dbf0
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/multi-qa-MiniLM-L6-cos-v1-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/multi-qa-MiniLM-L6-cos-v1-QC/blob/main/NOTICE
