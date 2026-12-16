# Xylolabs/ms-marco-MiniLM-L6-v2-QC

## Resumen

ms-marco-MiniLM-L6-v2-QC es una version cuantizada en W8A16 del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm. El modelo resuelve la tarea de reordenacion (reranking) de pasajes en recuperacion de informacion: dado un par consulta-documento, devuelve una puntuacion de relevancia.

Arquitectonicamente es un transformer MiniLM de 6 capas con dimension oculta de 384, derivado del modelo base de MS MARCO, con una longitud de secuencia de 256 tokens. La relevancia practica de esta variante reside en que permite ejecutar el reranker en hardware movil o edge con aceleracion NPU, con una latencia medida de 20,9 ms por par (47,78 pares por segundo) sobre un SoC QCS6490 DragonWing.

El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM cross-encoder, 6 capas, hidden=384 |
| Parametros totales | no disponible (modelo base MiniLM-L6-v2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | binarios de contexto QNN (onnxruntime-qnn); repo basado en ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM de 6 capas con dimension oculta de 384, especializado en reranking de pasajes para MS MARCO. Al ser un cross-encoder, procesa conjuntamente la consulta y el pasaje en una unica pasada y emite una puntuacion de relevancia, a diferencia de los bi-encoders que codifican ambos por separado.

La variante QC no introduce entrenamiento nuevo: es una cuantizacion W8A16 del checkpoint base `cross-encoder/ms-marco-MiniLM-L6-v2` (revision `233902d25c44`) compilada a binarios de contexto QNN para la NPU Hexagon (HTP v68). El detalle de datos de entrenamiento, tokens y proceso de ajuste del modelo base no esta disponible en la informacion proporcionada.

## Capacidades

- Clasificacion de texto y puntuacion de relevancia para pares consulta-pasaje (reranking).
- Reordenacion de resultados en pipelines de recuperacion de informacion.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia de baja latencia en hardware edge (20,9 ms por par en QCS6490).
- Soporte de un solo idioma: ingles.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision.

## Casos de uso

- Reranking en motores de busqueda: reordenar los top-k pasajes devueltos por un recuperador bi-encoder o BM25 antes de mostrarlos al usuario, mejorando la precision del ranking con un coste de 20,9 ms por par.
- Busqueda semantica en dispositivos edge: integrar el reranker en dispositivos con SoC Qualcomm para busqueda local sin conexion, aprovechando la NPU Hexagon.
- Asistentes de documentacion on-device: puntuar fragmentos de documentacion tecnica recuperados localmente y presentar los mas relevantes en aplicaciones moviles.
- Filtrado de contexto para RAG: seleccionar los pasajes mas relevantes de un corpus recuperado antes de pasarlos a un modelo generativo, reduciendo el ruido en el contexto.
- Sistemas de preguntas y respuestas extractivas: ordenar candidatos de pasaje para un modulo de QA que extrae la respuesta del mejor pasaje.
- Clasificacion de relevancia en pipelines de datos: puntuar pares consulta-documento en procesos batch de curación o evaluacion de calidad de un indice de busqueda.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Cross-encoder (seq=256) | QCS6490 DragonWing | W8A16 | 20,7 MB | 20,9 ms (47,78 pares/s) | pos 0,9996 vs neg 0,0034 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), probado en QCS6490 DragonWing.
- Tamano del binario cuantizado: 20,7 MB en W8A16.
- No esta disenado para GPU de escritorio ni para inferencia en CPU convencional mediante este paquete; requiere ONNX Runtime QNN.
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, mas `numpy`, `tokenizers` y `huggingface-hub`. El repositorio incluye el script `run_reranker_qc.py` con opcion `--bench`.
- Latencia medida: 20,9 ms por par a seq_len=256, equivalente a 47,78 pares por segundo.
- VRAM estimada: no aplica (ejecucion en NPU, no en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L6-v2-QC | MiniLM-L6 (hidden=384) | 256 tokens | Binarios QNN | Apache-2.0 | Cuantizado W8A16 para NPU Hexagon |
| cross-encoder/ms-marco-MiniLM-L6-v2 | MiniLM-L6 (hidden=384) | 512 tokens (modelo base) | PyTorch/safetensors | Apache-2.0 | Modelo base sin cuantizar, ejecucion en CPU/GPU |
| Otros rerankers de la familia MiniLM (p. ej. L2, L12) | 2 a 12 capas | 512 tokens | PyTorch/safetensors | Apache-2.0 | Variantes de tamano y precision distintas |

Los datos de parametros exactos y contexto del modelo base no estan disponibles en la informacion proporcionada; la longitud de contexto de 256 tokens corresponde a la configuracion de esta variante cuantizada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para consultas o pasajes en otros idiomas.
- Ventana de contexto limitada a 256 tokens, lo que trunca pasajes largos.
- La cuantizacion W8A16 introduce una perdida de precision respecto al modelo base; la paridad reportada (0,9996 positivo frente a 0,0034 negativo) debe validarse en el dominio concreto de uso.
- Requiere hardware Qualcomm Hexagon con soporte QNN; no es portable a GPU o CPU sin reconversion.
- Es un modelo de clasificacion/reranking, no un generador: no produce texto ni responde preguntas directamente.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se han publicado datos de sesgos ni de evaluacion de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ms-marco-MiniLM-L6-v2-QC
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card del repositorio)
