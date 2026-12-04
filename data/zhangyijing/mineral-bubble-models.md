# zhangyijing/mineral-bubble-models

## Resumen

`zhangyijing/mineral-bubble-models` es un paquete de pesos de inferencia para segmentación de instancias de espuma de flotación (froth flotation), publicado por el usuario zhangyijing en Hugging Face. No es un modelo generativo de lenguaje, sino una colección de checkpoints y utilidades de visión por computador orientadas a un problema industrial concreto: separar y contar burbujas individuales en imágenes de espuma mineral. El repositorio agrupa varias familias de métodos (SAM ViT-B con adaptadores LoRA, YOLOv8 de detección y segmentación, QueryInst-500 y un baseline clásico de watershed) junto con controles congelados de SAM, EdgeSAM, MobileSAM y FastSAM-x.

El paquete está pensado para reproducir los experimentos públicos descritos en la model card: semillas de entrenamiento agrupadas 0, 1 y 2, controles de adaptación con semilla 0 y un experimento de sensibilidad con bloqueo por índice. Los pesos de transferencia industrial y las imágenes asociadas no forman parte de esta release. El tamaño del repositorio es de 2,6 GB y la librería declarada es PyTorch, con pipeline `mask-generation`.

La relevancia es acotada pero específica: cubre un nicho de visión industrial (análisis de espuma en celdas de flotación) donde los datasets públicos son escasos y donde la combinación de un detector YOLOv8n con SAM ViT-B y un adaptador LoRA permite obtener máscaras de instancia a tamaño nativo en formato COCO RLE. No hay información sobre parámetros totales, contexto ni idiomas porque no aplica: es un modelo de segmentación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado: YOLOv8n/YOLOv8s (deteccion), SAM ViT-B (segmentacion) con adaptador LoRA, QueryInst-500, watershed clasico |
| Parametros totales | no disponible (no se declaran recuentos agregados; depende del metodo: YOLOv8n, YOLOv8s, SAM ViT-B, QueryInst-500) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, ejemplos a 640 x 480) |
| Tipos de cuantizacion | no disponible (el runner portable usa FP32; existe `packed_gpu.py` con precision mixta y empaquetado de bits para GPU) |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | no disponible como licencia unica del repo; componentes: SAM Apache-2.0, pesos derivados de YOLO y aplicacion combinada AGPL-3.0, QueryInst sobre MMDetection |
| Formato de pesos | safetensors (YOLO y QueryInst), checkpoints originales de SAM/EdgeSAM/MobileSAM/FastSAM, JSON de arquitectura YOLO |

## Arquitectura y entrenamiento

El paquete no es un unico modelo, sino un conjunto de metodos de segmentacion de instancias evaluados sobre el mismo problema. El metodo principal, "Detector-guided SAM-LoRA" (`yp-single` / `yp-multi`), combina un detector YOLOv8n que propone cajas o puntos con SAM ViT-B, al que se le ha insertado un adaptador LoRA entrenado especificamente para espuma de flotacion. La variante "Automatic SAM-LoRA" (`amg32`, `amg64`) usa el mismo SAM y adaptador sin detector, generando mascaras de forma automatica. Se incluyen ademas controles con SAM congelado (`frozen-amg32`, `frozen-single`, `frozen-multi`), segmentacion YOLOv8n y YOLOv8s, un baseline topografico de watershed sin pesos y QueryInst-500 con semillas 0, 1 y 2 (epocas seleccionadas por validacion 34, 26 y 30 respectivamente).

Los pesos se publican para tres semillas de entrenamiento agrupadas (0, 1 y 2), lo que permite evaluar varianza entre ejecuciones. El adaptador LoRA se distribuye como `sam_lora.safetensors` junto al detector `yolov8n.safetensors` por semilla. El repositorio incluye tambien pesos de ablaciones (`weights/ablations/*`) y del analisis de sensibilidad con bloqueo por indice (`weights/index_blocked/*`). No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de aumento o regularizacion mas alla de lo implicito en los frameworks (Ultralytics para YOLO, MMDetection para QueryInst). La model card indica que los pesos contienen tensores, no objetos de entrenamiento, estados de optimizador ni rutas dependientes de la maquina.

## Capacidades

- Segmentacion de instancias de burbujas en imagenes de espuma de flotacion, con salida en mascaras COCO RLE a tamano nativo (`image_id=1`).
- Deteccion de objetos (YOLOv8n/YOLOv8s) como paso previo o como baseline independiente.
- Segmentacion guiada por detector (cajas/puntos) o automatica (AMG con 32 o 64 puntos por lado).
- Generacion de mascaras con puntuaciones de confianza en los modos aprendidos; watershed no produce scores.
- Ejecucion en CPU (FP32) y en GPU (`--device cuda`), con una ruta GPU empaquetada (`packed_gpu.py`) que requiere CUDA, NVRTC y CuPy.
- Soporte para multiples semillas de entrenamiento (0, 1, 2) y modos de control con backbone congelado.
- Verificacion de integridad SHA-256 del checkpoint SAM ViT-B descargado, con opcion de checkpoint local via `SAM_CHECKPOINT`.
- Baselines de referencia con EdgeSAM, MobileSAM y FastSAM-x usando sus checkpoints originales sin entrenamiento especifico de espuma.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multilingues: es un modelo de vision especializado.

## Casos de uso

- Monitorizacion en linea de celdas de flotacion: el metodo `yp-single` o `yp-multi` permite segmentar burbujas en imagenes capturadas por camaras industriales y derivar distribuciones de tamano de burbuja, un indicador operativo clasico en plantas de procesamiento de minerales.
- Control de calidad de espuma en laboratorio: con `amg32` o `amg64` se pueden generar mascaras automaticas sobre lotes de imagenes sin necesidad de detector, util para experimentos donde no hay anotaciones de cajas.
- Comparacion de metodos de segmentacion en publicaciones: el paquete incluye YOLOv8, SAM-LoRA, QueryInst-500, watershed y referencias congeladas, lo que facilita reproducir una tabla comparativa completa sobre el mismo dataset.
- Analisis de robustez entre semillas: los pesos para semillas 0, 1 y 2 permiten estimar la varianza del rendimiento de segmentacion sin reentrenar.
- Investigacion en adaptacion eficiente de SAM: el adaptador LoRA sobre SAM ViT-B sirve como caso de estudio de fine-tuning parametro-eficiente en dominios industriales con pocos datos.
- Integracion en pipelines de Python nativo: `infer.py` produce JSON con mascaras RLE directamente consumibles por pycocotools, lo que permite encadenar la salida con herramientas de analisis morfologico o conteo.
- Despliegue en el Space interactivo: la aplicacion web permite probar la segmentacion sobre las 16 imagenes revisadas del dataset sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que el runner portable en FP32 no refleja el benchmark de GPU con precision mixta y empaquetado de bits del estudio, y que `packed_gpu.py` es la ruta multi-salida para GPU a 640 x 480, pero no se incluyen cifras de mIoU, AP, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, SAM ViT-B en FP32 ronda los 375 M de parametros y requiere varios GB de VRAM para inferencia a resoluciones tipicas; YOLOv8n es muy ligero (del orden de 3 M de parametros). La cifra exacta para este ensamblado no se declara.
- GPU recomendadas: no se especifican en la informacion disponible. La model card solo indica `--device cuda` y que `packed_gpu.py` requiere CUDA, NVRTC y CuPy compatible.
- Cabe en GPU de consumo: probablemente si para los modos YOLO y para SAM ViT-B en FP16, pero no se confirma con datos del autor.
- Opciones de despliegue: inferencia nativa en Python (`infer.py`, `references.py`, `queryinst.py`, `packed_gpu.py`), con PyTorch 2.4+ y Python 3.10+. QueryInst requiere un entorno separado con MMDetection 3.x, MMCV, MMEngine, safetensors y pycocotools. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles. La model card advierte que el tiempo del runner FP32 no equivale al benchmark GPU del estudio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhangyijing/mineral-bubble-models` (SAM-LoRA) | Segmentacion de instancias especializada | no disponible (SAM ViT-B + LoRA + YOLOv8n) | no aplica | Mixta: Apache-2.0 (SAM), AGPL-3.0 (YOLO y app) | Hugging Face, repo 2,6 GB |
| SAM ViT-B (Meta) | Segmentacion promptable general | ~375 M (backbone ViT-B) | no aplica | Apache-2.0 | Publico, checkpoint oficial |
| MobileSAM | Segmentacion promptable ligera | ~10 M (TinyViT) | no aplica | Apache-2.0 | Publico |
| FastSAM-x | Segmentacion todo-en-uno basada en YOLO | no disponible | no aplica | AGPL-3.0 (Ultralytics) | Publico |

La comparacion es estructural: el paquete reutiliza SAM ViT-B y YOLOv8 como componentes y anade un adaptador LoRA especifico de espuma. No se dispone de cifras de rendimiento comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado para espuma de flotacion mineral; no se espera un rendimiento correcto en imagenes genericas.
- Los pesos de transferencia industrial y las imagenes asociadas no forman parte de esta release, por lo que la validacion en el dominio objetivo del autor no es reproducible con este paquete.
- La licencia del repositorio no esta declarada como unica; los componentes tienen licencias distintas (Apache-2.0 para SAM, AGPL-3.0 para pesos derivados de YOLO y la aplicacion combinada). El uso comercial debe revisarse componente a componente; AGPL-3.0 impone obligaciones de distribucion del codigo fuente.
- QueryInst requiere un entorno MMDetection separado y sus operadores compilados no se incluyen.
- El runner portable usa FP32 y no reproduce el benchmark GPU del estudio; las cifras de latencia que se obtengan con el no son comparables a las del paper.
- Riesgo de falsos positivos y negativos en burbujas solapadas o de bajo contraste; no se documentan metricas de error en la model card.
- No hay informacion sobre sesgos del dataset (procedencia mineral, condiciones de iluminacion, tipo de camara), lo que limita la generalizacion a otras plantas.
- La verificacion SHA-256 del checkpoint SAM y de las referencias es obligatoria; un checkpoint alterado provoca fallo de carga.
- El modo watershed no produce puntuaciones de confianza, lo que dificulta el filtrado por umbral en produccion.
- No se declaran requisitos minimos de VRAM ni GPUs validadas, lo que complica el dimensionamiento de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangyijing/mineral-bubble-models
- Dataset: https://huggingface.co/datasets/zhangyijing/mineral-bubble-segmentation
- Space interactivo: https://huggingface.co/spaces/zhangyijing/mineral-bubble-segmentation
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Checkpoints SAM: https://github.com/facebookresearch/segment-anything#model-checkpoints
- Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- MMDetection: https://github.com/open-mmlab/mmdetection
- Documentacion MMDetection: https://mmdetection.readthedocs.io/en/latest/get_started.html
- EdgeSAM: https://github.com/chongzhou96/EdgeSAM
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- FastSAM: https://github.com/CASIA-LMC-Lab/FastSAM
