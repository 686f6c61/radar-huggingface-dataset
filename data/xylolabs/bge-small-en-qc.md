# Xylolabs/bge-small-en-QC

## Resumen

Xylolabs/bge-small-en-QC es un paquete de binarios de contexto QNN (Qualcomm Neural Network) del modelo de embeddings BAAI/bge-small-en, compilados específicamente para la NPU Hexagon de Qualcomm. El modelo base es un encoder BERT denso de 12 capas, orientado a inglés, que produce embeddings de 384 dimensiones mediante el token CLS. Xylolabs publica esta variante cuantizada en W8A16 (pesos de 8 bits, activaciones de 16 bits) con una longitud de secuencia fija de 256 tokens.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue para hardware edge con acelerador Hexagon (por ejemplo, el SoC QCS6490 DragonWing). Frente al modelo original en PyTorch o al formato ONNX genérico, esta versión ofrece un binario compilado de 40,9 MB que se ejecuta directamente sobre la NPU HTP v68 con una latencia medida de 39,17 ms por encoder (25,53 embeddings por segundo) y una paridad de coseno de 0,9901 respecto al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB, se distribuye bajo licencia MIT heredada de BAAI/bge-small-en y se integra en el ecosistema onnxruntime-qnn. No se trata de un modelo generativo: su pipeline es feature-extraction y su único cometido es transformar texto en vectores densos para búsqueda semántica, recuperación y clasificación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 12 capas (modelo base BAAI/bge-small-en) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en la compilación QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, gestionados via onnxruntime-qnn; el repo pesa ~0,1 GB |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-small-en es un transformer BERT de 12 capas orientado a la generación de embeddings densos, que agrega la representación mediante el token CLS y produce vectores de 384 dimensiones. Xylolabs no reentrena el modelo: toma el checkpoint de BAAI/bge-small-en (revisión 2275a7bdee23), lo cuantiza a W8A16 y lo compila como binarios de contexto QNN para la NPU Hexagon HTP v68 de Qualcomm.

La innovación técnica de este artefacto es el empaquetado y la compilación para aceleración NPU: el encoder completo, con secuencia fija de 256 tokens, cabe en un binario de 40,9 MB y se ejecuta en modo `burst` sobre el Hexagon HTP v68 del QCS6490 DragonWing. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO, ya que esta ficha es una redistribución cuantizada y no documenta el proceso de entrenamiento original.

## Capacidades

- Generación de embeddings de texto en inglés: produce vectores densos de 384 dimensiones a partir del token CLS.
- Extracción de características para búsqueda semántica y recuperación de información.
- Longitud de secuencia fija de 256 tokens en la compilación QNN; entradas más largas deben truncarse o dividirse.
- Ejecución acelerada en NPU Hexagon mediante onnxruntime-qnn, con modo `burst` en hardware QCS6490.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo exclusivamente de feature-extraction.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Búsqueda semántica en dispositivos edge: el modelo puede ejecutarse en la NPU Hexagon de un SoC QCS6490 para indexar y consultar documentos localmente, con 25,53 embeddings por segundo y sin depender de la nube.
- Recuperación aumentada (RAG) en hardware embebido: al generar embeddings de 384 dimensiones con latencia de 39,17 ms por secuencia de 256 tokens, es adecuado para pipelines RAG que deban operar offline en dispositivos con NPU Qualcomm.
- Clasificación de texto por similitud: comparando embeddings de consultas y etiquetas precalculadas se pueden construir clasificadores ligeros en el dispositivo, aprovechando la paridad de coseno de 0,9901 respecto al modelo de referencia.
- Deduplicación y agrupamiento de documentos: los embeddings permiten detectar duplicados o agrupar textos similares en aplicaciones de gestión documental local.
- Filtrado previo en pipelines de visión o voz: como etapa de embedding para seleccionar candidatos antes de un modelo mayor, reduciendo el cómputo en el dispositivo.
- Sistemas de recomendación basados en texto: generación de representaciones de descripciones o reseñas en el edge para calcular similitud con catálogos preindexados.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---:|---:|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 39,17 ms (25,53 emb/s) | cos 0,9901 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario compilado ocupa 40,9 MB; el consumo de memoria en el dispositivo es reducido, aunque no se detalla el pico de memoria en la información disponible.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU Hexagon (HTP v68), no para GPU.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con Hexagon HTP v68; no está pensado para GPUs consumer (RTX 4090, etc.) ni para aceleradores CUDA.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn, más numpy, tokenizers y huggingface-hub. El repositorio incluye el script `run_bge_m3_qc.py` con opción `--bench --iters 30` para medir latencia.
- Latencia y throughput estimados: 39,17 ms por encoder de 256 tokens y 25,53 embeddings por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-small-en-QC | No disponible | 256 tokens (fijo en QNN) | 39,17 ms/encoder, cos 0,9901 en QCS6490 | MIT | Hugging Face (onnxruntime-qnn) |
| BAAI/bge-small-en | No disponible | Hasta 512 tokens (modelo base) | No disponible en esta ficha | MIT | Hugging Face (PyTorch) |
| BAAI/bge-small-en-v1.5 | No disponible | Hasta 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita al modelo base y su variante v1.5, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada. La diferencia clave de la variante QC es el formato de despliegue (binarios QNN para Hexagon NPU) y la secuencia fija de 256 tokens, frente a la flexibilidad de contexto del modelo base en PyTorch.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés; su uso en otros idiomas degradará la calidad de los embeddings.
- Contexto fijo de 256 tokens: la compilación QNN fija seq_len=256, por lo que textos más largos deben truncarse o dividirse, a diferencia del modelo base que admite hasta 512 tokens.
- Cuantización W8A16: introduce una pérdida de precisión medida como paridad de coseno de 0,9901 frente al modelo de referencia; en tareas sensibles a pequeñas diferencias semánticas conviene validar el impacto.
- Dependencia de hardware Qualcomm: los binarios QNN solo se ejecutan en NPU Hexagon compatibles (HTP v68 en QCS6490); no son portables a GPU ni CPU sin recompilación.
- Proyecto comunitario no afiliado a Qualcomm: la model card declara explícitamente que no está respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Licencia MIT: permisiva para uso comercial, heredada de BAAI/bge-small-en; debe conservarse el aviso NOTICE del repositorio.
- Sin datos de benchmarks estándar (MTEB u otros) en la información disponible, lo que dificulta comparar su calidad de recuperación frente a otros encoders.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-small-en-QC
- Modelo base: https://huggingface.co/BAAI/bge-small-en/tree/2275a7bdee23
- Repositorio de assets y referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del autor: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
