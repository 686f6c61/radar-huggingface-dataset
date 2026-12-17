# Xylolabs/ast-finetuned-audioset-10-10-0.4593-QC

## Resumen

`Xylolabs/ast-finetuned-audioset-10-10-0.4593-QC` es una version cuantizada del Audio Spectrogram Transformer (AST) de MIT, adaptada para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend QNN de ONNX Runtime. El modelo original clasifica clips de audio de 10,24 segundos en 527 clases de AudioSet; esta variante mantiene exactamente esa tarea pero compila los pesos en un contexto QNN en precision W8A16 para el HTP v68.

El modelo base es un transformer de 12 capas que opera sobre espectrogramas log-Mel de `1x1024x128` (10,24 s de audio a 16 kHz con ventana de 10 ms y 128 bandas). El repositorio ocupa 0,3 GB y el binario de contexto QNN pesa 320,5 MB. La relevancia de esta ficha es que demuestra un flujo completo de despliegue edge de un modelo de audio en hardware Qualcomm, con paridad numerica verificada frente al modelo original.

La licencia es BSD-3-Clause, heredada del modelo base de MIT, y el proyecto es una iniciativa comunitaria independiente no afiliada a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (ViT-like), 12 capas |
| Parametros totales | no disponible (repo de 0,3 GB; binario QNN de 320,5 MB en W8A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10,24 s de audio (`1x1024x128` fbank) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16) |
| Idiomas soportados | en (etiquetas de AudioSet en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX / QNN context binary (`.onnx` para Hexagon HTP v68) |
| Clases de salida | 527 clases AudioSet |
| Libreria | onnxruntime, onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo `burst`) |
| Modelo base | MIT/ast-finetuned-audioset-10-10-0.4593 (commit `f826b80d2822`) |

## Arquitectura y entrenamiento

El modelo base es un Audio Spectrogram Transformer de 12 capas que divide el espectrograma log-Mel de entrada en parches y los procesa como una secuencia, de forma analoga a un Vision Transformer. La entrada es un tensor `1x1024x128` correspondiente a 10,24 segundos de audio; la salida es un vector de 527 logits, uno por clase de AudioSet. El modelo original fue afinado por MIT sobre AudioSet-2M/balanced y publicado en Hugging Face.

Esta variante no reentrena el modelo: parte del checkpoint `f826b80d2822` de MIT y lo convierte a un contexto QNN compilado en precision W8A16 para el Hexagon HTP v68. El proceso de cuantizacion es de tipo post-entrenamiento (los tags del repo apuntan a GPTQ/BFP en la organizacion Xylolabs, aunque la model card solo confirma W8A16). La model card reporta paridad numerica frente al modelo original: similitud coseno de 0,999924 y 16/16 coincidencias en top-1 sobre el conjunto de evaluacion.

## Capacidades

- Clasificacion de audio en 527 clases de AudioSet (sonidos ambientales, voces, musica, eventos, etc.).
- Entrada de audio fija de 10,24 segundos en formato fbank `1x1024x128`.
- Inferencia sobre NPU Hexagon de Qualcomm via ONNX Runtime QNN.
- Ejecucion en modo `burst` del HTP v68.
- Sin soporte de generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- Sin capacidades multilingues: las etiquetas de salida estan en ingles.
- No dispone de modo thinking ni de entrada multimodal distinta del audio.

## Casos de uso

- Clasificacion de eventos sonoros en dispositivos edge con NPU Qualcomm: el modelo procesa clips de 10,24 s a 1,12 clips/s sobre un QCS6490, lo que permite monitorizacion continua de sonido en camaras, sensores IoT o wearables sin depender de la nube.
- Deteccion de sonidos de alarma o seguridad en el hogar: las 527 clases de AudioSet incluyen alarmas, cristales rotos, disparos y otros eventos utiles para sistemas de alerta temprana en local.
- Etiquetado automatico de archivos de audio para bibliotecas multimedia: integrar el modelo en un pipeline batch que recorra grabaciones y asigne etiquetas AudioSet para indexacion y busqueda.
- Monitorizacion acustica industrial: clasificar ruidos de maquinaria en plantas o entornos de fabricacion para detectar anomalias acusticas, aprovechando la inferencia local y la baja latencia (895 ms por clip).
- Analisis de contenido en plataformas de audio: filtrar o categorizar clips subidos por usuarios (musica, voz, ruido, efectos) antes de su publicacion o recomendacion.
- Investigacion en audio y benchmarking edge: usar el binario QNN como referencia reproducible para medir rendimiento y paridad de modelos de audio en hardware Qualcomm, con el script de evaluacion incluido en el repo.
- Prototipado de sistemas de asistencia auditiva o accesibilidad: clasificar sonidos del entorno en tiempo casi real en dispositivos con NPU para generar avisos a personas con discapacidad auditiva.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| AST 527-class (`1x1024x128`) | QCS6490 DragonWing | W8A16 | 320,5 MB | 895,52 ms (1,12 clips/s, 11,4x tiempo real) | cos 0,999924, 16/16 top-1 |

No se han publicado resultados de benchmarks de precision (mAP, accuracy sobre AudioSet) en la informacion disponible; la model card solo reporta paridad numerica frente al modelo original y latencia en hardware.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). El binario QNN esta compilado especificamente para v68; no es portable a otras generaciones de HTP sin recompilacion.
- VRAM/RAM: no disponible de forma explicita; el binario de contexto pesa 320,5 MB y el repo completo 0,3 GB.
- No cabe en GPU consumer en el sentido habitual: el artefacto es un contexto QNN para NPU, no un checkpoint estandar para CUDA.
- Despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), usando el script `run_edge_vision_qc.py` incluido en el repo.
- Latencia medida: 895,52 ms por clip de 10,24 s, equivalente a 1,12 clips/s y 11,4x tiempo real.
- Throughput: no se reporta mas alla de la tasa de clips por segundo indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ast-finetuned-audioset-10-10-0.4593-QC | no disponible (binario 320,5 MB W8A16) | 10,24 s fbank `1x1024x128`, 527 clases | NPU Hexagon HTP v68 | BSD-3-Clause | Hugging Face (0 descargas, 0 likes) |
| MIT/ast-finetuned-audioset-10-10-0.4593 | no disponible | 10,24 s fbank `1x1024x128`, 527 clases | GPU/CPU generica | BSD-3-Clause | Hugging Face (modelo base) |
| Modelos de clasificacion de audio en ONNX Runtime generico | no disponible | variable | CPU/GPU | variable | no disponible |

La unica comparativa directa es con el modelo base de MIT: misma arquitectura, mismas clases y misma entrada, pero el modelo base no esta compilado para NPU. No se dispone de datos de benchmarks de precision para comparar con otros clasificadores de audio.

## Limitaciones y advertencias

- Modelo especifico para HTP v68: el contexto QNN no funciona en otras generaciones de Hexagon ni en GPU/CPU sin recompilacion.
- Entrada fija de 10,24 s: no admite clips de duracion arbitraria sin troceado previo.
- Clasificador puro: no genera texto ni razona; las etiquetas de salida son las 527 clases de AudioSet en ingles.
- Paridad reportada solo sobre 16 muestras (16/16 top-1): la validacion estadistica es limitada y conviene evaluar sobre un conjunto mayor antes de produccion.
- Sesgos del modelo base de MIT no documentados en la informacion disponible; AudioSet tiene cobertura desigual entre clases.
- Riesgo de confusion entre clases acusticamente similares inherente a un clasificador de 527 clases.
- Licencia BSD-3-Clause permite uso comercial con atribucion; consultar el archivo NOTICE del repo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio sin descargas ni likes en el momento de la consulta: soporte comunitario nulo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ast-finetuned-audioset-10-10-0.4593-QC
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Commit del modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593/tree/f826b80d28226b62986cc218e5cec390b1096902
- Repositorio de la organizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y avisos: NOTICE dentro del repositorio de Hugging Face
