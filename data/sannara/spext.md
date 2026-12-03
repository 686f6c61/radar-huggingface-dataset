# sannara/SPEXT

## Resumen

SPEXT es un modelo fundacional de visión por computador para observación de la Tierra, desarrollado por Sannara Ek y colaboradores (Universidad de Southampton, IBM Research y University of Auckland, según la autoría del paper), y presentado en NeurIPS 2026. Se trata de un ViT-B/8 diseñado específicamente para imágenes multiespectrales de Sentinel-2 de 10 bandas, un caso de uso que los modelos de visión RGB convencionales no cubren bien porque no explotan la información espectral fuera del visible.

El modelo resuelve dos problemas a la vez mediante un diseño desacoplado: por un lado, extrae características densas de alta calidad para tareas de segmentación y clasificación por píxel; por otro, produce un embedding alineado con el espacio de texto de Qwen3-Embedding-0.6B, lo que habilita recuperación texto-imagen sin entrenamiento adicional. La innovación clave es que la pérdida de alineación imagen-texto actúa solo sobre un token de alineación dedicado, de modo que no comprime las características espectrales densas que necesita la predicción por píxel.

Con 87,5 M de parámetros en el encoder, un contexto de 256 tokens de parche (imágenes de 128x128 px a 10 m) y licencia MIT, SPEXT es relevante ahora porque demuestra que un modelo fundacional multiespectral de tamaño moderado puede superar a encoders mucho mayores en benchmarks de segmentación remota y en recuperación cero-disparo, y porque su integración como torre visual de un VLM (Qwen3-VL-8B) abre la puerta a grounding geoespacial con lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/8 (Vision Transformer, parche 8x8), con token de alineación desacoplado y decodificadores MAE y MTP |
| Parámetros totales | 87,5 M (encoder); el checkpoint de preentrenamiento incluye además decodificadores MAE y MTP |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de parche (entrada 10 bandas x 128 x 128 px) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo no genera texto; el espacio de texto asociado es Qwen3-Embedding-0.6B) |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

SPEXT es un transformer de visión con parches de 8x8 sobre entradas de 10 bandas de Sentinel-2 L2A. El patch embedding está parametrizado por las longitudes de onda físicas de cada banda, lo que permite adaptar el modelo a otros sensores ópticos aportando sus longitudes de onda y haciendo fine-tuning (el paper lo demuestra con Landsat). Una pasada hacia delante devuelve dos salidas: 256 tokens de parche de dimensión 768 para predicción densa y un token de alineación proyectado a 1024 dimensiones en el espacio de Qwen3-Embedding-0.6B para recuperación texto-imagen.

El entrenamiento es auto-supervisado en dos etapas. La etapa I usa fMoW-Sentinel; la etapa II usa SSL4EO-S12 v1.1 con las captions Llama3-SSL4EO-S12, en total unos 1,7 M de teselas Sentinel-2, entrenadas en 4 GPUs NVIDIA GH200. Las pérdidas son reconstrucción de píxel (MAE) y predicción de texto enmascarado latente (MTP) sobre los tokens de parche, más una pérdida de alineación imagen-texto que actúa solo sobre el token de alineación. Este desacoplamiento evita que la alineación con texto degrade las características espectrales finas necesarias para segmentación.

## Capacidades

- Extracción de características densas multiespectrales: 256 tokens de 768 dimensiones por imagen de 128x128 px y 10 bandas.
- Segmentación semántica y predicción por píxel (uso principal en PANGAEA).
- Recuperación texto-imagen cero-disparo mediante el embedding de alineación de 1024 dimensiones.
- Integración como torre visual de un VLM: se conecta a Qwen3-VL-8B-Instruct congelado mediante un adaptador pequeño para grounding visual y respuesta a preguntas.
- Adaptación a otros sensores ópticos (p. ej., Landsat) mediante longitudes de onda y fine-tuning.
- Evaluación de fidelidad espectral y preentrenamiento continuado mediante el checkpoint con decodificadores MAE y MTP.
- No soporta tool calling ni razonamiento multi-paso: es un encoder de visión, no un modelo generativo de lenguaje.
- Capacidades multilingües: no disponibles (el modelo no procesa ni genera texto directamente).

## Casos de uso

- Segmentación de cultivos y tipos de cobertura terrestre: el modelo produce tokens densos que, con una cabeza de segmentación, permiten mapear parcelas agrícolas en imágenes Sentinel-2 de 10 m; es adecuado porque su preentrenamiento incluye escenas de CropTypeMapping y AI4SmallFarms.
- Detección de cicatrices de incendios: con los tokens de parche se puede entrenar un decodificador para delimitar áreas quemadas (benchmark HLS Burn Scars), aprovechando las bandas SWIR (B11, B12) que el modelo procesa de forma nativa.
- Monitorización de inundaciones: segmentación de agua y superficies inundadas (Sen1Floods11) a partir de una sola fecha Sentinel-2, con la ventaja de que el modelo distingue agua de suelo húmedo usando bandas fuera del visible.
- Evaluación de daños por desastres: clasificación de edificios dañados (xView2) mediante fine-tuning de la cabeza de segmentación sobre los tokens de parche.
- Búsqueda de imágenes por texto en catálogos de satélite: el embedding de alineación permite consultas como "campo de trigo junto a un río" y recuperar teselas por similitud, sin entrenamiento adicional, con mAP@100 de 48,38 en la media de EuroSAT, BigEarthNet y METER-ML.
- Grounding visual con lenguaje natural: conectando los tokens de parche a Qwen3-VL-8B-Instruct con un adaptador, se pueden responder preguntas sobre una imagen satelital (RSVQAxBEN) con una precisión global del 81,09 %.
- Preentrenamiento de modelos propios: el checkpoint con decodificadores MAE y MTP permite continuar el preentrenamiento con datos propios de otro sensor o región.

## Benchmarks y rendimiento

| Benchmark | Métrica | SPEXT | Llama3-MS-CLIP | OpenCLIP L/14 | Llama3-RGB-CLIP | RemoteCLIP | Qwen3-VL (torre propia) |
|---|---|---|---|---|---|---|---|
| PANGAEA (media de 8 tareas) | mIoU test | 60,11 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Recuperación texto-imagen cero-disparo | mAP@100 | 48,38 | 42,79 | 38,16 | 35,72 | 27,01 | no disponible |
| RSVQAxBEN (VLM congelado + adaptador) | accuracy global | 81,09 | 77,03 | no disponible | no disponible | no disponible | 75,81 |

SPEXT obtiene la mejor media de 60,11 mIoU entre los 15 encoders comparados en PANGAEA (HLS Burn Scars, MADOS, PASTIS, Sen1Floods11, xView2, CropTypeMapping, SpaceNet7 y AI4SmallFarms). En recuperación cero-disparo supera en 5,59 puntos de mAP@100 al siguiente mejor (Llama3-MS-CLIP). No se han publicado en la información disponible resultados desagregados por tarea ni cifras de MMLU, HumanEval o GSM8K (no aplicables a un encoder de visión).

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder de 87,5 M de parámetros en fp32 ocupa unos 350 MB de pesos; en fp16 unos 175 MB. Con activaciones para un lote pequeño, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB; el paper usó NVIDIA GH200 para entrenamiento. Para producción, una L4, A10G o RTX 4090 es más que suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060, RTX 4090 y similares; incluso en GPUs de 4-6 GB.
- Opciones de despliegue: PyTorch nativo mediante el paquete `spext` (`pip install "spext[hub] @ git+https://github.com/Sannaraek/SPEXT"`); al ser un encoder pequeño, también es viable exportarlo a ONNX o TorchScript. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Recuperación cero-disparo (mAP@100) | Grounding VLM (RSVQAxBEN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPEXT (ViT-B/8) | 87,5 M | 10 bandas S2, 128x128 px | 48,38 | 81,09 | MIT | Hugging Face + GitHub |
| Llama3-MS-CLIP | no disponible | multiespectral | 42,79 | 77,03 | no disponible | Hugging Face |
| OpenCLIP L/14 | no disponible | RGB | 38,16 | no disponible | no disponible | Hugging Face |
| RemoteCLIP | no disponible | RGB | 27,01 | no disponible | no disponible | Hugging Face |

SPEXT es el único de la comparativa con licencia MIT confirmada y el que mejor combina recuperación cero-disparo y grounding con VLM. Los datos de parámetros y contexto de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrada restringida: espera exactamente 10 bandas Sentinel-2 L2A a 10 m de resolución y 128x128 px; otras resoluciones o bandas requieren adaptación.
- Otros sensores ópticos (p. ej., Landsat) necesitan aportar sus longitudes de onda y hacer fine-tuning; no funciona cero-disparo fuera de Sentinel-2.
- Procesa fechas individuales, no series temporales; no captura cambios estacionales ni dinámicas multi-fecha.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; el grounding con lenguaje requiere un VLM externo (Qwen3-VL-8B-Instruct) y un adaptador entrenado.
- Riesgo de alucinación: no aplica directamente al encoder, pero el pipeline VLM asociado puede generar respuestas incorrectas sobre la imagen; la precisión reportada en RSVQAxBEN es del 81,09 %, no del 100 %.
- Sesgos: el preentrenamiento se basa en fMoW-Sentinel y SSL4EO-S12, con cobertura geográfica y estacional limitada a las regiones incluidas en esos datasets; el rendimiento puede degradarse en latitudes, biomas o épocas poco representadas.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de preentrenamiento (fMoW-Sentinel, SSL4EO-S12) si se redistribuyen pesos derivados.
- El repo pesa 1,0 GB e incluye checkpoints de preentrenamiento y metadatos de anclas geográficas; verificar los checksums SHA256 antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sannara/SPEXT
- Código en GitHub: https://github.com/Sannaraek/SPEXT
- Quickstart y convenciones de entrada: https://github.com/Sannaraek/SPEXT#quickstart
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset SSL4EO-S12 v1.1: https://huggingface.co/datasets/embed2scale/SSL4EO-S12-v1.1
- Dataset Llama3-SSL4EO-S12 captions: https://huggingface.co/datasets/ibm-esa-geospatial/Llama3-SSL4EO-S12-v1.1-captions
- Dataset fMoW-Sentinel: https://purl.stanford.edu/vg497cb6002
