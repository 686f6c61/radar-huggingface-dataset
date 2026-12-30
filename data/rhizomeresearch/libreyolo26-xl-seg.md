# RhizomeResearch/libreyolo26-xl-seg

## Resumen

libreyolo26-xl-seg es una conversión a JAX/Equinox del modelo de segmentación de instancias LibreYOLO26xl-seg, publicada por RhizomeResearch dentro de la biblioteca Meristax. LibreYOLO26 es una familia de modelos de visión por computador que empareja un backbone HGNetv2 con cabezas específicas de tarea; en este caso, la variante xl está orientada a segmentación de instancias, con cuello CSP-PAFPN y NMS por clase.

El modelo original lo desarrolla el proyecto LibreYOLO (autor citado: Xuban Ceccon, 2026) y se distribuye bajo licencia Apache 2.0. Esta conversión no es un lanzamiento oficial del autor upstream, sino una adaptación independiente que preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, y que se valida comparando las salidas con la implementación de PyTorch (error absoluto máximo de 0,03 y error absoluto medio de 0,000151).

Es relevante porque permite ejecutar un detector-segmentador YOLO de tamaño xl dentro de un stack JAX/Equinox, con soporte para `jax.vmap`, carga directa en otra precisión o acelerador y verificación de integridad SHA-256 de los ficheros descargados. El checkpoint ocupa 231,1 MB y los metadatos del Hub registran 57.733.743 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza de segmentación de instancias; NMS por clase |
| Parametros totales | 57.733.743 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3 × 640 × 640) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se documenta float32 y cambio de precisión al cargar mediante `dtype=`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con cabezas específicas de tarea. Para tareas densas, como la segmentación de instancias, emplea un cuello CSP-PAFPN y aplica NMS por clase. La familia cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. Esta variante concreta (`libreyolo26_xl_seg`) es la conversión a Meristax del checkpoint `LibreYOLO26xl-seg.pt` del repositorio `LibreYOLO/LibreYOLO26xl-seg` (revisión `0d952f8090dcb27300190b686f638b35ab7e0075`).

La conversión mantiene las estadísticas de batch sin fusionar y las ramas auxiliares entrenables. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint, además de un registro de validación con repetición de la cabeza en doble precisión, diferencias en float32 y la deriva de fusión propia de PyTorch. No se dispone de datos sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO; no aplica en un modelo de visión supervisado de este tipo.

## Capacidades

- Segmentación de instancias sobre imágenes RGB de 640 × 640 (entrada letterboxed en [0, 1]).
- Detección de objetos integrada en el pipeline de segmentación (cabeza densa con NMS por clase).
- Procesamiento previo integrado: `model.preprocessing.preprocess(rgb)` acepta un array HWC uint8 RGB.
- Ejecución vectorizada por lotes mediante `jax.vmap` (los modelos Meristax toman un ejemplo no batcheado).
- Carga directa en otra precisión o dispositivo con `dtype=` y `device=` al invocar `from_pretrained`.
- Verificación de integridad de pesos mediante SHA-256 durante la carga.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingüismo.

## Casos de uso

- Segmentación de instancias en pipelines de visión por computador: el modelo recibe una imagen RGB 640 × 640 y devuelve máscaras por instancia con detección asociada, adecuado para conteo y análisis de escenas.
- Integración en servicios JAX existentes: al estar convertido a JAX/Equinox y cargarse con `meristax.from_pretrained`, se puede desplegar en infraestructura JAX/TPU o GPU sin incorporar PyTorch al stack.
- Procesamiento por lotes de imágenes: el uso de `jax.vmap` permite vectorizar la inferencia sobre lotes sin cambiar el modelo, útil en tareas de anotación masiva.
- Investigación y comparación de conversiones: los registros de validación incluidos (replay en doble precisión y diferencias en float32 frente a PyTorch) sirven para estudiar la fidelidad numérica de conversiones entre frameworks.
- Prototipado de aplicaciones de análisis de imágenes (segmentación de objetos en escenas controladas) con un modelo de pesos abiertos y licencia Apache 2.0.
- Reentrenamiento o ajuste fino: al preservar las ramas auxiliares entrenables y las estadísticas de batch sin fusionar, el checkpoint es una base razonable para fine-tuning en JAX/Equinox.
- Evaluación de robustez de detección/segmentación en entornos de investigación, dado el tamaño xl del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la fidelidad numérica de la conversión frente a la implementación de PyTorch: error absoluto máximo de 0,03 y error absoluto medio de 0,000151.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,7 M de parámetros y pesos de 231,1 MB, el uso de memoria es moderado pero depende del tamaño de lote y de las activaciones de la cabeza de segmentación a 640 × 640.
- GPU recomendadas: no disponible; al ser un modelo JAX/Equinox, puede ejecutarse en aceleradores compatibles con JAX (GPU NVIDIA con CUDA, TPU) o en CPU.
- Cabeza en GPU de consumo: previsiblemente sí por el tamaño reducido de los pesos, aunque no se documenta una lista de GPUs concretas (no disponible).
- Opciones de despliegue: biblioteca Meristax (JAX/Equinox); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica, es un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-xl-seg | 57.733.743 | imagen 3 × 640 × 640 | Apache 2.0 | Hugging Face (Meristax, JAX/Equinox) |
| LibreYOLO/LibreYOLO26xl-seg | no disponible | imagen 3 × 640 × 640 | Apache 2.0 | Hugging Face (checkpoint PyTorch upstream) |
| Otras variantes LibreYOLO26 (detección, pose, DOTA, clasificación) | no disponible | no disponible | Apache 2.0 | Hugging Face / repositorio LibreYOLO |

La comparación más directa es con el modelo upstream `LibreYOLO/LibreYOLO26xl-seg`, del que esta ficha es una conversión de framework; no se dispone en la información proporcionada de métricas comparativas de calidad entre ambos más allá de las diferencias numéricas de conversión.

## Limitaciones y advertencias

- Es una conversión independiente, no un lanzamiento oficial de LibreYOLO; no implica aval de los autores upstream.
- La licencia Apache 2.0 se hereda del proyecto LibreYOLO26 y sus términos pueden cambiar upstream; conviene comprobar la versión vigente antes de uso comercial. El repositorio incluye `LICENSE` y `NOTICE` con la atribución requerida.
- La entrada está fijada a 3 × 640 × 640 RGB letterboxed en [0, 1]; no se documenta soporte para otras resoluciones o modalidades.
- No hay datos publicados de sesgos, tasas de error, benchmarks de precisión (mAP) ni comportamiento en dominios fuera de los datos de entrenamiento.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos/negativos propios de un detector-segmentador; no se cuantifica.
- El modelo procesa un ejemplo no batcheado; el batching requiere `jax.vmap`, lo que condiciona la implementación en producción.
- La biblioteca Meristax no tiene todavía tracción visible (0 descargas y 0 likes en el Hub), por lo que el soporte comunitario y la evolución de la API no están garantizados.
- No dispone de capacidades de texto, tool calling ni agentes; no debe emplearse fuera de tareas de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-xl-seg
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Biblioteca Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
