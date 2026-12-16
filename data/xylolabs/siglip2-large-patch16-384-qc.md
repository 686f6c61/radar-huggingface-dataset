# Xylolabs/siglip2-large-patch16-384-QC

## Resumen

`Xylolabs/siglip2-large-patch16-384-QC` es una version cuantizada del modelo de vision-lenguaje `google/siglip2-large-patch16-384`, empaquetada como context binaries QNN para la NPU Hexagon de Qualcomm. Se trata de un modelo dual-encoder de recuperacion y clasificacion de imagenes zero-shot: un codificador de vision que procesa imagenes de 384x384 y un codificador de texto que procesa hasta 64 tokens con dimension de embedding D=1024.

El modelo resuelve el problema de ejecutar SigLIP2 en hardware de borde con aceleracion NPU de Qualcomm (HTP v68 en QCS6490 DragonWing) mediante cuantizacion W8A16, manteniendo una paridad de similitud coseno frente a FP32 de 0.9934 en el codificador de vision y 0.9992 en el codificador de texto. Es relevante porque permite desplegar clasificacion y recuperacion de imagenes zero-shot en dispositivos embebidos sin GPU dedicada.

El repositorio ocupa 1.3 GB y se distribuye bajo licencia Apache-2.0, con la libreria `onnxruntime` y el runtime `onnxruntime-qnn` como dependencias de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder SigLIP2 (vision + texto), cuantizado a QNN context binaries |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens en el codificador de texto |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (vision 449.8 MB, texto 333.6 MB) |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-large-patch16-384` (commit `1b426889ea62`), un dual-encoder de la familia SigLIP2 con parches de 16x16 y resolucion de entrada 384x384. La rama de vision produce embeddings de imagen y la rama de texto procesa hasta 64 tokens con dimension de embedding D=1024, permitiendo calculo de similitud coseno para clasificacion zero-shot y recuperacion imagen-texto.

La cuantizacion aplicada es W8A16 sobre el grafo original, compilada a context binaries QNN para ejecucion en Hexagon NPU. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion destacable de esta variante es la compilacion especifica para HTP v68 con modo `burst`, que reduce el coste de inferencia en hardware de borde.

## Capacidades

- Clasificacion de imagenes zero-shot mediante similitud coseno entre embeddings de imagen y etiquetas textuales.
- Recuperacion imagen-texto y texto-imagen (retrieval) con el par de codificadores.
- Procesamiento de imagenes a resolucion 384x384 con parches de 16x16.
- Codificacion de texto de hasta 64 tokens por consulta.
- Soporte multilingue segun los tags del modelo (en, multilingual).
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un LLM.

## Casos de uso

- Clasificacion zero-shot en dispositivos de borde: el modelo permite etiquetar imagenes de camara en tiempo real en un QCS6490 sin GPU, con 1.7 FPS en el codificador de vision y 20.3 QPS en el de texto, suficiente para pipelines de inspeccion o vigilancia de baja frecuencia.
- Busqueda visual en aplicaciones moviles: indexar embeddings de imagen generados en el dispositivo y consultar con texto en lenguaje natural, aprovechando la ventana de 64 tokens para consultas cortas.
- Moderacion de contenido en camaras IP: comparar frames contra un conjunto de etiquetas textuales predefinidas para detectar categorias de interes sin enviar imagenes a la nube.
- Filtrado de galerias y archivos: precomputar embeddings de texto de etiquetas y clasificar lotes de imagenes en dispositivos con NPU Qualcomm.
- Automatizacion industrial: inspeccion visual de piezas comparando la imagen capturada contra descripciones textuales de defectos, con latencia de 573.7 ms por imagen.
- Sistemas de recomendacion embebidos: generar embeddings de imagen en el dispositivo y cruzarlos con descripciones de producto almacenadas localmente.
- Prototipado de aplicaciones de vision sin servidor: el repositorio incluye `run_siglip2_qc.py` para validar el pipeline completo en hardware Qualcomm antes de integrarlo en produccion.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de vision (384x384) | QCS6490 DragonWing | W8A16 | 449.8 MB | 573.7 ms (1.7 FPS) | 0.9934 cos vs FP32 |
| Codificador de texto (64 tok) | QCS6490 DragonWing | W8A16 | 333.6 MB | 49.3 ms (20.3 QPS) | 0.9992 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing); no esta pensado para ejecucion en GPU o CPU generica.
- VRAM: no aplica; el modelo se ejecuta en memoria del SoC y NPU. Los binarios suman 449.8 MB (vision) y 333.6 MB (texto), aproximadamente 783 MB en disco.
- GPU recomendadas: no aplica; el runtime es `onnxruntime-qnn` para Hexagon NPU.
- Cabe en consumer GPU: no es el objetivo; el formato QNN context binary no es portable a CUDA.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn`, dependencias `numpy`, `pillow`, `tokenizers` y `huggingface-hub`; script de ejemplo `run_siglip2_qc.py`.
- Latencia y throughput: 573.7 ms por imagen (1.7 FPS) y 49.3 ms por consulta de texto (20.3 QPS) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/siglip2-large-patch16-384-QC | no disponible | 64 tokens | Apache-2.0 | Hugging Face, QNN para Hexagon |
| google/siglip2-large-patch16-384 (FP32) | no disponible | 64 tokens | Apache-2.0 | Hugging Face, PyTorch/Transformers |
| SigLIP2 base (variantes de menor tamano) | no disponible | 64 tokens | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es el formato de despliegue: la variante QC esta compilada para NPU Hexagon con cuantizacion W8A16, mientras que el original se ejecuta en PyTorch/Transformers sobre GPU o CPU. No se dispone de datos de rendimiento del modelo base en la informacion proporcionada para comparar latencias.

## Limitaciones y advertencias

- Es un modelo de embeddings para clasificacion y retrieval; no genera texto ni responde preguntas.
- La ventana de texto esta limitada a 64 tokens, lo que restringe consultas y etiquetas largas.
- La cuantizacion W8A16 introduce una perdida de paridad frente a FP32 (coseno 0.9934 en vision, 0.9992 en texto); en tareas sensibles a pequenas diferencias de similitud conviene validar el impacto.
- Los binarios QNN son especificos de Hexagon HTP v68; no son portables a otras NPU, GPU o CPU sin recompilacion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso NOTICE del repositorio.
- No se dispone de informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento en la documentacion proporcionada.
- Riesgo de alucinacion en el sentido de falsos positivos en clasificacion zero-shot cuando las etiquetas textuales son ambiguas o el dominio de imagen difiere del de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/siglip2-large-patch16-384-QC
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Commit del modelo base referenciado: https://huggingface.co/google/siglip2-large-patch16-384/tree/1b426889ea62b5a72bf9839009a1b184bfc9c178
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia: NOTICE dentro del repositorio de Hugging Face
