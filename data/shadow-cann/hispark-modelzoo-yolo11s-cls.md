# shadow-cann/hispark-modelzoo-yolo11s-cls

## Resumen

YOLO11s-cls es la variante de clasificación de imágenes del modelo YOLO11 de Ultralytics, en su tamaño "small", adaptada por el ecosistema HiSpark (HiSilicon) para su despliegue en aceleradores NPU. Clasifica imágenes de entrada de 224x224 en 1.000 categorías de ImageNet con pesos preentrenados oficiales y está pensada para la evaluación de métricas Top-1 y Top-5.

En este repositorio, mantenido por el usuario shadow-cann, el modelo se distribuye como artefacto compilado en formato `.om` (formato nativo de los aceleradores Ascend/HiSilicon) con cuantización A8W8, orientado al chip Hi3516CV610 y al sistema OpenHarmony. El modelo original es ligero, con 6,715 millones de parámetros y 1,632 GFLOPs de coste computacional, lo que lo hace apto para inferencia en dispositivos de borde de baja potencia.

Su relevancia ahora es la integración del modelo en el modelzoo de HiSpark para plataformas NPU, lo que permite ejecutar visión por computador sin necesidad de GPU dedicada. No obstante, el propio autor indica que el uso es solo para aprendizaje y evaluación; cualquier integración en producto requiere licencia comercial del autor original (Ultralytics).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 small, variante de clasificación (CNN) |
| Parametros totales | 6,715 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | A8W8 (pesos y activaciones en 8 bits) |
| Idiomas soportados | zh (según metadatos); el modelo es de visión, no de texto |
| Licencia | no disponible en el repo; el upstream (Ultralytics) es AGPL-3.0 y el autor indicaria que el uso comercial requiere licencia |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon / SVP nnn) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificación de la familia YOLO11 de Ultralytics, con arquitectura de red convolucional (CNN) orientada a clasificación de imagen en lugar de detección. Se construye sobre pesos preentrenados oficiales de ImageNet: la entrada es una imagen de 224x224 y la salida es un vector de 1.000 puntuaciones de clase, típicamente evaluada con Top-1 y Top-5.

En este repositorio, el modelo se ofrece compilado y cuantizado a A8W8 (8 bits de pesos y activaciones) para el formato nativo `.om` de HiSilicon. No se documenta en la información disponible detalles sobre dataset de entrenamiento, número de tokens/imágenes, composición ni técnicas de ajuste como RLHF o DPO, dado que se trata de un modelo de visión y de un artefacto compilado de terceros.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (entrada 224x224).
- Salida de puntuaciones de clase, apta para evaluación Top-1 y Top-5.
- Ejecución en acelerador NPU HiSilicon (chip Hi3516CV610), en plataforma Linux.
- Modelo de visión, no soporta generación de texto, conversación ni razonamiento lingüístico.
- No se documenta tool calling, agentes, capacidades multilingües ni modos especiales como thinking.
- Pensado como muestra de referencia del modelzoo proporcionado por HiSpark.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo puede clasificar imágenes en 1.000 categorías directamente sobre el NPU Hi3516CV610, sin GPU, lo que resulta adecuado para aplicaciones embebidas con presupuesto energético restringido.
- Detección de contenido en cámaras IoT: clasificación rápida de fotogramas clave en cámaras conectadas para filtrar o etiquetar escenas por categoría de objeto.
- Filtrado de imágenes en aplicaciones móviles/embedded: clasificación previa de imágenes recibidas para enrutamiento o descarte antes de procesamiento más costoso.
- Evaluación y benchmarking de pipelines NPU: el repositorio sirve como muestra de referencia del modelzoo para validar la toolchain de compilación `.om` y cuantización A8W8 en Hi3516CV610.
- Prototipado de clasificación de productos o reciclaje: clasificación de objetos en flujos de inspección simple mediante cámaras de bajo coste.
- Alimentación de sistemas de anotación automática: clasificación preliminar de grandes colecciones de imágenes en un servidor de borde con NPU para generar etiquetas de clase gruesas antes de un etiquetado más fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Chip objetivo declarado: Hi3516CV610 (NPU HiSilicon, familia HiSpark).
- VRAM: no disponible; el modelo está orientado a NPU embebida con memoria compartida, no a GPU.
- GPU recomendadas: no aplica; el artefacto distribuido es `.om` compilado para NPU HiSilicon, no para GPU.
- Cabe en GPU consumer: no disponible (el artefacto no está compilado para GPU; el modelo PyTorch upstream de 6,7 M de parámetros podría ejecutarse en CPU/GPU, pero este repo no lo distribuye en ese formato).
- Opciones de despliegue: runtime SVP/nnn de HiSilicon en Linux/OpenHarmony; no se documentan vLLM, llama.cpp ni Ollama (no aplican a este artefacto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos comparativos con otras variantes del mismo tamaño (por ejemplo, YOLO11n-cls, YOLO11m-cls) ni con otros clasificadores embebidos en la información facilitada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para aprendizaje y evaluación; el uso comercial requiere contactar con el autor original para licencia.
- Licencia del repositorio: no disponible; el upstream de Ultralytics es AGPL-3.0, con implicaciones de copyleft para uso comercial o distribución.
- El artefacto está altamente específico al hardware Hi3516CV610 y al formato `.om`; no es portable a GPU o CPUs estándar sin reconversión.
- Cuantización A8W8 puede introducir pérdida de precisión frente a los pesos oficiales en punto flotante.
- Es un modelo exclusivamente de visión: no soporta texto, código, ni razonamiento lingüístico.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso o mantenimiento activo.
- La model card está en chino y contiene escasa documentación técnica sobre entrenamiento y evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo11s-cls
- Portal card (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lrhh1g14v000
- Repositorio upstream HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/samples_GPL/built-in/yolo11s-cls
- Licencia upstream Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Archivo del repositorio: `yolo11s_cls_610_svp_nnn_此文件仅供学习评估，商用需联系原作者购买授权.om` (modelo compilado A8W8)
