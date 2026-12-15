# Xylolabs/bge-small-en-v1.5-QC

## Resumen

bge-small-en-v1.5-QC es una version cuantizada en W8A16 de BAAI/bge-small-en-v1.5, un codificador BERT de 12 capas para generacion de embeddings de texto en ingles, empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. El modelo realiza pooling CLS sobre secuencias de hasta 256 tokens y produce vectores de 384 dimensiones, orientado a tareas de recuperacion y similitud semantica.

La relevancia de esta variante radica en que traslada la inferencia de embeddings a hardware Qualcomm (HTP v68, modo burst), reduciendo el coste energetico y la latencia en dispositivos edge frente a ejecucion en CPU o GPU. El autor, Xylolabs, publica el artefacto como proyecto comunitario independiente, no afiliado a Qualcomm, bajo licencia MIT heredada del modelo base.

El repositorio ocupa aproximadamente 0,1 GB y los binarios principales pesan 40,9 MB, lo que facilita el despliegue en plataformas con memoria restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 12 capas (familia bge-small-en-v1.5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-small-en-v1.5 es un encoder transformer de tipo BERT con 12 capas y dimension de embedding de 384, entrenado para producir representaciones densas de frases y documentos mediante pooling CLS. Esta variante no introduce cambios arquitectonicos: conserva la topologia del modelo original y aplica cuantizacion de pesos a 8 bits con activaciones en 16 bits (W8A16), compilada a context binaries de QNN para la NPU Hexagon.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, ni sobre si hubo etapas de ajuste con datos especificos de recuperacion. La cuantizacion se valida mediante paridad coseno frente a FP32: 0,9781 de similitud coseno en la configuracion medida, lo que indica una degradacion controlada de las representaciones.

## Capacidades

- Generacion de embeddings de texto en ingles para similitud semantica y recuperacion.
- Pooling CLS con salida de 384 dimensiones.
- Procesamiento de secuencias de hasta 256 tokens.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de feature extraction.
- Sin capacidades multilingues (solo ingles).
- Sin soporte de vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos localmente en la NPU Hexagon, permitiendo recuperacion en tiempo real sin enviar datos a la nube, con latencia de 39,3 ms por embedding en QCS6490.
- Clasificacion y agrupamiento de textos en movil: los vectores de 384 dimensiones sirven para clustering de noticias o tickets en aplicaciones Android con chipset Qualcomm, aprovechando el bajo consumo de la NPU.
- Deduplicacion de contenido en dispositivos: comparar embeddings de articulos o mensajes para detectar duplicados en aplicaciones de notas o agregadores RSS sin conexion.
- Sistemas de recomendacion ligeros: calcular similitud entre perfiles de usuario y elementos de catalogo en tiempo real en hardware embebido.
- Filtrado de spam o moderacion preliminar: clasificar mensajes mediante similitud con prototipos etiquetados, ejecutando el encoder en la NPU para no consumir CPU.
- RAG en el borde con corpus pequenos: indexar un corpus limitado (hasta 256 tokens por fragmento) y recuperar pasajes relevantes para asistentes locales en ingles.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---:|---|---:|
| BGE-small (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 39,3 ms (25,46 emb/s) | 0,9781 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario W8A16 ocupa 40,9 MB; el repositorio completo, 0,1 GB.
- GPU recomendadas: no aplica; el artefacto esta compilado para NPU Qualcomm Hexagon (HTP v68), no para GPU.
- Cabe en hardware consumer: si, en plataformas Qualcomm compatibles como QCS6490 DragonWing; no esta pensado para RTX 4090 ni GPUs de escritorio.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el script de ejemplo run_bge_en_qc.py permite ejecutar y medir con la opcion --bench.
- Latencia y throughput estimados: 39,3 ms por embedding y 25,46 embeddings por segundo en QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-small-en-v1.5-QC | no disponible | 256 tokens | 39,3 ms en QCS6490; cos 0,9781 vs FP32 | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 | no disponible | 512 tokens (segun modelo base) | no disponible en la informacion | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | no disponible | 512 tokens (segun modelo base) | no disponible en la informacion | MIT | Hugging Face |

La variante QC se distingue por su ejecucion en NPU Qualcomm y su menor huella (40,9 MB), mientras que el modelo base y la variante base mantienen mayor contexto (512 tokens) pero no estan optimizados para Hexagon.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para textos en castellano u otros idiomas.
- Ventana de contexto limitada a 256 tokens, inferior a los 512 tokens del modelo base; textos mas largos deben fragmentarse.
- La cuantizacion W8A16 introduce una perdida de paridad de aproximadamente 0,022 en similitud coseno frente a FP32, relevante en tareas sensibles a ranking fino.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden producir recuperaciones erroneas en dominios muy especializados.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion segun el modelo base; consultar NOTICE.
- Dependencia de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin recompilar o usar el modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas mencionadas pertenecen a Qualcomm Incorporated.
- Sin datos publicados sobre sesgos del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-small-en-v1.5-QC
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia y avisos: NOTICE (referenciado en la model card del repositorio)
