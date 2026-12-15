# Xylolabs/dinov2-small-QC

## Resumen

`Xylolabs/dinov2-small-QC` es una version cuantizada del backbone de vision auto-supervisado `facebook/dinov2-small` de Meta, empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. El modelo original es un ViT-S/14 de 12 capas que opera sobre imagenes RGB de 224x224 y produce embeddings de caracteristicas de imagen, no texto. La variante QC aplica cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits) y se distribuye en formato ONNX/ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`.

El interes de esta publicacion es de despliegue en el borde: permite ejecutar el extractor de caracteristicas de DINOv2 directamente sobre la NPU Hexagon HTP v68 de un SoC QCS6490 DragonWing, con un binario de 60,0 MB y una latencia medida de 42,0 ms por imagen (23,8 img/s), manteniendo una paridad de coseno de 0,9867 en el token CLS y 0,9885 en tokens frente al modelo en precision original. Es un proyecto comunitario independiente, sin afiliacion con Qualcomm, y hereda la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (Vision Transformer small, patch 14, 12 capas), auto-supervisado DINOv2 |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base DINOv2 ViT-S/14 ronda los 22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (etiqueta de la model card; el modelo es de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn), repo de 0,1 GB |
| Pipeline | image-feature-extraction |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo `burst`), SoC QCS6490 DragonWing |
| Tamano del binario | 60,0 MB |
| Modelo base | facebook/dinov2-small (commit `ed25f3a31f01`) |

## Arquitectura y entrenamiento

El modelo base `facebook/dinov2-small` es un Vision Transformer de tipo ViT-S/14 con 12 capas, entrenado de forma auto-supervisada con el metodo DINOv2 de Meta. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste fino supervisado o RLHF; DINOv2 es un modelo de representacion visual y no un modelo generativo de lenguaje, por lo que esos mecanismos no aplican del mismo modo.

La innovacion tecnica de esta publicacion concreta es la conversion y cuantizacion del backbone a un grafo ONNX ejecutable por el proveedor `onnxruntime-qnn` sobre la NPU Hexagon. La cuantizacion W8A16 reduce el peso del modelo a un binario de 60,0 MB y permite inferencia en el acelerador dedicado del SoC, con una perdida de fidelidad medida en terminos de similitud coseno de 0,9867 (CLS) y 0,9885 (tokens) respecto al modelo de referencia. No se indica en la informacion disponible si se empleo calibracion post-entrenamiento, GPTQ u otra tecnica de cuantizacion, ni el conjunto de calibracion.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings densos por imagen (token CLS) y por parche a partir de entradas RGB de 224x224.
- Backbone de vision auto-supervisado: util como extractor de caracteristicas congelado para tareas descendentes (clasificacion, recuperacion, segmentacion, deteccion) mediante cabezales ligeros.
- Ejecucion en NPU Hexagon: disenado para inferencia de baja latencia en el borde sobre hardware Qualcomm QCS6490.
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, no tiene modo de razonamiento ni capacidades de agente.
- No soporta vision-lenguaje, audio ni dialogo multi-turno.
- Salida determinista de embeddings; no hay decoding autoregresivo ni decodificacion especulativa.

## Casos de uso

- Recuperacion de imagenes por similitud en el borde: usar los embeddings CLS de 224x224 para indexar y buscar imagenes en un dispositivo con NPU Hexagon, con 23,8 img/s de throughput medido, adecuado para catalogos locales de miles de imagenes.
- Clasificacion de imagenes con cabezal ligero: congelar el backbone y entrenar una regresion logistica o un MLP pequeno sobre los embeddings para tareas de inspeccion visual en fabrica o campo.
- Deteccion de anomalias visuales en linea de produccion: comparar embeddings de piezas correctas frente a defectuosas mediante distancia coseno, aprovechando la baja latencia (42,0 ms por imagen) para inspeccion en tiempo real.
- Segmentacion y deteccion con cabezales especificos: emplear los tokens de parche como caracteristicas para modelos descendentes de segmentacion semantica o deteccion de objetos en dispositivos empotrados.
- Clasificacion de escenas o contenido en camaras inteligentes: ejecutar el extractor en la NPU del SoC para filtrar o etiquetar fotogramas antes de enviarlos a la nube, reduciendo ancho de banda.
- Prototipado de pipelines de vision en hardware Qualcomm: validar arquitecturas de vision sobre QCS6490 antes de portar modelos mayores, gracias a la paridad coseno de ~0,987 frente al modelo original.
- Extraccion de caracteristicas para busqueda visual en aplicaciones moviles: integrar el binario ONNX en una app que use `onnxruntime-qnn` para generar embeddings sin depender de conectividad.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`), segun la model card:

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| ViT-S/14 (224x224) | QCS6490 DragonWing | W8A16 | 60,0 MB | 42,0 ms (23,8 img/s) | 0,9867 CLS / 0,9885 tok cos |

No se han publicado en la informacion disponible resultados de benchmarks estandar (ImageNet top-1, retrieval, segmentacion) ni comparativas numericas con el modelo base en precision completa mas alla de la paridad coseno indicada. La model card remite a un archivo `BENCHMARKS.md` para el desglose completo de precision y detalles, cuyo contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario cuantizado ocupa 60,0 MB; el repo completo pesa 0,1 GB. No se indica el pico de memoria en ejecucion.
- Hardware objetivo: NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 DragonWing, en modo `burst`.
- GPU recomendadas: no aplica; el artefacto esta orientado a la NPU Hexagon, no a GPU de escritorio. No se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato QNN context binary no esta pensado para GPUs de consumo. El modelo base DINOv2 ViT-S/14 es pequeno y cabria en cualquier GPU consumer, pero esta variante concreta no documenta esa ruta.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` sobre dispositivo Qualcomm; el script de ejemplo `run_dinov2_qc.py` se ejecuta con `--image` y `--iters`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: 42,0 ms por imagen y 23,8 img/s en QCS6490 DragonWing con W8A16, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dinov2-small-QC | no disponible (base ~22 M) | imagen 224x224 RGB | 42,0 ms/img en QCS6490, paridad 0,9867 CLS | Apache-2.0 | Hugging Face, ONNX/QNN |
| facebook/dinov2-small | ~22 M (no confirmado en la info) | imagen 224x224 RGB | no disponible en la info | Apache-2.0 | Hugging Face, pesos originales |
| DINOv2 ViT-B/14 | no disponible | imagen 224x224 RGB | no disponible | Apache-2.0 | Hugging Face |
| Otros backbones ViT-S/14 cuantizados para NPU | no disponible | imagen 224x224 RGB | no disponible | variable | no disponible |

La comparativa se limita al modelo base y a variantes de mayor tamano de la familia DINOv2; no se dispone en la informacion proporcionada de datos de rendimiento de alternativas cuantizadas para NPU Hexagon.

## Limitaciones y advertencias

- Modelo de vision sin capacidades linguisticas: la etiqueta `en` de la model card no implica procesamiento de lenguaje; no genera texto ni responde preguntas.
- Entrada fija de 224x224 RGB: no se documenta soporte para resoluciones mayores ni para procesamiento de video nativo.
- Perdida de precision por cuantizacion: la paridad coseno es 0,9867 (CLS) y 0,9885 (tokens), lo que implica una degradacion pequena pero no nula frente al modelo en precision completa; para tareas sensibles conviene validar con el conjunto propio.
- Dependencia de hardware Qualcomm: el artefacto esta empaquetado como QNN context binary para Hexagon HTP v68; no es portable a otras NPUs ni a GPU sin reconversion.
- Licencia Apache-2.0: permite uso comercial con atribucion; debe revisarse el archivo `NOTICE` incluido en el repo.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado y sin validacion comunitaria amplia.
- No se documenta el metodo de cuantizacion ni el conjunto de calibracion, lo que dificulta evaluar el sesgo introducido en dominios muy distintos del de calibracion.
- No se han publicado benchmarks estandar de tareas descendentes en la informacion disponible; el rendimiento en retrieval, segmentacion o deteccion debe medirse por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/dinov2-small-QC
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Commit del modelo base referenciado: https://huggingface.co/facebook/dinov2-small/tree/ed25f3a31f01632728cabb09d1542f84ab7b0056
- Repositorio del autor (assets y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks referenciado en la model card: BENCHMARKS.md (en el propio repo de Hugging Face)
- Archivo de avisos legales referenciado: NOTICE (en el propio repo de Hugging Face)
- Script de ejemplo: dinov2-small-qc/run_dinov2_qc.py (en el propio repo de Hugging Face)
