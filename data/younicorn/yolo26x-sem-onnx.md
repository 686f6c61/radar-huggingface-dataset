# Younicorn/yolo26x-sem-ONNX

## Resumen

Younicorn/yolo26x-sem-ONNX es un repositorio de grafos ONNX derivados del modelo Ultralytics yolo26x-sem, una variante de segmentación de YOLO (YOLO26x-sem) orientada a tareas de visión por computador con máscaras de segmentación. El autor, Younicorn, publica el modelo en formato ONNX con pesos externos (`*.onnx_data`) para que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender del framework original de Ultralytics.

El repositorio distribuye dos precisiones: `fp16` (75 MB) y `fp32` (150 MB, referencia), con métricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. La relevancia actual radica en la portabilidad: al exportar a ONNX con pesos externos, el modelo se puede desplegar en entornos de producción heterogéneos (GPU, CPU, WebGPU, WASM) sin necesidad de PyTorch.

El modelo está publicado bajo licencia AGPL-3.0, heredada del artefacto original de Ultralytics, lo que condiciona su uso comercial. El tamaño del repositorio es de 0,3 GB y cuenta con 46 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x-sem (variante de segmentación de Ultralytics YOLO), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26x-sem.pt`, un checkpoint de la familia YOLO26 de Ultralytics en su variante `x` (la de mayor capacidad) y con tarea de segmentación (`sem`). La arquitectura corresponde a una red neuronal convolucional de detección y segmentación de un solo estadio, típica de la familia YOLO, que produce simultáneamente cajas delimitadoras y máscaras de segmentación por instancia. Al tratarse de una exportación a ONNX, el grafo resultante es equivalente funcionalmente al checkpoint original, con los pesos almacenados en ficheros `*.onnx_data` adyacentes al grafo `.onnx`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión). Tampoco se documentan innovaciones técnicas específicas más allá de la exportación a ONNX y la publicación de dos precisiones (`fp16` y `fp32`). El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que el grafo `fp32` se publica como referencia a partir del cual se construyen las demás precisiones.

## Capacidades

- Segmentación de imágenes: el modelo produce máscaras de segmentación por instancia, además de las detecciones habituales de la familia YOLO.
- Detección de objetos: capacidad implícita de la arquitectura YOLO26x, aunque la model card no detalla métricas de detección.
- Ejecución multiplataforma: los grafos ONNX son cargables por cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js), incluyendo GPU, CPU, WebGPU y WASM.
- Precisión configurable: dos variantes (`fp16` y `fp32`) con fidelidad medida frente al grafo `fp32` de referencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de visión.

## Casos de uso

- Segmentación de objetos en pipelines de visión industrial: el modelo puede integrarse en cadenas de inspección donde se necesite segmentar piezas o defectos por instancia, aprovechando la variante `fp16` (75 MB) para reducir huella de memoria en GPUs de gama media como la RTX 4070 Ti.
- Despliegue en navegador con WebGPU o WASM: al publicarse grafos ONNX, el modelo puede ejecutarse en el cliente mediante transformers.js u ONNX Runtime Web, útil para aplicaciones de segmentación interactiva sin backend.
- Procesamiento en CPU para entornos sin GPU: la model card indica que `fp16` y `fp32` corren en CPU, lo que permite desplegar segmentación en servidores sin acelerador, a costa de menor throughput.
- Integración en aplicaciones C++ o C#: cualquier programa que use ONNX Runtime puede cargar los grafos directamente, lo que facilita su inclusión en software de escritorio o sistemas embebidos con bindings de ONNX Runtime.
- Prototipado rápido de segmentación: al estar el grafo `fp32` publicado como referencia y el `fp16` como variante optimizada, un equipo puede comparar fidelidad y velocidad (99,93 % de fidelidad para `fp16` frente a `fp32`) antes de elegir la precisión de producción.
- Evaluación comparativa de exportaciones ONNX: el repositorio sirve como referencia para medir el impacto de la cuantización a `fp16` en un modelo YOLO26x-sem, con métricas de velocidad (46,5 imágenes/s en `fp16` frente a 38,0 imágenes/s en `fp32` en GPU) y memoria (543 MB frente a 757 MB).

## Benchmarks y rendimiento

La model card proporciona métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de visión.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 75 MB | GPU, CPU, WebGPU, WASM | Fidelidad coco-sem: 99,93 % | 46,5 imágenes/s (GPU) | 543 MB |
| `fp32` | 150 MB | GPU, CPU, WebGPU, WASM | Referencia (fidelidad a float32) | 38,0 imágenes/s (GPU) | 757 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico). La memoria indicada corresponde al proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: 543 MB para `fp16` y 757 MB para `fp32` en carga ligera según las mediciones del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); por el tamaño reducido de los grafos, caben en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, con amplio margen (543-757 MB de memoria de proceso).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Latencia y throughput: 46,5 imágenes/s en `fp16` y 38,0 imágenes/s en `fp32` en GPU (RTX 4070 Ti); no se reportan cifras de latencia ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio repositorio publica dos variantes del mismo modelo (`fp16` y `fp32`) que permiten comparar precisión, velocidad y memoria:

| Variante | Tamano | Velocidad (GPU) | Memoria | Fidelidad |
|---|---|---|---|---|
| `fp16` | 75 MB | 46,5 imágenes/s | 543 MB | 99,93 % |
| `fp32` | 150 MB | 38,0 imágenes/s | 757 MB | Referencia |

No se han publicado comparativas frente a otros modelos YOLO o de segmentación en la información disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: heredada del artefacto original de Ultralytics, impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de software derivado; es necesario revisar el cumplimiento antes de integrarlo en productos propietarios.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o segmentaciones imprecisas propios de cualquier detector/segmentador; no se documentan métricas de precisión/recall (mAP) en la model card.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se documentan limitaciones específicas de resolución de entrada ni de dominios de imagen.
- Dependencia de pesos externos: los grafos requieren los ficheros `*.onnx_data` adyacentes; un empaquetado incorrecto impide la carga.
- Memoria dependiente del runtime: las cifras de memoria corresponden a carga ligera; el pool de memoria por defecto de ONNX Runtime o batches mayores incrementan el consumo.
- Sin métricas de calidad absoluta: la fidelidad del 99,93 % es frente al grafo `fp32`, no frente a ground truth; no se publican mAP ni métricas de segmentación.
- Modelo de visión sin capacidades de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-sem.pt
