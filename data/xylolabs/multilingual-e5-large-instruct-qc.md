# Xylolabs/multilingual-e5-large-instruct-QC

## Resumen

`Xylolabs/multilingual-e5-large-instruct-QC` es una version cuantizada y empaquetada en binarios de contexto QNN del modelo de embeddings de texto `intfloat/multilingual-e5-large-instruct`, preparada para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo original es un encoder transformer de 24 capas con dimension oculta de 1024, orientado a generar embeddings de frases y pasajes mediante mean pooling, con una longitud de secuencia de 256 tokens en esta variante.

El paquete, publicado por Xylolabs bajo licencia MIT, no contiene pesos en formato estandar (safetensors o GGUF) sino binarios de contexto QNN junto con el script `run_e5_qc.py` para ejecutar inferencia con `onnxruntime-qnn`. Su relevancia radica en que permite desplegar un encoder multilingue de 24 capas en hardware movil y de borde con aceleracion NPU, con una precision W8A16 y una fidelidad de 0.9961 de similitud coseno frente al modelo FP32.

El caso de uso principal es la generacion de embeddings multilingues en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing), donde se busca baja latencia y bajo consumo sin depender de GPU ni de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (24 capas), instruction-tuned, mean pooling |
| Parametros totales | no disponible (modelo base de la familia E5-large; el repo ocupa 0.9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len configurado en esta variante) |
| Tipos de cuantizacion | W8A16 (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es `intfloat/multilingual-e5-large-instruct`, un encoder transformer de 24 capas con dimension oculta de 1024, afinado para instrucciones y destinado a la extraccion de caracteristicas (feature-extraction). La representacion final se obtiene mediante mean pooling sobre la secuencia, con una ventana configurada de 256 tokens en esta variante cuantizada.

La variante QC no reentrena el modelo: toma el checkpoint `274baa43b0e1` del modelo base y lo convierte a binarios de contexto QNN para la NPU Hexagon (HTP v68) con cuantizacion W8A16. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, recuperacion y similitud entre frases.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Soporte multilingue con enfasis en ingles, coreano, chino, japones y cobertura multilingue general.
- Ejecucion acelerada en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el modelo genera embeddings de consultas y documentos en el dispositivo, permitiendo recuperacion local sin enviar texto a la nube y con latencia de 224.4 ms por lote de 256 tokens en QCS6490.
- Sistemas de recomendacion en el borde: calculo de similitud coseno entre embeddings de usuario y catalogo directamente en la NPU, reduciendo el trafico de red y el coste de servidor.
- Deduplicacion y agrupacion de contenido multilingue: comparacion de embeddings para detectar duplicados o clusters tematicos en corpus con mezcla de ingles, chino, japones y coreano.
- Clasificacion de texto por similitud a prototipos: uso de embeddings como caracteristicas de entrada para clasificadores ligeros en dispositivos con recursos limitados.
- RAG en el borde: indexacion y recuperacion de pasajes en un dispositivo con SoC Qualcomm, aprovechando la ventana de 256 tokens para fragmentos cortos.
- Filtrado de spam o moderacion de contenido: comparacion de mensajes entrantes contra embeddings de referencia de contenido no deseado, ejecutada localmente por privacidad.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 372.8 MB | 224.4 ms (4.46 emb/s) | 0.9961 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, MTEB, etc.) para esta variante.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68, probado en QCS6490 DragonWing).
- Tamano del binario del encoder: 372.8 MB en W8A16; el repositorio completo ocupa 0.9 GB.
- No esta disenado para GPU convencionales (A100, H100, RTX 4090); la ejecucion requiere el runtime `onnxruntime-qnn`.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con el script `run_e5_qc.py` incluido en el repositorio.
- Throughput medido: 4.46 embeddings por segundo con secuencia de 256 tokens en QCS6490.
- No se dispone de datos de latencia o throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/multilingual-e5-large-instruct-QC | no disponible (base E5-large) | 256 tokens | Binarios QNN (W8A16) | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct | no disponible en la informacion | no disponible en la informacion | safetensors (modelo base) | MIT | Hugging Face |
| Otras variantes cuantizadas de E5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto esta limitada a 256 tokens, insuficiente para documentos largos sin fragmentacion previa.
- La ejecucion esta restringida a hardware Qualcomm con soporte QNN; no es portable a GPU o CPU sin reconversion.
- La cuantizacion W8A16 introduce una desviacion de 0.0039 en similitud coseno frente a FP32, relevante en tareas sensibles a ranking fino.
- No es un modelo generativo: no sirve para chat, generacion de codigo ni razonamiento.
- La cobertura de idiomas documentada se centra en en, ko, zh, ja y multilingue general; el rendimiento en otros idiomas no esta verificado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia MIT proviene del modelo base; conviene revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-large-instruct-QC
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Checkpoint base referenciado: https://huggingface.co/intfloat/multilingual-e5-large-instruct/tree/274baa43b0e13e37fafa6428dbc7938e62e5c439
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
