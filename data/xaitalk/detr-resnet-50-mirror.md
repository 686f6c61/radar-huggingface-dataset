# xaitalk/detr-resnet-50-mirror

## Resumen

DETR (ResNet-50) es un modelo de detección de objetos end-to-end presentado por Facebook AI Research (Meta) en el paper *End-to-End Object Detection with Transformers* (ECCV 2020). Sustituye los componentes clásicos de detección (anclas, NMS, asignación de etiquetas) por un transformer encoder-decoder que predice directamente el conjunto de cajas y clases, tratando la detección como un problema de predicción de conjuntos. Este repositorio concreto (`xaitalk/detr-resnet-50-mirror`) no es un modelo nuevo: es un espejo (mirror) byte a byte del repositorio oficial `facebook/detr-resnet-50`, publicado por el usuario xaitalk con fines de redundancia.

El modelo combina un backbone convolucional ResNet-50 preentrenado en ImageNet con un transformer estándar. Detecta 80 clases del dataset COCO 2017. Su relevancia actual es fundamentalmente histórica y didáctica: DETR introdujo el paradigma de detección sin post-procesado, base de arquitecturas posteriores como Deformable DETR o DINO. Para producción moderna existen detectores más eficientes y precisos, pero DETR sigue siendo una referencia limpia y bien documentada.

El espejo contiene los mismos pesos y configuración que el original (verificados por SHA-256 el 2026-12-07), con licencia Apache 2.0. No incluye mejoras, fine-tuning ni cambios respecto al modelo de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con backbone CNN ResNet-50 |
| Parámetros totales | no disponible (el repo pesa 0,3 GB; el original ronda los 41 M de parámetros, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada, típicamente 800 px de lado mayor) |
| Tipos de cuantización | no disponible (pesos en safetensors y pytorch_model.bin en fp32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y pytorch_model.bin |

## Arquitectura y entrenamiento

DETR usa un backbone ResNet-50 (preentrenado en ImageNet) que extrae un mapa de características, el cual se aplana y se pasa, junto con codificaciones posicionales 2D, a un transformer encoder de 6 capas. Un decoder de 6 capas genera un conjunto fijo de predicciones (100 consultas por defecto), cada una con su clase y su caja. La función de pérdida es un matching bipartito húngaro entre predicciones y ground truth, lo que elimina la necesidad de NMS y de anclas.

El entrenamiento se realizó sobre COCO 2017 (detección), con aumentos de datos estándar y sin RLHF ni DPO (no es un modelo de lenguaje). La innovación clave es el matching bipartito y el uso de un transformer para modelar relaciones globales entre objetos, lo que mejora la detección de objetos grandes y escenas con solapamientos, a costa de un entrenamiento más lento y peor rendimiento en objetos pequeños.

## Capacidades

- Detección de objetos en imágenes para 80 clases de COCO (persona, vehículo, animales, mobiliario, etc.).
- Predicción de cajas delimitadoras y etiquetas de clase en una sola pasada, sin NMS.
- Salida de un conjunto fijo de 100 predicciones con puntuaciones de confianza.
- Integración con la pipeline `object-detection` de Hugging Face Transformers.
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-step.
- No es multilingüe ni genera lenguaje natural.
- Capacidad especial: manejo razonable de escenas con muchos objetos y relaciones espaciales gracias a la atención global del transformer.

## Casos de uso

- Análisis de imágenes en pipelines de visión por computador: extraer cajas y clases de imágenes de entrada para alimentar sistemas de conteo o inventario, aprovechando la salida directa sin NMS.
- Prototipado e investigación en detección: servir como baseline reproducible para comparar con Deformable DETR, DINO o YOLO en experimentos académicos.
- Moderación de contenido visual: detectar personas, vehículos u objetos sensibles en imágenes subidas por usuarios, con un modelo ligero y de licencia permisiva.
- Automatización de etiquetado (pre-anotación): generar cajas candidatas que un humano revisa, acelerando la creación de datasets propios.
- Aplicaciones embebidas o de bajo coste: al ser un modelo pequeño (repo de 0,3 GB) y Apache 2.0, puede desplegarse en entornos con recursos limitados para tareas de detección básica.
- Educación y demostraciones: ilustrar el paradigma end-to-end de detección en cursos y tutoriales, con pesos verificados y espejo redundante para asegurar disponibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper original reporta métricas en COCO (AP, AP50, AP75), pero no se incluyen en la información proporcionada y no deben inventarse.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32 para el modelo (41 M de parámetros) más memoria para activaciones y la imagen de entrada; en la práctica, 2-4 GB suele ser suficiente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas (GTX 1660, RTX 2060 en adelante).
- Opciones de despliegue: Hugging Face Transformers con PyTorch, ONNX Runtime, TorchScript; no es compatible con llama.cpp ni Ollama (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de este tamaño, la inferencia por imagen suele estar en decenas de milisegundos en GPU moderna, pero no se confirma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DETR ResNet-50 (este espejo) | no disponible (repo 0,3 GB) | Imagen ~800 px | Referencia ECCV 2020 | Apache 2.0 | Hugging Face |
| Deformable DETR | no disponible | Imagen multi-escala | Mejor en objetos pequeños | Apache 2.0 (según repo oficial) | Hugging Face |
| YOLOv8 | no disponible | Imagen 640 px | Mayor velocidad y precisión en COCO | AGPL-3.0 (verificar) | Ultralytics |
| DINO (DETR-like) | no disponible | Imagen multi-escala | Estado del arte en su momento | Apache 2.0 (verificar) | Hugging Face |

Los datos de parámetros y rendimiento de los comparables no están confirmados en la información proporcionada; se indican como referencia cualitativa.

## Limitaciones y advertencias

- Es un espejo no oficial: la fuente autoritativa es `facebook/detr-resnet-50`; si el original cambia, este espejo puede quedar desactualizado.
- Rendimiento inferior en objetos pequeños y escenas densas en comparación con detectores modernos (YOLO, Deformable DETR).
- Entrenamiento lento y costoso (limitación conocida de DETR original), aunque no afecta a la inferencia.
- No procesa texto ni idiomas; cualquier expectativa multilingüe o de generación de lenguaje es inaplicable.
- Riesgo de falsos positivos y negativos en clases poco representadas de COCO; no se han publicado análisis de sesgos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el paper original y verificar la licencia del repositorio de Meta.
- El repositorio tiene 0 descargas y 0 likes; su fiabilidad depende de la verificación SHA-256 documentada, no de un historial de uso.

## Enlaces

- Repositorio espejo: https://huggingface.co/xaitalk/detr-resnet-50-mirror
- Repositorio original: https://huggingface.co/facebook/detr-resnet-50
- Paper: https://arxiv.org/abs/2005.12872
- Código oficial (Meta): https://github.com/facebookresearch/detr
- Documentación de Transformers (DETR): https://huggingface.co/docs/transformers/model_doc/detr
