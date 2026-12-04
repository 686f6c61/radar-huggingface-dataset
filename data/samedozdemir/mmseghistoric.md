# samedozdemir/mmseghistoric

## Resumen

mmseghistoric es un repositorio de checkpoints de segmentación semántica publicados por Samed Özdemir (con Mustafa Dihkan, Zeynep Akbulut, Gülsena Güler y Fevzi Karsli) como material reproducible del artículo "Investigating class granularity in historical aerial image segmentation: a comparative analysis of CNN and transformer-based models", publicado en el *International Journal of Remote Sensing* en 2026. No es un modelo único, sino un zoo de 21 checkpoints entrenados con MMSegmentation v1.2.2 que cubren 7 arquitecturas (PSPNet, DeepLabv3+, HRNet, ConvNeXt, ViT, Swin y BEiT) por 3 niveles de granularidad de clases (2, 3 y 5 clases).

El problema que aborda es la segmentación de cobertura del suelo en fotografía aérea histórica pancromática: imágenes de 1960 (Turquía, GSD de 2 m) recortadas en teselas de 256×256 píxeles. El objetivo del estudio es comparar cómo se comportan backbones convolucionales y transformers cuando se incrementa la granularidad de las clases, algo relevante para proyectos de cartografía histórica, análisis de cambio de uso del suelo y reconstrucción de series temporales de ocupación del territorio.

Los checkpoints se publican sin estados del optimizador (se eliminaron los buffers de `optimizer` y `optim_wrapper`, reduciendo el tamaño ~65 %) pero con los pesos FP32 intactos y los metadatos del dataset (`meta.dataset_meta`). Se cargan con `torch.load(..., weights_only=True)` y con las APIs estándar de test e inferencia de MMSegmentation. La licencia es Apache 2.0 y el repo ocupa 13,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 7 arquitecturas de segmentación semántica: PSPNet (ResNet-50), DeepLabv3+ (ResNet-50), HRNet (HRNetV2-W18), ConvNeXt (ConvNeXt-L + UPerNet), ViT (ViT-B/16 + UPerNet), Swin (Swin-L + UPerNet), BEiT (BEiT-L + UPerNet) |
| Parametros totales | no disponible (varía por checkpoint; no se publica el recuento por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 256×256 píxeles por tesela |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | en (metadato de la model card; la tarea es de visión, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoints PyTorch para MMSegmentation; sin GGUF ni safetensors) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias. Por un lado, CNN: PSPNet y DeepLabv3+ con backbone ResNet-50 y dilatación d8, y HRNet con HRNetV2-W18 sobre cabeza FCN. Por otro, transformers: ViT-B/16 con UPerNet y LayerNorm + MLN, Swin-L con UPerNet, BEiT-L con UPerNet y ConvNeXt-L (familia convolucional moderna) con UPerNet. Todos los modelos se entrenaron durante 20.000 iteraciones sobre teselas de 256×256 píxeles extraídas de fotografías aéreas históricas pancromáticas de 1960 con GSD de 2 m.

Los datos de entrenamiento corresponden a imágenes históricas de Turquía y se etiquetaron con tres esquemas de granularidad con `ignore_index=255`: 2 clases (ground, non-ground), 3 clases (ground, vegetation, building) y 5 clases (building, vegetation, farmland, road, ground). La evaluación se realizó con Test-Time Augmentation de flip horizontal. Los checkpoints publicados conservan los pesos FP32 y los metadatos del dataset, pero se han eliminado los estados del optimizador y los buffers de mensajes de entrenamiento, de modo que son aptos para inferencia y evaluación, no para reanudar el entrenamiento. No se documentan en la información disponible detalles sobre composición exacta del dataset, número de imágenes de entrenamiento/validación/test, ni uso de RLHF/DPO (no aplica en segmentación).

## Capacidades

- Segmentación semántica densa de imágenes aéreas históricas pancromáticas en teselas de 256×256 píxeles.
- Clasificación de cobertura del suelo en tres esquemas: binario (ground / non-ground), 3 clases (ground / vegetation / building) y 5 clases (building / vegetation / farmland / road / ground).
- Comparación controlada entre familias CNN y transformer bajo idéntico protocolo de entrenamiento (20k iteraciones, misma resolución, misma TTA).
- Inferencia lista para producción con MMSegmentation v1.2.2 (`tools/test.py`, APIs de inferencia).
- Evaluación con Test-Time Augmentation de flip horizontal (`--tta`).
- Carga segura de pesos con `torch.load(..., weights_only=True)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Cartografía histórica de cobertura del suelo: usar el checkpoint de 5 clases (por ejemplo, ConvNeXt-L con mIoU 0,682 o Swin-L con 0,660) para generar mapas de building/vegetation/farmland/road/ground sobre vuelos de 1960 y compararlos con cartografía actual.
- Análisis de cambio de uso del suelo: inferir máscaras con el esquema de 3 clases sobre series temporales de fotografía aérea y calcular transiciones ground→building o ground→vegetation entre décadas.
- Detección de edificaciones en imágenes pancromáticas históricas: el esquema binario ground/non-ground alcanza mIoU en torno a 0,92 con Swin-L, ConvNeXt-L, BEiT-L o ViT-B/16, adecuado para inventarios preliminares de huella construida.
- Reproducibilidad de investigación: los 21 checkpoints permiten replicar las tablas del paper IJRS 2026 sin reentrenar, usando los configs del repositorio de GitHub y `tools/test.py --tta`.
- Baseline para nuevos datasets históricos: servir como punto de partida (fine-tuning o evaluación zero-shot) para proyectos que digitalicen vuelos antiguos en otras regiones con GSD similar (~2 m).
- Estudios comparativos CNN vs transformer: usar los pares de checkpoints con idéntico protocolo para medir la degradación de mIoU al pasar de 2 a 5 clases (por ejemplo, HRNet cae de 0,910 a 0,640; ConvNeXt-L de 0,920 a 0,682).
- Segmentación de vegetación urbana histórica: el esquema de 3 clases (vegetation) permite cuantificar la evolución de zonas verdes en entornos urbanos a partir de fotografía aérea de mediados del siglo XX.

## Benchmarks y rendimiento

Resultados de mIoU publicados en la model card (evaluación con TTA de flip horizontal, 20k iteraciones):

| Modelo | Backbone | 2 clases | 3 clases | 5 clases |
|---|---|---|---|---|
| PSPNet | ResNet-50 | 0,909 | 0,777 | 0,624 |
| DeepLabv3+ | ResNet-50 | 0,905 | 0,778 | 0,631 |
| HRNet | HRNetV2-W18 | 0,910 | 0,794 | 0,640 |
| ConvNeXt | ConvNeXt-L | 0,920 | 0,831 | 0,682 |
| ViT | ViT-B/16 | 0,917 | 0,799 | 0,623 |
| SwinT | Swin-L | 0,921 | 0,827 | 0,660 |
| BEiT | BEiT-L | 0,920 | 0,825 | 0,650 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del checkpoint. Los backbones ligeros (ResNet-50, HRNetV2-W18) caben con holgura en GPUs de consumo; los grandes (ConvNeXt-L, Swin-L, BEiT-L) requieren más memoria, aunque la entrada fija de 256×256 píxeles reduce el pico frente a otros transformers de visión.
- GPU recomendadas: no especificadas por el autor. Por tamaño de backbone, ConvNeXt-L, Swin-L y BEiT-L se benefician de A100/H100 o RTX 4090; ResNet-50 y HRNetV2-W18 pueden ejecutarse en RTX 3060/4060 y superiores.
- Cabe en GPU de consumo: sí para los backbones pequeños; para los grandes es viable en RTX 4090 y GPUs con 16-24 GB, aunque no se publican cifras exactas.
- Opciones de despliegue: MMSegmentation v1.2.2 (framework oficial), APIs de inferencia de MMSegmentation y `tools/test.py`. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integración con vLLM/Ollama (no aplica a segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto / entrada | mIoU 5 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mmseghistoric (ConvNeXt-L) | CNN moderna | no disponible | 256×256 px | 0,682 | Apache 2.0 | Hugging Face + GitHub |
| mmseghistoric (Swin-L) | Transformer | no disponible | 256×256 px | 0,660 | Apache 2.0 | Hugging Face + GitHub |
| mmseghistoric (HRNetV2-W18) | CNN | no disponible | 256×256 px | 0,640 | Apache 2.0 | Hugging Face + GitHub |
| Segment Anything (SAM) | Transformer (ViT) | 91M / 308M / 636M (ViT-B/L/H) | 1024×1024 px | no comparable (segmentación promptable, no clasificación de cobertura) | Apache 2.0 | Meta AI |
| Modelos MMSegmentation preentrenados en Cityscapes/ADE20K | CNN/Transformer | variable | variable | no comparable (dominios urbano/escena natural, no aéreo histórico) | Apache 2.0 (mayoría) | OpenMMLab |

La comparación directa con SAM u otros modelos de segmentación no es equivalente: mmseghistoric está especializado en cobertura del suelo sobre fotografía aérea histórica pancromática y produce etiquetas semánticas por clase, mientras que SAM segmenta objetos sin semántica. Frente a los pesos preentrenados estándar de MMSegmentation, la diferencia clave es el dominio (aéreo histórico vs. urbano/natural) y el protocolo de entrenamiento controlado del paper.

## Limitaciones y advertencias

- Dominio muy específico: entrenado con fotografía aérea histórica pancromática de Turquía (1960, GSD 2 m). El rendimiento puede degradarse en imágenes multiespectrales, RGB modernas, otros GSD u otras regiones geográficas.
- Resolución de entrada fija de 256×256 píxeles: imágenes mayores requieren teselado y posterior mosaico, con posibles artefactos en los bordes de tesela.
- Los checkpoints no incluyen estados del optimizador ni buffers de entrenamiento: sirven para inferencia y evaluación, no para reanudar el entrenamiento tal cual.
- Solo se publican pesos FP32: no hay versiones cuantizadas ni exportaciones a formatos ligeros (ONNX, TensorRT, GGUF), lo que limita el despliegue en entornos de bajos recursos.
- No se documentan análisis de sesgo, robustez frente a nubosidad, ruido o variaciones de contraste propios de la fotografía histórica.
- Riesgo de error en clases minoritarias: la caída de mIoU al pasar de 2 a 5 clases (hasta ~0,30 puntos en algunos modelos) sugiere confusión entre clases finas como farmland y ground.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validar el modelo en producción recae en el usuario.
- El repo ocupa 13,9 GB: la descarga completa de los 21 checkpoints puede ser costosa; se recomienda descargar solo los ficheros necesarios con `hf download`.
- No hay métricas de latencia ni throughput publicadas, por lo que la planificación de capacidad en producción requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/samedozdemir/mmseghistoric
- Repositorio de código y configs: https://github.com/samedozdemir/mmseghistoric
- Paper (IJRS 2026): https://doi.org/10.1080/01431161.2026.2660253
- MMSegmentation: https://github.com/open-mmlab/mmsegmentation
- Checksums de integridad: https://huggingface.co/samedozdemir/mmseghistoric/blob/main/SHA256SUMS.txt
