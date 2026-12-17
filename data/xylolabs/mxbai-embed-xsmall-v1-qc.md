# Xylolabs/mxbai-embed-xsmall-v1-QC

## Resumen

`Xylolabs/mxbai-embed-xsmall-v1-QC` es una distribucion cuantizada del modelo de embeddings de frases `mixedbread-ai/mxbai-embed-xsmall-v1`, compilada como binarios de contexto QNN para la NPU Qualcomm Hexagon. El modelo base es un encoder BERT de 6 capas en ingles que produce vectores de 384 dimensiones mediante mean pooling sobre secuencias de hasta 256 tokens. Xylolabs lo compila en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) para ejecutarse sobre el stack `onnxruntime-qnn` en aceleradores Hexagon HTP.

El artefacto esta pensado para inferencia local de baja latencia en dispositivos con NPU Qualcomm (moviles, SoC de borde como el QCS6490 DragonWing), donde la carga de un modelo de embeddings en CPU resulta demasiado costosa en energia y latencia. La distribucion publica un unico shard de 20,4 MB y reporta 18,77 ms por embedding (53,27 embeddings/s) en un QCS6490 con modo `burst`, con una paridad coseno de 0,9493 frente al modelo original.

Su relevancia practica reside en habilitar pipelines de busqueda semantica, RAG o deduplicacion de texto enteramente en el dispositivo, sin depender de la nube, sobre hardware NPU de Qualcomm. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 6 capas (modelo base `mxbai-embed-xsmall-v1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`), un shard de 20,4 MB |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer tipo BERT de 6 capas orientado a `feature-extraction`, que genera embeddings de frases de 384 dimensiones mediante mean pooling sobre la secuencia de entrada (hasta 256 tokens). La version distribuida por Xylolabs no reentrena el modelo: lo cuantiza a W8A16 y lo compila en binarios de contexto QNN especificos para la NPU Hexagon de Qualcomm, con un unico shard de 20,4 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo tecnicas de RLHF/DPO. Tampoco se documenta en la model card la innovacion tecnica del proceso de cuantizacion mas alla de la precision W8A16 y el backend `onnxruntime-qnn`. El repositorio no ocupa espacio (0,0 GB reportados en la metadata de Hugging Face), lo que indica que los binarios se sirven por referencia externa o no estan incluidos en el snapshot publico.

## Capacidades

- Generacion de embeddings de texto en ingles (feature-extraction) con vectores de 384 dimensiones.
- Mean pooling sobre secuencias de hasta 256 tokens.
- Ejecucion acelerada en NPU Qualcomm Hexagon via `onnxruntime-qnn` (tags `qualcomm`, `hexagon`, `qnn`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder de embeddings, no un modelo generativo.
- No soporta tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en el dispositivo: el modelo indexa y consulta documentos en ingles en moviles o SoC de borde con NPU Qualcomm, aprovechando los 18,77 ms por embedding medidos en QCS6490 para mantener latencias interactivas sin conexion a la nube.
- RAG local en dispositivos de borde: genera embeddings de chunks de hasta 256 tokens para recuperacion aumentada en aplicaciones offline, con un unico shard de 20,4 MB que cabe en memoria de un SoC.
- Deduplicacion y agrupacion de texto: calcula similitud coseno entre embeddings de 384 dimensiones para detectar duplicados en catalogos, tickets o registros en el dispositivo.
- Clasificacion y enrutado de consultas: usa los embeddings como entrada a clasificadores ligeros (por ejemplo, enrutado de intents en asistentes de voz locales) con coste de inferencia minimo.
- Filtrado de contenido y moderacion offline: compara embeddings de mensajes contra prototipos de categorias para prefiltrar en el dispositivo antes de enviar a un servicio remoto.
- Recomendacion basada en contenido: genera embeddings de items y del historial del usuario en el dispositivo para recomendaciones locales sin exponer datos personales a la nube.
- Preprocesado en pipelines de vision-lenguaje en el borde: produce embeddings de texto para alinear con embeddings de imagen en sistemas multimodales embebidos.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 1 shard) | QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 20,4 MB | 18,77 ms (53,27 emb/s) | cos 0,9493 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a un archivo `BENCHMARKS.md` para el desglose completo de precisiones y detalles, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el shard ocupa 20,4 MB; el modelo base en fp32 ronda las decenas de millones de parametros, pero no se publica el recuento exacto. La ejecucion se realiza en memoria compartida del SoC, no en VRAM de GPU.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- Cabe en consumer GPU: no procede; el backend `onnxruntime-qnn` requiere NPU Qualcomm. No se documenta ruta de ejecucion en GPU de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (requerido), `numpy`, `tokenizers` y `huggingface-hub` para la descarga. El script de ejemplo es `run_bge_m3_qc.py --bench --iters 30`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,77 ms por embedding y 53,27 embeddings/s en QCS6490 DragonWing con `seq_len=256` y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/mxbai-embed-xsmall-v1-QC` | no disponible (encoder BERT de 6 capas) | 256 tokens | 53,27 emb/s en QCS6490, paridad cos 0,9493 | Apache-2.0 | Hugging Face, backend QNN/Hexagon |
| `mixedbread-ai/mxbai-embed-xsmall-v1` (base) | no disponible (encoder BERT de 6 capas) | 256 tokens | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, formato original |
| Otros encoders de embeddings en ingles de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base: la version cuantizada mantiene una similitud coseno de 0,9493 con respecto al original y reduce el peso a un shard de 20,4 MB ejecutable en NPU. No se dispone de datos para comparar con alternativas como `all-MiniLM-L6-v2` u otros encoders de embeddings.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto esta fijada en 256 tokens, insuficiente para documentos largos sin troceado previo.
- La cuantizacion W8A16 introduce una perdida de paridad coseno de 0,9493 frente al modelo base; en tareas sensibles a la similitud fina puede degradar la calidad de recuperacion.
- Dependencia estricta de hardware Qualcomm Hexagon y del stack `onnxruntime-qnn`; no es portable a GPU o CPU genericas sin recompilacion.
- El repositorio reporta 0,0 GB y 0 descargas, y fue creado en diciembre de 2026; la disponibilidad de los binarios no esta verificada en la informacion proporcionada.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial con las obligaciones habituales de atribucion y NOTICE.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de recuperar vecinos irrelevantes por la perdida de precision de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/mxbai-embed-xsmall-v1-QC
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-embed-xsmall-v1
- Revision del modelo base citada: https://huggingface.co/mixedbread-ai/mxbai-embed-xsmall-v1/tree/e6ac24e5d6efb8782b59de1647b3ececb4ece94e
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks referenciada (no incluida en la informacion proporcionada): BENCHMARKS.md en el repositorio del modelo
- Documento de licencia referenciado (no incluido en la informacion proporcionada): NOTICE en el repositorio del modelo
