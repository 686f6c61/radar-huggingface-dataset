# RhizomeResearch/libreyolo26-l-obj365

## Resumen

`libreyolo26-l-obj365` es un modelo de deteccion de objetos en imagenes, variante "l" (large) de la familia LibreYOLO26 preentrenada sobre el dataset Objects365. Se trata de una conversion independiente de los pesos originales de LibreYOLO26 al formato nativo de Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox, distribuida por RhizomeResearch. El modelo base pertenece a LibreYOLO y la conversion mantiene la licencia Apache 2.0 del proyecto original.

La relevancia practica de esta ficha es acotada: el repositorio se publica como artefacto tecnico para usuarios de Meristax que necesitan ejecutar deteccion de objetos con pesos derivados de LibreYOLO26 fuera de PyTorch. Aporta 31.798.515 parametros, una entrada RGB fija de 3 x 640 x 640 en float32 y un checkpoint que ocupa 127,3 MB. No es un modelo de lenguaje ni un modelo generativo textual: no tiene ventana de contexto, no soporta tool calling y no maneja idiomas.

La comparacion con los modelos de la ficha estandar (LLM) resulta, por tanto, limitada. Los datos disponibles se centran en arquitectura de vision, precision numerica tras la conversion y procedimiento de validacion frente a la implementacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO de la familia LibreYOLO26: backbone HGNetv2, cuello CSP-PAFPN y cabeza especifica de tarea con NMS por clase |
| Parametros totales | 31.798.515 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 3 x 640 x 640 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la licencia MIT/Apache-2.0 propia de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox de Meristax) |

Datos adicionales del checkpoint:

| Campo | Valor |
|---|---|
| Variante | `libreyolo26_l_obj365` |
| Modalidad | vision |
| Biblioteca | `meristax` |
| Backend | JAX + Equinox |
| Tamano del checkpoint | 127,3 MB |
| Tamano del repo | 0,1 GB |
| Pipeline | object-detection |
| Entrada | tensor `x` de forma 3 x 640 x 640 (canales, alto, ancho), `float32`, RGB con letterbox normalizado en [0, 1] |
| Modelo base | `LibreYOLO/LibreYOLO26l-obj365` |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con una cabeza especifica para cada tarea. Las tareas densas emplean un cuello CSP-PAFPN y decodificacion con NMS por clase. La familia cubre deteccion sobre COCO, segmentacion de instancias, pose, deteccion orientada sobre DOTA, clasificacion sobre ImageNet y preentrenamiento sobre Objects365; esta variante concreta corresponde al preentrenamiento sobre Objects365 y esta orientada a deteccion de objetos.

La ficha no detalla el numero de tokens o imagenes vistas, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales. La conversion a Meristax preserva las estadisticas de batch sin fusionar y las ramas auxiliares entrenables, y almacena los pesos en safetensors con el layout de parametros JAX/Equinox. El `config.json` incluye un registro de validacion con reproduccion de la cabeza en doble precision, diferencias en float32 y la deriva de fusion propia de PyTorch.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640 x 640 px con normalizacion letterbox.
- Prediccion densa con NMS por clase sobre las salidas del cuello CSP-PAFPN.
- Extraccion de caracteristicas visuales mediante el backbone HGNetv2.
- Conservacion de ramas auxiliares entrenables y estadisticas de batch sin fusionar, util para continuar el ajuste fino.
- Ejecucion en JAX/Equinox con `jax.vmap` para procesar lotes; Merchantax evalua un ejemplo no batcheado por llamada.
- Carga con verificacion de SHA-256 de cada archivo descargado y opciones de `dtype` y `device` para precision o acelerador alternativos.
- No dispone de capacidades linguisticas, de tool calling, de agentes ni de razonamiento multi-paso.

## Casos de uso

- Deteccion de objetos en pipelines de vision por computador: carga del modelo con `meristax.from_pretrained("RhizomeResearch/libreyolo26-l-obj365")` y ejecucion sobre imagenes 640 x 640 para obtener cajas y clases.
- Prototipado de sistemas de vigilancia o conteo: el modelo detecta objetos en imagenes fijas con un checkpoint de 127,3 MB, adecuado para entornos de laboratorio o estaciones en borde con JAX.
- Ajuste fino sobre dominios propios: las estadisticas de batch sin fusionar y las ramas auxiliares entrenables permiten continuar el entrenamiento sobre datos especificos sin reconstruir el modelo.
- Validacion de conversiones numericas: el registro de validacion del `config.json` proporciona referencias de error absoluto maximo (0,0335) y error absoluto medio (0,000453) frente a la implementacion original, util para auditar conversiones a JAX.
- Integracion en proyectos JAX/Equinox: el modelo encaja en codigo que ya usa `jax.jit`, `jax.vmap` y aceleradores TPU/GPU, evitando la dependencia de PyTorch en tiempo de inferencia.
- Investigacion reproducible: la provenance del checkpoint incluye revision upstream y SHA-256 del archivo original, lo que permite reproducir la conversion a partir de los pesos de LibreYOLO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de validacion son los errores de conversion frente a la implementacion upstream: error absoluto maximo de 0,0335 y error absoluto medio de 0,000453.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de tamano, el checkpoint ocupa 127,3 MB y el modelo tiene 31.798.515 parametros en float32, lo que situa los pesos en unos 127 MB y la activacion de una imagen 3 x 640 x 640 en un rango reducido.
- GPU recomendadas: no disponibles. Al ejecutarse sobre JAX, puede desplegarse en cualquier acelerador con soporte de JAX (GPUs NVIDIA CUDA, TPU, Apple Silicon con Metal); la ficha no especifica modelos concretos.
- Ejecucion en GPU de consumo: plausible por tamano, pero no hay datos de compatibilidad ni de rendimiento publicados.
- Opciones de despliegue: biblioteca `meristax` con JAX/Equinox; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de este modelo con alternativas. La comparacion se limita a datos estructurales conocidos:

| Modelo | Parametros | Formato | Licencia | DISPONIBILIDAD |
|---|---|---|---|---|
| `RhizomeResearch/libreyolo26-l-obj365` | 31.798.515 | safetensors (JAX/Equinox) | Apache 2.0 | Repositorio Meristax |
| `LibreYOLO/LibreYOLO26l-obj365` (upstream) | No disponible | PyTorch (`LibreYOLO26l-obj365.pt`) | Apache 2.0 | Hugging Face |
| Otras variantes de LibreYOLO26 (COCO, DOTA, segmentacion, pose, clasificacion) | No disponibles | No disponible | Apache 2.0 | Repositorio LibreYOLO |

No se han identificado en la informacion otros modelos homerlogos con datos de rendimiento comparables.

## Limitaciones y advertencias

- Es un modelo de vision por computador; no soporta tareas de lenguaje, contexto largo ni razonamiento textual.
- Entrada fija de 3 x 640 x 640 px en float32 con preprocesado letterbox; no hay soporte documentado de resoluciones arbitrarias sin ajuste.
- La conversion es independiente y no esta respaldada por los autores originales; no debe interpretarse como un lanzamiento oficial de LibreYOLO.
- La licencia Apache 2.0 esta heredada del proyecto upstream; el contenido puede cambiar en el repositorio original y conviene revisar la version vigente antes de uso comercial. El archivo `LICENSE` del repo es una copia instantanea de esos terminos y `NOTICE` contiene la atribucion requerida.
- Los errores de conversion (maximo absoluto 0,0335) implican diferencias numericas no nulas frente a la implementacion PyTorch; si la precision es critica, conviene contrastar las salidas.
- No se han publicado benchmarks de precision (mAP, etc.) ni datos de sesgo o tasa de alucinacion; tratandose de deteccion de objetos, los riesgos pertinentes son falsos positivos y perdidas de deteccion, sin cuantificar.
- El modelo se distribuye con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion.
- La integracion requiere la biblioteca Meristax y JAX; no hay conversiones GGUF ni integraciones con runtimes de uso comun como vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-l-obj365
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
