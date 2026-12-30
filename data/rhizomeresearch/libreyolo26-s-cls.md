# RhizomeResearch/libreyolo26-s-cls

## Resumen

`libreyolo26-s-cls` es la conversión a JAX/Equinox, publicada por RhizomeResearch, de los pesos de clasificación de imágenes `LibreYOLO26s-cls` del proyecto LibreYOLO. El modelo original combina un backbone HGNetv2 con una cabeza específica de tarea (clasificación en este caso) y forma parte de una familia que cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento en Objects365.

La relevancia de esta ficha radica en que es un checkpoint de 3.236.032 parámetros (13,0 MB en disco) orientado a clasificación de imágenes RGB de 224×224 píxeles normalizadas según ImageNet, empaquetado en safetensors y consumible desde la librería `meristax`. La conversión preserva estadísticas de batch sin fusionar y ramas auxiliares entrenables, y la validación frente a la implementación original en PyTorch reporta un error absoluto máximo de 1,05e-05 y medio de 2,48e-06.

Es un modelo pequeño, de licencia Apache 2.0, pensado para integrarse en pipelines JAX con `jax.vmap` para procesamiento por lotes, y no es una versión oficial de los autores originales de LibreYOLO26.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone HGNetv2 con cabeza de clasificación específica de tarea (familia LibreYOLO26) |
| Parámetros totales | 3.236.032 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 3×224×224 píxeles) |
| Tipos de cuantización | No disponible (pesos en float32 según la especificación de entrada) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26; no es la licencia de Meristax) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LibreYOLO26: un backbone HGNetv2 seguido de una cabeza específica de clasificación. En las tareas densas de la familia (detección, segmentación, pose) se emplea un cuello CSP-PAFPN y NMS por clase; en esta variante de clasificación la salida es la predicción de clase sobre la imagen de entrada. La conversión a Meristax reorganiza los pesos al layout de parámetros de JAX/Equinox y los almacena en safetensors, conservando las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del checkpoint original.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El checkpoint upstream es `LibreYOLO26s-cls.pt` de la revisión `6bfb1006cce3f9e608bd2a7f2a2e4584d883249d`, con SHA-256 `6f05aab3270e023362ee713031e149cd67a7f2452393f54c0a1656d2f4d8475d`. La validación de la conversión incluye reproducción en doble precisión de la cabeza cruda y diferencias en float32 frente a la deriva de fusión propia de PyTorch.

## Capacidades

- Clasificación de imágenes RGB de 224×224 píxeles con normalización ImageNet.
- Inferencia en JAX/Equinox con un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- Preprocesado integrado mediante `model.preprocessing.preprocess(rgb)`, que acepta arrays HWC uint8 RGB.
- Carga de pesos con verificación de digest SHA-256 de cada archivo descargado.
- Carga directa en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en pipelines JAX: el modelo se carga con `meristax.from_pretrained` y se aplica sobre imágenes normalizadas de 224×224, integrándose de forma nativa en un stack JAX/Equinox sin conversión intermedia a PyTorch.
- Procesamiento por lotes de imágenes: al aceptar un ejemplo no batcheado, el uso de `jax.vmap` permite vectorizar la inferencia sobre lotes grandes en acelerador, adecuado para tareas de etiquetado masivo de datasets.
- Prototipado de visión en investigación: con 3,2 millones de parámetros y 13 MB de pesos, es viable ejecutar experimentos de clasificación en entornos con recursos limitados y comparar frente a la implementación PyTorch original.
- Validación de conversiones JAX: el registro de validación incluido en `config.json` (reproducción en doble precisión y diferencias en float32) sirve como referencia para verificar portabilidades de modelos de visión a JAX.
- Clasificación en dispositivos con poca memoria: el tamaño reducido del checkpoint permite cargarlo en GPU consumer o incluso en CPU con `device=`, útil para tareas de filtrado o preetiquetado.
- Base para fine-tuning: al conservar las ramas auxiliares entrenables y las estadísticas de batch sin fusionar, el checkpoint puede servir como punto de partida para ajuste en dominios específicos dentro de Meristax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3,2 millones de parámetros en float32 el checkpoint ocupa 13,0 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el modelo es compatible con aceleradores JAX mediante el argumento `device=`.
- GPU consumer: por el tamaño del checkpoint (13 MB) es previsible que quepa en cualquier GPU consumer, aunque no se especifican modelos concretos.
- Opciones de despliegue: librería `meristax` (JAX/Equinox) con `libreyolo26_s_cls(pretrained=True)` o `meristax.from_pretrained("RhizomeResearch/libreyolo26-s-cls")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo upstream `LibreYOLO/LibreYOLO26s-cls`, del que esta ficha es una conversión a JAX/Equinox con los mismos pesos (3.236.032 parámetros) y licencia Apache 2.0; la diferencia principal es el formato (safetensors con layout JAX/Equinox frente al checkpoint PyTorch `.pt`) y la librería de consumo (`meristax` frente a la implementación original).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de errores de clasificación propios de un modelo de visión de 3,2 millones de parámetros; no se publican métricas de precisión.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingües; la entrada está restringida a imágenes RGB de 224×224 normalizadas según ImageNet.
- Restricciones de licencia: los archivos derivan de LibreYOLO26 y conservan su licencia Apache 2.0, no las licencias MIT y Apache-2.0 de Meristax; los términos pueden cambiar upstream y conviene consultar la versión vigente antes de usar. El archivo `NOTICE` contiene la atribución requerida.
- Es una conversión independiente, no un lanzamiento oficial de los autores de LibreYOLO26, y no implica respaldo por su parte.
- La validación de la conversión reporta un error absoluto máximo de 1,05e-05 frente a la implementación original, por lo que pueden existir diferencias numéricas menores en producción.
- El modelo toma un ejemplo no batcheado por llamada; el batching debe gestionarse explícitamente con `jax.vmap`.
- No se especifican tipos de cuantización soportados ni requisitos de hardware validados.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s-cls
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26s-cls
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
