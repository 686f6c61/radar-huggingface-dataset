# RhizomeResearch/libreyolo26-m-obb

## Resumen

`RhizomeResearch/libreyolo26-m-obb` es una conversión a JAX/Equinox del modelo de detección de objetos orientados `LibreYOLO/LibreYOLO26m-obb`, publicada por RhizomeResearch para su librería Meristax. LibreYOLO26 es una familia de modelos de visión de LibreYOLO que combina un backbone HGNetv2 con cabezas específicas por tarea; la variante `obb` (oriented bounding boxes) está entrenada para detección con cajas rotadas sobre imágenes aéreas (el dataset DOTA se menciona en la documentación del proyecto).

El checkpoint contiene 12.815.898 parámetros (51,4 MB en safetensors) y procesa entradas RGB de 3 × 1024 × 1024 píxeles en float32, con letterboxing al rango [0, 1]. La conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original, y valida la fidelidad numérica frente a la implementación en PyTorch con un error absoluto máximo de 0,00317 y un error absoluto medio de 6,18e-05.

Su relevancia es práctica: permite ejecutar un detector orientado de referencia en el ecosistema JAX/Equinox (con `jax.vmap` para lotes y carga verificada por SHA-256), algo poco común en modelos YOLO, que suelen distribuirse en PyTorch o mediante exportaciones GGUF/ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza específica de detección orientada (obb) |
| Parametros totales | 12.815.898 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3 × 1024 × 1024) |
| Tipos de cuantizacion | no disponible (pesos en float32; la carga admite `dtype=` para otra precisión) |
| Idiomas soportados | no aplica (modelo de visión sin capacidades de texto) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la del proyecto Meristax) |
| Formato de pesos | safetensors (diseño de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con un cuello CSP-PAFPN y cabezas por tarea; las tareas densas usan NMS por clase. La familia cubre detección COCO, segmentación de instancias, pose, detección orientada sobre DOTA, clasificación ImageNet y preentrenamiento con Objects365. Esta variante concreta es la de detección orientada (`obb`) de tamaño medio (`m`), con entrada de 1024 × 1024.

Los detalles de entrenamiento del modelo original (número de tokens o imágenes, composición exacta del dataset, uso de RLHF/DPO u otras fases de ajuste) no están disponibles en la información proporcionada; el modelo card solo indica que la familia incluye preentrenamiento con Objects365 y que el checkpoint deriva de `LibreYOLO/LibreYOLO26m-obb` en la revisión `76655f003dc77931695c51af83ab4034fc903319` (archivo `LibreYOLO26m-obb.pt`). La conversión a Meristax reordena los pesos al layout de parámetros de JAX/Equinox, conserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, y documenta en `config.json` una validación con repetición de cabeza en doble precisión y diferencias en float32 frente a la deriva de fusión de PyTorch.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (rotadas) sobre imágenes RGB de 1024 × 1024.
- Inferencia sobre un único ejemplo sin lote; el batching se hace con `jax.vmap`.
- Preprocesado integrado (`model.preprocessing.preprocess`) con letterboxing a [0, 1].
- Carga de checkpoints con verificación de digest SHA-256 de cada archivo descargado.
- Selección de precisión y dispositivo en la carga mediante `dtype=` y `device=`.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Detección de vehículos y barcos en imágenes aéreas o satelitales: la cabeza `obb` produce cajas rotadas, adecuadas para objetos con orientación arbitraria en vistas cenitales, a resolución nativa de 1024 × 1024.
- Análisis de imágenes de dron para inventario de infraestructuras: detección de paneles solares, naves industriales o almacenes con orientación variable, integrada en un pipeline JAX existente.
- Procesamiento por lotes en TPU/GPU con JAX: al ser un modelo Equinox, se puede vectorizar con `jax.vmap` y compilar con `jax.jit` para throughput sobre grandes volúmenes de imágenes.
- Investigación en visión por computador con JAX: punto de partida reproducible (validación numérica documentada frente a PyTorch) para comparar implementaciones o experimentar con ajuste fino en Equinox.
- Integración en servicios de teledetección: carga directa a otra precisión o acelerador con `dtype=`/`device=`, útil para desplegar en entornos con memoria limitada.
- Evaluación comparativa de detectores orientados: referencia de 12,8 M de parámetros y 51,4 MB para contrastar frente a detectores YOLO orientados en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento es la validación de fidelidad de la conversión: error absoluto máximo de 0,00317 y error absoluto medio de 6,18e-05 frente a la implementación upstream en PyTorch.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 51,4 MB en float32; con activaciones a 1024 × 1024 la huella es mayor, pero el tamaño del modelo (12,8 M de parámetros) es compatible con GPU de gama baja.
- GPU recomendadas: no hay datos específicos; por tamaño, cualquier GPU con unos pocos GB de VRAM debería bastar, incluida una RTX 4090 o GPUs de portátil. La librería soporta aceleradores vía `device=` (JAX, por ejemplo TPU/GPU).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; no se dispone de mediciones concretas.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía documentada. No se mencionan exportaciones a vLLM, llama.cpp, Ollama, TGI, ONNX ni TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Framework | Licencia |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-m-obb | 12,8 M | 3 × 1024 × 1024 | Detección orientada (obb) | JAX/Equinox (Meristax) | Apache 2.0 |
| LibreYOLO/LibreYOLO26m-obb (upstream) | no disponible | no disponible | Detección orientada (obb) | PyTorch | Apache 2.0 |
| Otros detectores orientados (p. ej. variantes YOLO-OBB o DOTA) | no disponible | no disponible | Detección orientada | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única diferencia documentada frente al upstream es el framework de ejecución y el formato de pesos (safetensors con layout Equinox frente al checkpoint `.pt` original).

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto ni soporta tool calling, agentes o diálogo.
- Entrada fija de 3 × 1024 × 1024 en float32 con letterboxing; no se documenta soporte para otras resoluciones.
- Solo acepta un ejemplo por llamada; el procesamiento por lotes requiere `jax.vmap`.
- Riesgo de falsos positivos y negativos propio de cualquier detector; no se publican métricas (mAP) que permitan calibrar el umbral de confianza.
- No hay información sobre sesgos del dataset de entrenamiento (posible sesgo hacia clases y condiciones de DOTA/Objects365).
- Licencia Apache 2.0 heredada de LibreYOLO26, no la de Meristax (MIT y Apache 2.0); los términos pueden cambiar upstream, por lo que conviene revisar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una publicación oficial de los autores de LibreYOLO26; no implica aval de los mismos.
- Repositorio recién creado (0 descargas, 0 likes), sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m-obb
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26m-obb
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
- Librería Meristax: https://github.com/RhizomeResearch/meristax
