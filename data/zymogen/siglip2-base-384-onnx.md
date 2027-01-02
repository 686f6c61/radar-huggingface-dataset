# zymogen/siglip2-base-384-onnx

## Resumen

`zymogen/siglip2-base-384-onnx` es una exportación a ONNX del modelo SigLIP 2 base-patch16-384 de Google, publicada por el usuario Zymogen para su uso en Zymogen Studio. SigLIP 2 es un modelo de visión-lenguaje de tipo dual encoder (torres separadas de imagen y texto) diseñado para tareas de representación conjunta: clasificación de imágenes con etiquetas de texto, búsqueda imagen-texto, zero-shot y extracción de características multimodales.

Esta exportación concreta separa el modelo en dos grafos ONNX, `vision.onnx` (unos 186 MB) y `text.onnx` (unos 564 MB), con pesos en fp16 y entradas y salidas en fp32. La torre de texto consume token ids proporcionados por el tokenizador de Gemma tras aplicar normalización a minúsculas ASCII, tal y como fue entrenado SigLIP 2 originalmente.

Su relevancia práctica radica en que permite ejecutar las dos torres de SigLIP 2 en runtimes ONNX (ONNX Runtime, entre otros) sin necesidad de PyTorch, facilitando el despliegue en entornos de producción, dispositivos con recursos limitados o pipelines que ya trabajan con ONNX. Al tratarse de una exportación con licencia Apache 2.0, es utilizable en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder transformer (torres de vision y texto separadas, SigLIP 2) |
| Parametros totales | No disponible de forma explicita; el repo ocupa 0,8 GB (vision.onnx 186,613,790 bytes; text.onnx 564,758,407 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; corresponde a SigLIP 2 base-patch16-384 (ventana de texto fija segun el modelo original) |
| Tipos de cuantizacion | Pesos en fp16, entradas y salidas en fp32; no se documentan otras cuantizaciones en esta exportacion |
| Idiomas soportados | No disponible (la torre de texto trabaja con token ids; el tokenizador es el de Gemma con normalizacion a minusculas ASCII) |
| Licencia | Apache-2.0 (igual que el modelo original de Google) |
| Formato de pesos | ONNX (`vision.onnx`, `text.onnx`), mas `vocab.json` para la tokenizacion |

## Arquitectura y entrenamiento

Esta ficha describe una exportación ONNX, no un entrenamiento nuevo. El modelo subyacente es SigLIP 2 base-patch16-384 de Google: un dual encoder con una torre de visión ViT con parches de 16x16 a resolución de entrada 384x384 y una torre de texto basada en transformer. Se exporta desde el commit `f775b65a79762255128c981547af89addcfe0f88` de `google/siglip2-base-patch16-384` mediante el script `export_siglip.py` incluido en el propio repositorio, que además verifica cada grafo frente a su fuente antes de escribirlo.

La torre de texto espera token ids tal como fue entrenada SigLIP 2: primero se normaliza el texto a minúsculas ASCII y después se tokeniza con el tokenizador de Gemma, cuyo vocabulario se distribuye como `vocab.json`. Los pesos de ambos grafos se ejecutan en fp16, mientras que las entradas y salidas permanecen en fp32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original en la información proporcionada.

## Capacidades

- Extracción de características de imagen (embeddings visuales mediante `vision.onnx`).
- Extracción de características de texto (embeddings textuales mediante `text.onnx`).
- Clasificación zero-shot de imágenes usando etiquetas de texto.
- Búsqueda y recuperación imagen-texto en espacio vectorial compartido.
- Componente de feature extraction expuesto en el pipeline de Hugging Face (`feature-extraction`).
- Ejecución en runtimes ONNX sin dependencia de PyTorch.
- Inferencia en fp16 con entradas y salidas fp32 para mayor compatibilidad numérica.
- No se documentan capacidades de generación de texto, tool calling, agentes, matemáticas, visión de alto nivel ni modo de razonamiento en la información disponible.

## Casos de uso

- Búsqueda de imágenes en un catálogo: codificar las imágenes con `vision.onnx` y las consultas en lenguaje natural con `text.onnx`, y usar la similitud en el espacio vectorial para recuperar las imágenes más relevantes. La separación en dos grafos ONNX permite preindexar las imágenes una sola vez y servir consultas de texto con baja latencia.
- Moderación o etiquetado automático de contenido visual: clasificación zero-shot frente a un conjunto de etiquetas textuales definidas por el operador, sin entrenar un clasificador específico, aprovechando la licencia Apache 2.0 para uso comercial.
- Clasificación de imágenes en entornos sin GPU y con presupuesto reducido: al ser ONNX con pesos fp16, puede desplegarse en ONNX Runtime en CPU o en dispositivos edge, integrado en pipelines existentes basados en ONNX.
- Enriquecimiento de bases de datos multimodales: generar embeddings de imagen y de texto para construir índices vectoriales que alimenten buscadores semánticos dentro de una aplicación web o interna.
- Filtrado previo en pipelines de datos: deduplicación o agrupación de imágenes por similitud calculando embeddings visuales con `vision.onnx` y aplicando clustering sobre vectores.
- Integración en sistemas de recomendación de contenido visual: combinar el embedding de imagen con embeddings de texto (por ejemplo, títulos o descripciones) para construir un espacio común y ordenar resultados por afinidad.
- Prototipado rápido con el script `export_siglip.py`: el propio repositorio documenta las entradas y salidas de cada grafo y la verificación frente al modelo original, lo que permite auditar la fidelidad de la exportación antes de llevarla a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta el script de exportación, los tamaños y los hashes SHA-256 de los ficheros (`vision.onnx`, `text.onnx` y `vocab.json`), sin cifras de evaluación como MMLU, HumanEval, GSM8K ni métricas de recuperación imagen-texto.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros pesan aproximadamente 186 MB (`vision.onnx`) y 565 MB (`text.onnx`); en fp16 el modelo completo cabe en torno a 1 GB de memoria, con margen adicional para activaciones en fp32.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es ejecutable en GPU de consumo como RTX 4090, RTX 3090 o incluso GPUs de gama media; no requiere A100 ni H100.
- Cabe en consumer GPU: sí, por tamaño de pesos; también puede ejecutarse en CPU mediante ONNX Runtime, aunque la latencia dependerá del hardware.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y cualquier runtime compatible con ONNX como ejecución en edge o en contenedores. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (texto) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zymogen/siglip2-base-384-onnx | Torres de vision y texto en ONNX fp16 (0,8 GB en repo) | No disponible | No publicados en la ficha | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| google/siglip2-base-patch16-384 (modelo fuente) | Base (origen de esta exportacion) | No disponible en la información | No publicados en la información | Apache-2.0 | Hugging Face, mantenido por Google |
| Otras exportaciones ONNX de modelos duales imagen-texto | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo fuente de Google, del que esta exportación deriva y al que reproduce fielmente según el script de exportación. No se dispone en la información proporcionada de cifras de rendimiento ni de modelos alternativos verificables para contrastar.

## Limitaciones y advertencias

- Es una exportación comunitaria: el repositorio pertenece a `zymogen`, no a Google; el crédito del modelo corresponde a Google y así lo indica el autor en la model card.
- No se publican resultados de evaluación ni métricas de rendimiento; cualquier decisión de despliegue en producción debería validarse contra el modelo original.
- Los idiomas soportados no están documentados; la torre de texto aplica normalización a minúsculas ASCII antes de tokenizar, lo que puede limitar la calidad con textos que dependan de mayúsculas, diacríticos o alfabetos no ASCII.
- La tokenización requiere el tokenizador de Gemma y el archivo `vocab.json` incluido; usar otro tokenizador o no aplicar el pase a minúsculas introduciría errores silenciosos.
- El modelo es de tipo dual encoder y no está diseñado para generación de texto conversacional, tool calling ni razonamiento de múltiples pasos; usarlo para esas tareas no es adecuado.
- Riesgo de alucinación y sesgos: no hay datos publicados en esta ficha sobre sesgos del modelo fuente ni evaluación de errores; conviene consultar la documentación de SigLIP 2 de Google.
- Licencia Apache-2.0: permite uso comercial, pero es recomendable revisar el archivo `LICENSE` del repositorio y las condiciones del modelo fuente antes de redistribuir.
- Repositorio recién publicado (creado y actualizado el 2027-01-02), con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento garantizado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zymogen/siglip2-base-384-onnx
- Modelo fuente (Google): https://huggingface.co/google/siglip2-base-patch16-384
- Perfil del autor: https://huggingface.co/zymogen
- Archivos incluidos: `vision.onnx`, `text.onnx` y `vocab.json` (con hashes SHA-256 documentados en la model card)
- Script de exportación: `export_siglip.py` (incluido en el repositorio)
