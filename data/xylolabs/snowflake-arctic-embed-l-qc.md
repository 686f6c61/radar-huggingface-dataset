# Xylolabs/snowflake-arctic-embed-l-QC

## Resumen

snowflake-arctic-embed-l-QC es una cuantizacion especifica del modelo de embeddings Snowflake/snowflake-arctic-embed-l, publicada por Xylolabs en formato de context binaries QNN (Qualcomm Neural Network) para su ejecucion en la NPU Hexagon de chips Qualcomm. El modelo base es un encoder BERT de 24 capas orientado a recuperacion densa en ingles, con salida CLS de 1024 dimensiones y una longitud de secuencia configurada de 256 tokens en esta version compilada.

La relevancia de esta variante reside en que traslada la inferencia del encoder a hardware de bajo consumo (SoCs Qualcomm como el QCS6490 DragonWing), lo que permite desplegar busqueda semantica y RAG en dispositivos edge sin GPU dedicada. La cuantizacion W8A16 se distribuye en dos shards con un peso total de binarios de 375,0 MB y un rendimiento medido de 229,60 ms por lote de 256 tokens (4,36 embeddings por segundo) en el HTP v68, con una paridad coseno de 0,9961 frente al modelo original.

El repositorio es un proyecto comunitario independiente, no afiliado a Qualcomm, y mantiene la licencia Apache-2.0 del modelo base de Snowflake.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 24 capas (dense retrieval), salida CLS de 1024 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len configurada en la compilacion QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (ONNX Runtime QNN EP), 2 shards, 375,0 MB totales |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del encoder Snowflake/snowflake-arctic-embed-l, una arquitectura transformer BERT de 24 capas disenada para recuperacion densa de texto en ingles. Esta version concreta no aporta entrenamiento nuevo: se limita a compilar el modelo base (commit d8fb21ca8d90) en context binaries QNN ejecutables sobre la NPU Hexagon de Qualcomm mediante el execution provider onnxruntime-qnn.

La cuantizacion emplea precision W8A16 (pesos en 8 bits, activaciones en 16 bits) y se divide en dos shards para ajustarse a las restricciones de memoria del HTP. La longitud de secuencia se fija en 256 tokens, lo que acota el coste de atencion y permite una latencia predecible en hardware movil. No se documentan datos de entrenamiento adicionales, tecnicas de RLHF/DPO ni innovaciones de atencion: el comportamiento semantico viene heredado integramente del modelo base de Snowflake.

## Capacidades

- Generacion de embeddings de texto en ingles para recuperacion densa (feature-extraction).
- Representacion de consultas y documentos en un espacio vectorial de 1024 dimensiones con similitud coseno.
- Busqueda semantica y ranking de pasajes en corpus en ingles.
- Ejecucion en NPU Qualcomm Hexagon via ONNX Runtime QNN execution provider.
- Inferencia en dispositivo edge sin GPU dedicada.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos moviles: el modelo puede indexar y consultar un corpus local en el propio terminal usando la NPU Hexagon, con 1024 dimensiones y 256 tokens por pasaje, evitando enviar datos a la nube.
- RAG en edge para asistentes offline: integrado en una aplicacion Android o Linux embebido sobre QCS6490, permite recuperar fragmentos relevantes de documentacion local antes de pasarlos a un LLM pequeno o a un servicio remoto.
- Deduplicacion y clustering de documentos: al generar embeddings de 1024 dimensiones a 4,36 embeddings por segundo, es viable procesar lotes moderados de articulos o tickets para agrupar contenido similar en el dispositivo.
- Filtrado previo en pipelines de atencion al cliente: el encoder puede puntuar la similitud entre la consulta del usuario y una base de respuestas frecuentes antes de invocar un modelo generativo, reduciendo coste y latencia.
- Clasificacion zero-shot por similitud: comparando el embedding de un texto con embeddings de etiquetas precalculadas se pueden construir clasificadores ligeros sin entrenamiento adicional.
- Recomendacion de contenido: generando embeddings de items y del perfil del usuario en el dispositivo, se pueden calcular recomendaciones por vecino mas cercano sin exponer datos personales.
- Verificacion de paridad en pipelines de cuantizacion: el modelo sirve como referencia para validar que una compilacion QNN mantiene una paridad coseno aceptable (0,9961 en el benchmark publicado) frente al modelo original.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256, 2 shards) | QCS6490 DragonWing | W8A16 | 375,0 MB | 229,60 ms (4,36 emb/s) | cos 0,9961 |

No se han publicado resultados de benchmarks estandar (MTEB, MMLU u otros) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precisiones, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 375,0 MB en disco (2 shards); el consumo en memoria del HTP no esta detallado, pero es coherente con un modelo de este tamano en W8A16.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, validado en QCS6490 DragonWing; otros SoCs con Hexagon y soporte QNN podrian ser compatibles, aunque no se documentan.
- No esta pensado para GPU consumer (RTX 4090, etc.): el formato de pesos son context binaries QNN, no safetensors ni GGUF.
- Despliegue: ONNX Runtime con el execution provider onnxruntime-qnn (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`).
- Latencia y throughput: 229,60 ms por lote de 256 tokens, equivalente a 4,36 embeddings por segundo en el hardware de referencia.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el artefacto es especifico de QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snowflake-arctic-embed-l-QC | no disponible (base BERT 24 capas, 1024-dim) | 256 tokens | QNN context binaries (W8A16) | Apache-2.0 | Hugging Face (Xylolabs) |
| Snowflake/snowflake-arctic-embed-l | no disponible en la informacion | no disponible en la informacion | safetensors (modelo base) | Apache-2.0 | Hugging Face (Snowflake) |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a esta variante cuantizada, ya que la informacion proporcionada no incluye datos de modelos alternativos comparables en el mismo formato QNN.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion multilingue.
- La longitud de contexto esta fijada en 256 tokens en esta compilacion, inferior a la del modelo base; pasajes mas largos deben trocearse.
- Es un encoder de embeddings: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La cuantizacion W8A16 introduce una degradacion medida de paridad coseno de 0,9961 frente al modelo original; en dominios sensibles conviene validar la calidad de recuperacion.
- El artefacto es especifico de la NPU Hexagon de Qualcomm (QNN); no es portable a GPU o CPU sin reconvertir el modelo.
- Proyecto comunitario independiente: no cuenta con soporte ni respaldo de Qualcomm ni de Snowflake.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperaciones irrelevantes si los pasajes superan la ventana de 256 tokens o estan en otro idioma.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las marcas registradas de Qualcomm (Qualcomm, Dragonwing, Hexagon) segun el aviso de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-l-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l/tree/d8fb21ca8d90
- Repositorio del autor (assets y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card, no incluido en la informacion proporcionada
- NOTICE: referenciado en la model card, no incluido en la informacion proporcionada
