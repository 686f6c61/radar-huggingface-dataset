# Xylolabs/snowflake-arctic-embed-xs-QC

## Resumen

`Xylolabs/snowflake-arctic-embed-xs-QC` es una distribucion cuantizada en binarios de contexto QNN del modelo de embeddings de texto `Snowflake/snowflake-arctic-embed-xs`, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un encoder de recuperacion compacto de 6 capas con dimension oculta de 384 y una longitud de secuencia de 256 tokens, con pooling CLS, pensado para generar representaciones vectoriales de frases y pasajes.

La aportacion de esta variante no es el modelo en si, sino el empaquetado: pesos cuantizados en formato W8A16 compilados como binarios de contexto QNN para el Hexagon HTP v68, ejecutables mediante `onnxruntime-qnn`. El resultado es un encoder de 20,4 MB que procesa secuencias de 256 tokens en 18,9 ms (52,76 embeddings por segundo) en un QCS6490 DragonWing, con una similitud coseno de 0,9938 frente a la referencia FP32.

Es relevante para desarrolladores que despliegan busqueda semantica o RAG en dispositivos edge con SoC Qualcomm, donde la NPU permite inferencia de baja latencia sin depender de GPU ni de la nube. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), 6 capas, pooling CLS |
| Parametros totales | no disponible (dimension oculta 384; tamano del binario W8A16: 20,4 MB) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios de contexto QNN |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN para Qualcomm Hexagon NPU, ejecutados con `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo base `Snowflake/snowflake-arctic-embed-xs` es un encoder transformer de 6 capas con dimension oculta de 384, disenado para recuperacion de texto mediante embeddings densos. Emplea pooling sobre el token CLS y una ventana maxima de 256 tokens, lo que lo orienta a frases, titulos y pasajes cortos mas que a documentos largos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante `-QC` de Xylolabs no reentrena el modelo: toma los pesos del checkpoint `d8c86521100d` del modelo base y los cuantiza a W8A16 para generar binarios de contexto QNN compatibles con el Hexagon HTP v68. La cuantizacion mantiene una paridad de 0,9938 en similitud coseno respecto al modelo FP32, lo que indica una degradacion numerica muy baja para tareas de recuperacion. El repositorio incluye un script (`run_arctic_embed_qc.py`) con modo `--bench` para validar latencia y paridad en el dispositivo.

## Capacidades

- Generacion de embeddings de texto para recuperacion (feature-extraction) en ingles.
- Busqueda semantica y similitud coseno entre consultas y pasajes.
- Pooling CLS con ventana de 256 tokens, adecuado para frases y parrafos cortos.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Ejecucion en dispositivos edge con SoC QCS6490 y HTP v68 en modo `burst`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en dispositivos edge: el encoder genera embeddings de consultas y pasajes en 18,9 ms por secuencia de 256 tokens sobre la NPU Hexagon, lo que permite busqueda vectorial local en un QCS6490 sin conexion a la nube.
- RAG en movilidad o IoT: indexar fragmentos cortos de documentacion tecnica y recuperar los mas relevantes antes de enviar el contexto a un LLM remoto, reduciendo el trafico y la latencia percibida.
- Deduplicacion y agrupacion de textos: calcular embeddings de titulos o descripciones y agrupar por similitud coseno en pipelines de ingesta de datos en el dispositivo.
- Clasificacion zero-shot por prototipos: comparar el embedding de una consulta contra embeddings de etiquetas precalculadas para enrutar tickets o mensajes sin entrenar un clasificador especifico.
- Filtrado previo en asistentes de voz o texto en ingles: descartar consultas irrelevantes o recuperar respuestas frecuentes desde una cache semantica antes de invocar un modelo generativo.
- Deteccion de contenido duplicado o casi duplicado en flujos de moderacion: el bajo coste por embedding (52,76 emb/s) permite procesar lotes de pasajes cortos en tiempo real en hardware embebido.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 20,4 MB | 18,9 ms (52,76 emb/s) | 0,9938 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de recuperacion (MTEB, MMLU u otros) para esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no esta pensado para GPU ni CPU generica.
- Tamano en disco: 20,4 MB para el binario W8A16 del encoder.
- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC, no en GPU.
- No cabe ni esta orientado a GPUs consumer (RTX 4090, etc.); requiere un SoC Qualcomm compatible con `onnxruntime-qnn`.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con `numpy`, `tokenizers` y `huggingface-hub` para el script de ejemplo.
- Latencia y throughput: 18,9 ms por secuencia de 256 tokens y 52,76 embeddings por segundo en QCS6490 con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/snowflake-arctic-embed-xs-QC | no disponible (binario 20,4 MB, W8A16) | 256 tokens | 18,9 ms / 52,76 emb/s en QCS6490; paridad 0,9938 cos vs FP32 | Apache-2.0 | Hugging Face (ONNX/QNN) |
| Snowflake/snowflake-arctic-embed-xs | no disponible (encoder 6 capas, hidden 384) | 256 tokens | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otros encoders de recuperacion compactos (p. ej. familia MiniLM) | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita a la relacion con el modelo base; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo base declara `en` como unico idioma, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Ventana de 256 tokens: los documentos o consultas mas largos deben trocearse, lo que puede perder contexto entre fragmentos.
- Es un encoder de embeddings, no un modelo generativo: no produce texto ni soporta tool calling ni agentes.
- Dependencia de hardware Qualcomm: los binarios QNN solo se ejecutan en NPU Hexagon compatibles con `onnxruntime-qnn`; no son portables a GPU o CPU sin reconversion.
- Paridad numerica de 0,9938 coseno frente a FP32: existe una degradacion pequena pero no nula que conviene validar en el dominio concreto de uso.
- Riesgo de alucinacion no aplica como tal, pero si el riesgo de recuperar pasajes irrelevantes si los embeddings se usan fuera de la distribucion de entrenamiento.
- Licencia Apache-2.0 del modelo base: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; revisar el fichero NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-xs-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs
- Checkpoint base referenciado: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs/tree/d8c86521100d3556476a063fc2342036d45c106f
- Repositorio de Xylolabs (assets y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
