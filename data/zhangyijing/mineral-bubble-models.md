# zhangyijing/mineral-bubble-models

## Resumen

`zhangyijing/mineral-bubble-models` es un conjunto de pesos de inferencia para segmentación de instancias de espuma de flotación (froth) en procesos de concentración de minerales. Lo publica el usuario de Hugging Face `zhangyijing` y agrupa los resultados de los experimentos públicos del estudio: semillas de entrenamiento agrupadas 0, 1 y 2, controles de adaptación con semilla 0 y un experimento de sensibilidad con bloques de índice. Los pesos de transferencia industrial y las imágenes asociadas no forman parte de esta release.

El repositorio no contiene un único modelo, sino varios métodos comparados bajo un mismo pipeline (`mask-generation`): detección guiada con SAM-LoRA (YOLOv8n + SAM ViT-B + adaptador LoRA), SAM-LoRA automático (`amg32`, `amg64`), controles con SAM congelado, segmentación con YOLOv8n/YOLOv8s, watershed topográfico sin pesos, QueryInst-500 y referencias congeladas de EdgeSAM, MobileSAM y FastSAM-x. El tamaño del repositorio es de 2,6 GB y la librería declarada es PyTorch.

Su relevancia es acotada pero específica: cubre una tarea de visión por computador de nicho industrial (segmentación de burbujas en espuma de flotación) con código de inferencia reproducible, múltiples semillas y líneas base, lo que facilita la comparación metodológica. No es un modelo de propósito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: YOLOv8n/YOLOv8s (detección/segmentación), SAM ViT-B con adaptador LoRA, QueryInst-500 (MMDetection), watershed topográfico; referencias EdgeSAM, MobileSAM y FastSAM-x |
| Parametros totales | No disponible (no se indica el recuento por componente; SAM ViT-B es el backbone común) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entradas de imagen, p. ej. 640 x 480) |
| Tipos de cuantizacion | No disponible; el runner portable usa FP32 y existe una ruta GPU empaquetada (`packed_gpu.py`) con precisión mixta y bit-packing |
| Idiomas soportados | No aplica / no disponible (tarea de visión) |
| Licencia | No disponible en metadatos de HF; la model card indica Apache-2.0 para SAM y AGPL-3.0 para los pesos derivados de YOLO y la aplicación combinada (textos en `licenses/`) |
| Formato de pesos | safetensors (YOLO, adaptadores LoRA, QueryInst); checkpoints originales `.pth`/`.pt` para referencias SAM, EdgeSAM, MobileSAM y FastSAM-x |

## Arquitectura y entrenamiento

El repositorio combina varias arquitecturas de segmentación de instancias. La propuesta principal es un pipeline detector-guiado: YOLOv8n localiza las burbujas y SAM ViT-B, adaptado con LoRA, refina las máscaras a partir de las indicaciones del detector. Existe además una variante automática de SAM-LoRA sin detector (`amg32`, `amg64`) y controles con SAM ViT-B congelado. Como líneas base se incluyen YOLOv8n y YOLOv8s de segmentación, QueryInst-500 sobre MMDetection (épocas seleccionadas por validación 34, 26 y 30 para las semillas 0, 1 y 2), un watershed topográfico con ajustes fijos seleccionados en validación y referencias congeladas de EdgeSAM, MobileSAM y FastSAM-x sin entrenamiento específico sobre espuma.

El entrenamiento se organiza en semillas agrupadas 0, 1 y 2, controles de adaptación con semilla 0 y un experimento de sensibilidad con bloques de índice. Los archivos de modelo contienen únicamente tensores, sin estados de optimizador ni rutas dependientes de la máquina. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF/DPO (no aplica a un modelo de visión). El dataset asociado es `zhangyijing/mineral-bubble-segmentation`, con un subconjunto revisado de 16 imágenes e instrucciones para solicitar el conjunto completo.

## Capacidades

- Segmentación de instancias de burbujas de espuma de flotación sobre imágenes.
- Generación de máscaras en formato COCO RLE a tamaño nativo (`image_id=1`), con puntuaciones de confianza en los métodos aprendidos (watershed no produce puntuaciones).
- Detección guiada con indicaciones (YOLOv8n + SAM-LoRA) y segmentación automática sin detector (`amg32`, `amg64`).
- Modos con SAM congelado (`frozen-amg32`, `frozen-single`, `frozen-multi`) como controles.
- Segmentación con YOLOv8n y YOLOv8s con JSON de arquitectura y safetensors.
- Línea base QueryInst-500 mediante MMDetection (exporta máscaras no vacías con puntuación >= 0,01).
- Referencias congeladas con EdgeSAM, MobileSAM y FastSAM-x para comparación.
- Inferencia en CPU (`--device cpu`) y en GPU (`--device cuda`); ruta GPU empaquetada para entradas de 640 x 480 con CUDA, NVRTC y CuPy.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Monitorización de espuma en celdas de flotación: el pipeline detector-guiado (YOLOv8n + SAM-LoRA) segmenta burbujas individuales en imágenes de proceso para estimar tamaño y distribución, lo que permite ajustar dosificación de reactivos y caudal de aire.
- Control de calidad en planta piloto: la variante automática `amg32`/`amg64` genera máscaras sin necesidad de detector, útil cuando no hay anotaciones previas y se quiere un recuento aproximado de burbujas.
- Comparación metodológica en investigación: el repositorio incluye semillas 0, 1 y 2, controles con SAM congelado y líneas base (YOLO, QueryInst, watershed, EdgeSAM, MobileSAM, FastSAM-x), lo que permite reproducir experimentos de ablación y sensibilidad con bloques de índice.
- Integración en pipelines de visión industrial: los pesos en safetensors y el runner `infer.py` con salida JSON (COCO RLE) facilitan el enganche a sistemas de adquisición de imágenes que ya trabajan en ese formato.
- Análisis offline en CPU: el modo `--device cpu` permite procesar lotes de imágenes en equipos sin GPU, a costa de mayor latencia que la ruta GPU empaquetada.
- Docencia y prototipado: el Space interactivo y el subconjunto de 16 imágenes revisadas sirven para demostrar segmentación de instancias con SAM y LoRA sobre un dominio real.
- Evaluación de modelos de segmentación de propósito general en un dominio de textura densa: las referencias congeladas de EdgeSAM, MobileSAM y FastSAM-x permiten medir cuánto aporta el ajuste específico frente a checkpoints genéricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 2,6 GB; SAM ViT-B con adaptador LoRA y YOLOv8n son los componentes principales. La ruta GPU empaquetada (`packed_gpu.py`) está pensada para entradas de 640 x 480 y requiere CUDA, NVRTC y CuPy.
- GPU recomendadas: no se indican modelos concretos. La model card menciona `--device cuda` para inferencia en GPU y `--device cpu` para CPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de los componentes (SAM ViT-B + YOLOv8n) sugiere que es viable en GPUs de consumo con VRAM suficiente, pero no se aporta dato verificado.
- Opciones de despliegue: runner Python nativo (`models/infer.py`), ruta GPU empaquetada (`packed_gpu.py`), script de QueryInst sobre MMDetection 3.x, script de referencias (`references.py`) y Space interactivo en Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles. La model card advierte que el tiempo del runner portable en FP32 no equivale al benchmark GPU con precisión mixta y bit-packing del estudio.
- Entorno probado: Python 3.10+, PyTorch 2.4+ para el runner; QueryInst verificado con Python 3.10, PyTorch 2.0.0, torchvision 0.15.1, MMDetection 3.3.0, MMCV 2.1.0 y MMEngine 0.10.7; MobileSAM con `timm==0.4.12`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `zhangyijing/mineral-bubble-models` | Conjunto de segmentadores para espuma de flotación | No disponible | No aplica | No disponible | No disponible en HF; Apache-2.0 (SAM) y AGPL-3.0 (YOLO y app combinada) | Hugging Face, 0 descargas, 0 likes |
| SAM ViT-B (Meta) | Segmentación de propósito general | No disponible en la ficha | No aplica | No disponible | Apache-2.0 | Checkpoint público |
| EdgeSAM / MobileSAM / FastSAM-x | Segmentadores ligeros de propósito general | No disponible en la ficha | No aplica | No disponible | Según proyecto upstream | Checkpoints públicos |
| YOLOv8n / YOLOv8s (Ultralytics) | Detección/segmentación | No disponible en la ficha | No aplica | No disponible | AGPL-3.0 | Público |

La comparación cuantitativa no está disponible: la información proporcionada no incluye métricas (mAP, IoU, Dice) de ninguno de los métodos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado sobre un dominio muy específico (espuma de flotación), su generalización fuera de ese dominio no está documentada.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos/negativos en la segmentación; watershed no produce puntuaciones de confianza.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); las entradas son imágenes, con ejemplos a 640 x 480.
- Restricciones de licencia: la licencia del repositorio no está declarada en los metadatos de HF. La model card indica Apache-2.0 para SAM y AGPL-3.0 para los pesos derivados de YOLO y la aplicación combinada; AGPL-3.0 impone obligaciones de copyleft que deben revisarse antes de uso comercial.
- Los pesos de transferencia industrial y las imágenes industriales no forman parte de la release; solo se publican los experimentos públicos.
- El runner portable en FP32 no reproduce el benchmark GPU con precisión mixta y bit-packing; las cifras de latencia no son intercambiables.
- La ruta GPU empaquetada exige CUDA, NVRTC y CuPy compatibles; QueryInst y EdgeSAM requieren entornos separados con MMDetection 3.x y operadores MMCV compilados.
- Los modos SAM descargan el backbone SAM ViT-B en el primer uso y verifican su SHA-256; para uso offline hay que fijar `SAM_CHECKPOINT`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/zhangyijing/mineral-bubble-models
- Dataset: https://huggingface.co/datasets/zhangyijing/mineral-bubble-segmentation
- Space interactivo: https://huggingface.co/spaces/zhangyijing/mineral-bubble-segmentation
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Ultralytics: https://github.com/ultralytics/ultralytics
- MMDetection: https://github.com/open-mmlab/mmdetection
- MMDetection v3.3.0: https://github.com/open-mmlab/mmdetection/tree/v3.3.0
- EdgeSAM: https://github.com/chongzhou96/EdgeSAM
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- FastSAM: https://github.com/CASIA-LMC-Lab/FastSAM
