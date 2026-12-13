# Solenvo/sparrow

## Resumen

Sparrow es un modelo de visión por computador para detección de objetos e segmentación de instancias en tiempo real, desarrollado por Solenvo. Detecta objetos en las 80 categorías de COCO y genera una máscara independiente para cada instancia, todo con un tamaño extremadamente reducido: el checkpoint por defecto ocupa 12,1 MiB y tiene 2,72 millones de parámetros. Está pensado para despliegue en el edge y entornos de bajos recursos, con exportación a ONNX, TensorRT, OpenVINO y un motor nativo C++17 con AVX2.

El modelo se distribuye con cuatro checkpoints bajo licencia Apache-2.0: `sparrow` (por defecto, 2,72M parámetros, destilado de un teacher de 16,39M), `sparrow-l` (13,67M parámetros, entrenado desde cero), `sparrow-scratch` (2,79M parámetros, sin destilación) y `sparrow-l1-historical.pt` (el teacher de 16,39M usado en la destilación). La familia cubre el espectro entre máxima eficiencia y máxima precisión dentro de un rango de tamaño muy contenido.

La relevancia actual reside en su combinación de precisión competitiva (40,37% Box AP50:95 y 34,86% Mask AP50:95 en COCO val2017 para el modelo de 2,72M) con latencias inferiores a 1 ms en GPU (0,550–0,645 ms por imagen en una RTX 4090) y un consumo de memoria mínimo. Esto lo posiciona como candidato para pipelines de visión embebida, vídeo en streaming y aplicaciones donde el coste por inferencia es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para detección y segmentación de instancias (detalles internos no disponibles) |
| Parametros totales | 2,72M (sparrow), 13,67M (sparrow-l), 2,79M (sparrow-scratch), 16,39M (teacher) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No especificados; exportación a FP32 (ONNX CPU), TensorRT, OpenVINO |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch), exportación a ONNX, TensorRT, OpenVINO |

## Arquitectura y entrenamiento

Sparrow es un detector-segmentador de instancias de una sola pasada. La model card menciona componentes internos como `Vernier` (con configuración asimétrica `(384, 160, 64)` de pico 3x3), `Solver` (top-k 256), `SpinPool` (motor nativo C++17 con AVX2) y un decodificador de máscaras a resolución nativa con `tau=0.47`. El pipeline incluye NMS, votación de cajas por clusters (`s^4 * IoU^4`), votación de coeficientes de máscara (`s^6`) y calibración `maskness` por Jaccard esperado. La arquitectura exacta (backbone, neck, cabeza) no se detalla en la información disponible.

El entrenamiento se realizó sobre COCO train2017 con 140+20 épocas para el modelo por defecto, que emplea destilación de conocimiento desde un teacher Sparrow-Large de 16,39M parámetros. Los checkpoints `sparrow-l` y `sparrow-scratch` se entrenaron al 100% desde cero sin teachers. El modelo por defecto incorpora un calibrador logístico de calidad de caja post-NMS de 11 características, con 34 constantes flotantes, ajustado estrictamente sobre 640 imágenes de COCO train2017 (60.732 propuestas, 0 imágenes de val2017), que añade +0,123 Box AP sobre la versión v4. Se documenta también una variante con test-time augmentation (TTA) de flip horizontal que alcanza 41,04% Box AP / 35,65% Mask AP en exportación ONNX.

## Capacidades

- Detección de objetos en 80 categorías COCO con cajas delimitadoras.
- Segmentación de instancias: una máscara independiente por cada objeto detectado.
- Inferencia en tiempo real: 0,550–0,645 ms por imagen en RTX 4090 (hasta 32 máscaras a 160×160).
- Exportación y despliegue multiplataforma: PyTorch, ONNX Runtime, TensorRT, OpenVINO y motor nativo C++17 con AVX2.
- SDK de Python (`sparrow-vision`) con descarga automática de presets y verificación de checksum SHA-256.
- Recorte de objetos con máscara (`crops(mask_cutout=True)`) para pipelines de extracción.
- Evaluación integrada con `pycocotools.COCOeval` mediante `Sparrow(preset).val(...)`.
- Soporte de TTA (flip horizontal) en exportación ONNX para mayor precisión.
- No soporta tool calling, agentes, texto ni multimodalidad lingüística.

## Casos de uso

- **Vídeo en streaming y vigilancia**: con latencias inferiores a 1 ms por imagen en GPU y un modelo de 12,1 MiB, Sparrow puede procesar múltiples cámaras en paralelo en una sola GPU, detectando y segmentando personas, vehículos y objetos en tiempo real sin agotar la VRAM.
- **Robótica y drones embebidos**: el checkpoint de 2,72M parámetros y 12,1 MiB cabe en dispositivos con memoria limitada; la exportación a TensorRT u OpenVINO permite ejecutarlo en Jetson, NPUs o CPUs Intel con AVX2, manteniendo la segmentación por instancia.
- **Extracción automática de recortes**: el SDK ofrece `result.crops(mask_cutout=True, save_dir="cutouts")`, útil para generar datasets de recortes con fondo transparente a partir de imágenes, por ejemplo para catalogación de productos o anonimización de personas.
- **Preprocesado en pipelines de visión industrial**: detección y segmentación de piezas en cadenas de montaje, donde la latencia sub-milisegundo y el bajo coste computacional permiten inspección a alta cadencia sin GPU dedicada de gama alta.
- **Moderación de contenido visual**: segmentación de instancias para localizar y aislar objetos sensibles en imágenes antes de su publicación, aprovechando las 80 categorías COCO y la máscara por instancia.
- **Aplicaciones móviles y de navegador**: la exportación a ONNX y el motor CPU AVX2 (34,1 ms en 4 núcleos, 24,3 ms en 8 núcleos a `conf=0.25`) permiten ejecutar el modelo en entornos sin GPU, incluyendo demos en navegador según el README del repositorio.
- **Generación de datasets sintéticos y aumentación**: las máscaras por instancia permiten recortar objetos y recomponerlos sobre nuevos fondos, facilitando la aumentación de datos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados oficiales en COCO val2017 (5.000 imágenes, 80 clases, protocolo `pycocotools.COCOeval` de 101 puntos, `conf=0.001`, `max_det=100`, resolución nativa):

| Preset | Params | Tamaño | Box AP50:95 | Mask AP50:95 |
|---|---|---|---|---|
| `sparrow` (por defecto, v5) | 2,72M | 12,1 MiB | 40,37% | 34,86% |
| `sparrow` (v4 congelado) | 2,72M | 12,1 MiB | 40,25% | 34,86% |
| `sparrow-l` | 13,67M | 56,4 MiB | 45,92% | 39,82% |
| `sparrow-scratch` | 2,79M | 12,1 MiB | 38,32% | 32,73% (34,34% en 4v) |

Rendimiento por backend de exportación:

| Configuración | Box AP | Mask AP | Notas |
|---|---|---|---|
| ONNX CPU FP32 (export por defecto) | 39,98% | 34,40% | Pre-calibrador, single-pass |
| ONNX export ancho (`vernier_per_level=(640,256,96)`) | 40,12% | 34,53% | Con calibrador train2017 |
| ONNX con TTA flip horizontal | 41,04% | 35,65% | Grafo autocontenido de 2 vistas |
| Motor nativo C++17 `cpu-avx2` | 39,45% | 34,20% | 34,1 ms (4 núcleos) / 24,3 ms (8 núcleos) p50 a `conf=0.25` |
| `cuda-turbo` E2E (RTX PRO 6000) | — | — | 0,56 ms grafo GPU caliente, `conf=0.25`, 32 máscaras a 160×160 |

Latencia GPU: 0,550–0,645 ms por imagen en RTX 4090 (hasta 32 máscaras a 160×160).

## Requisitos de hardware

- **VRAM estimada**: mínima; el checkpoint por defecto ocupa 12,1 MiB en disco y el modelo de 2,72M parámetros requiere menos de 1 GB de VRAM en FP32 para inferencia por lotes pequeños.
- **GPU recomendadas**: RTX 4090 (0,550–0,645 ms/imagen), RTX PRO 6000 (0,56 ms en grafo caliente `cuda-turbo`); cualquier GPU NVIDIA con soporte CUDA y TensorRT es suficiente.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo moderna (GTX 1060 en adelante) e incluso en iGPUs con OpenVINO.
- **CPU**: motor nativo C++17 con AVX2 a 34,1 ms (4 núcleos) y 24,3 ms (8 núcleos) p50 a `conf=0.25`.
- **Opciones de despliegue**: PyTorch (CPU/CUDA), ONNX Runtime, TensorRT, OpenVINO, motor nativo `cpu-avx2`, SDK Python `sparrow-vision`.
- **Latencia y throughput**: sub-milisegundo en GPU de gama alta; decenas de milisegundos en CPU. El throughput exacto por lote no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Params | Box AP (COCO) | Mask AP (COCO) | Licencia | Contexto de despliegue |
|---|---|---|---|---|---|
| Sparrow (por defecto) | 2,72M | 40,37% | 34,86% | Apache-2.0 | Edge, CPU, GPU, ONNX, TensorRT, OpenVINO |
| Sparrow-L | 13,67M | 45,92% | 39,82% | Apache-2.0 | Edge/GPU, misma familia |
| YOLOv8n (referencia) | ~3,2M | ~37,3% | ~no disponible | AGPL-3.0 | Detección sin máscaras por instancia |
| YOLOv8s-seg (referencia) | ~11,8M | ~no disponible | ~36,8% | AGPL-3.0 | Segmentación de instancias |

Nota: los datos de YOLOv8 son valores de referencia habituales de la literatura pública y no provienen de la información proporcionada; se incluyen solo como orientación comparativa. La licencia Apache-2.0 de Sparrow frente a la AGPL-3.0 de la familia YOLO es una ventaja diferencial para uso comercial.

## Limitaciones y advertencias

- **Solo 80 clases COCO**: no detecta categorías fuera del dataset COCO; para dominios específicos requiere fine-tuning.
- **Precisión limitada frente a modelos grandes**: el modelo por defecto (2,72M) obtiene 40,37% Box AP, por debajo de detectores de decenas de millones de parámetros; `sparrow-l` mejora a 45,92% pero sigue lejos de los modelos de vanguardia.
- **Discrepancias de precisión entre backends**: la exactitud no es idéntica en todos los backends; los grafos de despliegue en tiempo real limitan el presupuesto de candidatos pre-NMS y la resolución de máscaras ROI, por lo que hay que validar la precisión exacta del runtime concreto.
- **Calibrador ajustado con datos limitados**: el calibrador de cajas se entrenó con solo 640 imágenes de train2017; su generalización a dominios distintos de COCO no está garantizada.
- **Sin benchmarks publicados más allá de COCO**: no hay resultados en otros datasets (LVIS, Objects365, etc.) en la información disponible.
- **Riesgo de alucinación**: como todo detector, puede producir falsos positivos y máscaras imprecisas en objetos ocluidos o de pequeño tamaño.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones de copyleft, pero conviene revisar los checksums SHA-256 y la procedencia de los pesos.
- **Modelo muy reciente y con pocas descargas**: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; la comunidad y el soporte son limitados.
- **Sin información sobre sesgos**: no se documentan sesgos demográficos o geográficos del dataset COCO ni evaluaciones de equidad.

## Enlaces

- Hugging Face: https://huggingface.co/Solenvo/sparrow
- Repositorio GitHub: https://github.com/Solenvo/sparrow
- Demo en navegador (README): https://github.com/Solenvo/sparrow#readme
- Entrenamiento y evaluación: https://github.com/Solenvo/sparrow/tree/main/reproduce
- Checksums: https://huggingface.co/Solenvo/sparrow/blob/main/SHA256SUMS.txt
- Pesos por defecto: https://huggingface.co/Solenvo/sparrow/resolve/main/sparrow.pt
- Todos los checkpoints: https://huggingface.co/Solenvo/sparrow/tree/main
- Protocolo de tiempos y configuraciones CUDA: https://github.com/Solenvo/sparrow/blob/main/runs/README.md#nvidia-geforce-rtx-4090
- Certificado de evaluación: https://github.com/Solenvo/sparrow/blob/main/runs/sparrow-next-s2-max-ceiling-apache/turbo_v6_coco_val2017_cert.json
- Licencia: https://huggingface.co/Solenvo/sparrow/blob/main/LICENSE
