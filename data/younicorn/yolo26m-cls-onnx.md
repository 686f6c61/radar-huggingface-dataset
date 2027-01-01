# Younicorn/yolo26m-cls-ONNX

## Resumen

Younicorn/yolo26m-cls-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de clasificación de imágenes yolo26m-cls de la familia Ultralytics YOLO. Lo publica el usuario Younicorn bajo licencia AGPL-3.0 y su propósito es ofrecer los pesos listos para inferencia en cualquier runtime compatible con ONNX (Python, C++, C#, JavaScript en navegador mediante onnxruntime-web), evitando la dependencia del framework original.

El repositorio incluye dos precisiones: fp32 (47 MB, referencia) y fp16 (23 MB), ambas con pesos externos en ficheros `*.onnx_data`. Según la model card, el grafo fp16 mantiene una fidelidad del 100 % respecto al fp32 en coco-cls y ofrece un rendimiento de 120,2 imágenes/s en GPU frente a 112,2 imágenes/s del fp32, medido en una RTX 4070 Ti.

Es relevante porque simplifica el despliegue de un clasificador de imágenes en entornos de producción y en navegador con WebGPU o WASM, sin convertir manualmente el modelo ni gestionar dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imágenes (familia YOLO, variante cls) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (clasificación de imágenes, no hay idioma asociado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, `yolo26m-cls.pt`, pertenece a la familia YOLO de Ultralytics en su tarea de clasificación de imágenes, con el sufijo `m` que indica el tamaño medio de la gama. El repositorio no documenta el número de parámetros ni el número de capas; la model card solo indica que parte del checkpoint oficial de Ultralytics y que se exporta a ONNX.

No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o épocas (no procede en clasificación de imágenes), ni sobre técnicas de ajuste como RLHF o DPO, que no son aplicables a este tipo de modelo. La innovación destacable del repositorio publicado es la exportación a ONNX en dos precisiones y la publicación de pesos externos para que cualquier runtime ONNX cargue los grafos directamente, incluyendo WebGPU en navegador con onnxruntime-web 1.30 o superior.

## Capacidades

- Clasificación de imágenes en modelos de la familia YOLO (clasificación de una imagen completa, no detección de objetos).
- Inferencia en CPU, GPU CUDA, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador mediante onnxruntime-web (importando `onnxruntime-web/webgpu` para WebGPU).
- Soporte multilingüe: no aplica, es un modelo de visión.
- Tool calling, agentes y razonamiento multi-paso: no disponible, no son capacidades de este modelo.
- Modo thinking, visión, audio: no disponible; únicamente clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en aplicaciones web sin backend: cargando el grafo ONNX con onnxruntime-web y WebGPU o WASM, se puede clasificar imágenes directamente en el navegador a 120 imágenes/s en GPU según la model card, útil para filtros o etiquetado rápido en cliente.
- Servicios de inferencia en producción con ONNX Runtime: al no depender de PyTorch, se integra en pipelines en Python, C++ o C# y se despliega con menor huella de memoria (303 MB en fp16 frente a 423 MB en fp32).
- Etiquetado automático de datasets: el modelo clasifica lotes de imágenes para preetiquetar conjuntos de datos antes de una revisión humana, reduciendo el trabajo manual.
- Sistemas de moderación de contenido visual: clasificación rápida en CPU o GPU para filtrar imágenes entrantes en aplicaciones con requisitos de baja latencia.
- Procesamiento en dispositivos con recursos limitados: la precisión fp16 (23 MB) y el soporte WASM permiten ejecutar clasificación en equipos sin GPU dedicada.
- Integración en aplicaciones de escritorio multiplataforma: el formato ONNX y la disponibilidad de bindings para C++ y C# facilitan su uso en clientes de escritorio con ONNX Runtime.

## Benchmarks y rendimiento

| Precision | Tamaño | Calidad | Fidelidad a fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp32 | 47 MB | referencia | 1.000 | 112,2 imágenes/s | 423 MB |
| fp16 | 23 MB | coco-cls, fidelidad 100,00 % | 1.000 | 120,2 imágenes/s | 303 MB |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. No se han publicado resultados de benchmarks en la informacion disponible más allá de estas métricas internas del repositorio.

## Requisitos de hardware

- VRAM y memoria del proceso: 423 MB en fp32 y 303 MB en fp16 en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor midió en una RTX 4070 Ti de 12 GB.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo reciente y también en CPU (WASM y ONNX Runtime).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM en navegador.
- Latencia y throughput: 112,2 imágenes/s (fp32) y 120,2 imágenes/s (fp16) en GPU RTX 4070 Ti según la model card; no se especifican cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/yolo26m-cls-ONNX | no disponible | no aplica | AGPL-3.0 | ONNX (fp32, fp16) |
| yolo26m-cls.pt (Ultralytics) | no disponible | no aplica | AGPL-3.0 | Checkpoint PyTorch |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma serie o de modelos de clasificación con datos de rendimiento que permitan una comparación más amplia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso en red y a la distribución de obras derivadas; hay que revisar su compatibilidad con el caso de uso comercial.
- Al ser un modelo de clasificación de la familia YOLO, sus clases y su dominio dependen del checkpoint original de Ultralytics; no se documentan las clases soportadas en la model card.
- La fidelidad se ha medido solo respecto al grafo fp32 en coco-cls; no hay evaluación de precisión absoluta (top-1, top-5) en la información disponible.
- Riesgo de errores de clasificación en dominios fuera de la distribución de entrenamiento del checkpoint original; no hay datos sobre sesgos del modelo.
- Para WebGPU en navegador es obligatorio usar onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`; la importación clásica de `onnxruntime-web` puede producir salidas erróneas con algunos grafos fp16.
- El grafo ONNX requiere los ficheros de pesos externos `*.onnx_data` junto al `.onnx`; hay que distribuir ambos.
- El rendimiento medido corresponde a una RTX 4070 Ti y un i7-8700K; en otro hardware las cifras pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-cls.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
