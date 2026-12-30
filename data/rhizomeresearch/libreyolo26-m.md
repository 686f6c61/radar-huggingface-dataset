# RhizomeResearch/libreyolo26-m

## Resumen

`RhizomeResearch/libreyolo26-m` es una conversión a JAX/Equinox del modelo de detección de objetos LibreYOLO26m, publicada por RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales escrita en JAX/Equinox. El modelo original, desarrollado por LibreYOLO (autor citado: Xuban Ceccon), es un detector YOLO de la familia LibreYOLO26 que combina un backbone HGNetv2 con un cuello CSP-PAFPN y cabezas específicas por tarea con NMS por clase.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje, sino un detector de objetos de 12,4 millones de parámetros con entrada RGB de 3 x 640 x 640, licencia Apache 2.0 y pesos en safetensors. Su interés principal es que permite ejecutar detección de objetos en el ecosistema JAX/Equinox (con `jax.vmap` para lotes y control de precisión y dispositivo) en lugar de PyTorch, manteniendo las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, mientras que la tabla de checkpoint del propio autor indica 49,9 MB de pesos. La conversión fue validada frente a la implementación upstream con un error absoluto máximo de 0,0225 y un error absoluto medio de 0,000342.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 + cuello CSP-PAFPN + cabeza específica de tarea con NMS por clase |
| Parametros totales | 12.443.892 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3 x 640 x 640 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la licencia de Meristax) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |
| Libreria | meristax (JAX / Equinox) |
| Pipeline | object-detection |
| Modelo base | LibreYOLO/LibreYOLO26m |
| Revision upstream | 0276ef451404304c75d20a5fbd571b5b4c9dbb16 (checkpoint LibreYOLO26m.pt) |
| Tamano de pesos | 49,9 MB (según tabla del autor); repo: 0.0 GB en metadatos del Hub |
| Entrada | `x`: 3 x 640 x 640, float32, RGB con letterbox en [0, 1] |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con una cabeza específica de tarea. Las tareas densas utilizan un cuello CSP-PAFPN y NMS por clase. La familia cubre detección COCO, segmentación de instancias y pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. Esta conversión concreta corresponde a la variante `libreyolo26_m` de detección de objetos.

La conversión a Meristax reorganiza los pesos al layout de parámetros de JAX/Equinox y los almacena en safetensors. Se preservan las estadísticas de batch sin fusionar y las ramas auxiliares entrenables. El `config.json` incluye un registro de validación con repetición en doble precisión de la cabeza cruda, diferencias en float32 y la deriva de fusión propia de PyTorch. La comparación de salidas frente al upstream arroja un error absoluto máximo de 0,0225 y un error absoluto medio de 0,000342. No se proporcionan en la información disponible datos sobre número de tokens, composición del dataset de entrenamiento ni uso de RLHF/DPO, que además no aplican a un detector de objetos.

## Capacidades

- Detección de objetos en imágenes RGB de 3 x 640 x 640 con letterbox en [0, 1].
- La familia LibreYOLO26 incluye, además de detección COCO, segmentación de instancias, estimación de pose, detección orientada sobre DOTA, clasificación ImageNet y preentrenamiento Objects365; esta conversión concreta es la variante de detección.
- NMS por clase en las tareas densas.
- Ejecución en JAX/Equinox: carga con `meristax.from_pretrained("RhizomeResearch/libreyolo26-m")` o con `libreyolo26_m(pretrained=True)`.
- Procesamiento de un ejemplo sin lote por llamada; el batching se hace con `jax.vmap`.
- Carga con verificación de digest SHA-256 de cada fichero descargado.
- Selección de precisión y dispositivo en la carga mediante `dtype=` y `device=`.
- Preprocesado integrado: `model.preprocessing.preprocess(rgb)` sobre un array HWC uint8.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Detección de objetos en pipelines JAX existentes: si el resto del sistema (entrenamiento, aumento de datos, servido) ya está en JAX/Equinox, este checkpoint evita introducir una dependencia de PyTorch y permite componer el detector con `jax.vmap` para lotes y con `jit` para compilación.
- Servido en aceleradores con precisión reducida: la carga admite `dtype=` y `device=`, de modo que puede instanciarse directamente en float16/bfloat16 o en GPU/TPU sin conversión posterior.
- Procesado por lotes de imágenes en investigación: con 12,4 millones de parámetros y 49,9 MB de pesos, el modelo cabe holgadamente en memoria y permite barrer conjuntos de imágenes en una sola GPU con batching vía `jax.vmap`.
- Reproducción y auditoría de resultados: el `config.json` documenta la revisión upstream, el SHA-256 del checkpoint original y las diferencias numéricas frente a PyTorch, lo que facilita verificar que una inferencia en JAX coincide con la referencia.
- Base para fine-tuning en JAX: al conservar las ramas auxiliares entrenables y las estadísticas de batch sin fusionar, el checkpoint sirve como punto de partida para ajuste sobre dominios propios (por ejemplo, detección en imágenes aéreas si se adapta a la variante DOTA de la familia).
- Integración en herramientas de anotación y control de calidad: el pipeline `object-detection` y el preprocesado incluido permiten generar cajas candidatas sobre imágenes nuevas para revisión humana.
- Evaluación comparativa de backends: útil para medir la deriva numérica entre la implementación PyTorch de referencia y la implementación JAX/Equinox en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento proporcionado es la comparación de salidas frente a la implementación upstream: error absoluto máximo de 0,0225 y error absoluto medio de 0,000342.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 12.443.892 parámetros y pesos de 49,9 MB en el checkpoint, el modelo es muy pequeño; en float32 los pesos ocupan aproximadamente 50 MB y en float16/bfloat16 alrededor de 25 MB, a lo que hay que sumar activaciones para entradas de 3 x 640 x 640.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con soporte JAX es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de pesos indicado; no se detallan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: la única vía documentada es la librería Meristax (JAX/Equinox). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-m | 12.443.892 | 3 x 640 x 640 RGB | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Conversión JAX/Equinox de LibreYOLO26m |
| LibreYOLO/LibreYOLO26m | no disponible | 3 x 640 x 640 RGB (según la conversión) | Apache 2.0 | Hugging Face (upstream) | Implementación original en PyTorch; referencia de validación |
| Otras variantes de la familia LibreYOLO26 (detección COCO, segmentación, pose, DOTA, clasificación, Objects365) | no disponible | no disponible | Apache 2.0 (según upstream) | Repositorio LibreYOLO | Misma arquitectura base con cabezas específicas de tarea |

No se dispone en la información proporcionada de datos de benchmarks ni de parámetros de modelos alternativos de terceros (por ejemplo, otras familias YOLO) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso esperando esas capacidades es incorrecto.
- Sesgos conocidos: no disponible. Al ser un detector entrenado sobre COCO (y preentrenado con Objects365 según la familia), es previsible un rendimiento desigual según clase y dominio, pero no se documenta en la información disponible.
- Riesgo de alucinación en el sentido de falsos positivos y detecciones espurias: no se aportan métricas de precisión/recall (mAP) que permitan acotarlo.
- Limitaciones de entrada: la entrada está fijada a 3 x 640 x 640 con letterbox en [0, 1]; no se documenta soporte de otras resoluciones ni de otros espacios de color.
- Restricciones de licencia: los pesos derivan de LibreYOLO26 y conservan su licencia Apache 2.0, no las licencias MIT y Apache-2.0 de Meristax. El fichero LICENSE es una instantánea y los términos pueden cambiar upstream, por lo que conviene comprobar la versión vigente antes de usar el modelo. Es una conversión independiente, no una release oficial de los autores originales, y no implica su respaldo.
- Advertencia de trazabilidad: el modelo base declarado en metadatos es `LibreYOLO/LibreYOLO26m`, pero el autor indica que los pesos provienen de `LibreYOLO/LibreYOLO26m` en la revisión `0276ef451404304c75d20a5fbd571b5b4c9dbb16` con checkpoint `LibreYOLO26m.pt`; conviene fijar esa revisión en producción.
- Estado del repositorio: 0 descargas y 0 likes, y tamaño de repo 0.0 GB en metadatos frente a 49,9 MB declarados en la tabla del autor; el proyecto es muy reciente (creado y actualizado el 30 de diciembre de 2026) y no hay evidencia de uso en producción.
- Dependencia de la librería: requiere Meristax con soporte de LibreYOLO26; no se documentan exportaciones a otros formatos (ONNX, TensorRT, GGUF).
- Procesamiento sin lote nativo: cada llamada toma un único ejemplo; el batching debe hacerse explícitamente con `jax.vmap`.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Licencia upstream (Apache 2.0): https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
