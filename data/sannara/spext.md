# sannara/SPEXT

## Resumen

SPEXT es un modelo fundacional de vision por computador para observacion de la Tierra, desarrollado por Sannara Ek y colaboradores (Universidad de Southampton, segun la afiliacion del proyecto EPSRC) y presentado en NeurIPS 2026. Se trata de un ViT-B/8 disenado especificamente para imagenes multiespectrales de Sentinel-2 de 10 bandas, con una innovacion clave: una unica pasada forward produce dos salidas desacopladas, tokens de parche (256 x 768) para prediccion densa y un token de alineamiento proyectado al espacio de texto del modelo congelado Qwen3-Embedding-0.6B para recuperacion texto-imagen zero-shot.

El modelo resuelve un problema concreto en teledeteccion: los modelos de vision-lenguaje existentes o bien sacrifican fidelidad espectral al comprimir las caracteristicas densas para alinearlas con texto, o bien trabajan solo con RGB. SPEXT separa ambas tareas mediante perdidas independientes (reconstruccion de pixeles y prediccion latente de texto enmascarado sobre los tokens de parche; alineamiento imagen-texto solo sobre el token de alineamiento). El resultado es un encoder de 87,5 M de parametros con 10 bandas de entrada, 128 x 128 px, entrenado sobre aproximadamente 1,7 millones de teselas Sentinel-2.

Es relevante ahora porque demuestra que un modelo de tamano moderado (ViT-B) puede superar a alternativas mas grandes en tareas de segmentacion y recuperacion multiespectral, y porque su token de alineamiento permite integrarlo como torre visual en VLMs existentes sin reentrenar el modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/8 (Vision Transformer, patch size 8) con token de alineamiento desacoplado |
| Parametros totales | 87,5 M (encoder y proyeccion de alineamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 128 x 128 px, 10 bandas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; el espacio de texto asociado es Qwen3-Embedding-0.6B) |
| Licencia | MIT |
| Formato de pesos | safetensors (`spext_vitb8_s2.safetensors`, 353 MB; checkpoint de preentrenamiento `spext_vitb8_s2_pretrain.safetensors`, 565 MB) |

## Arquitectura y entrenamiento

SPEXT es un Vision Transformer ViT-B/8 cuya embedding de parche esta parametrizada por las longitudes de onda fisicas de las bandas, lo que permite adaptar el modelo a otros sensores opticos (el paper lo demuestra con Landsat). En una sola pasada forward genera tokens de parche (256 x 768) y un token de alineamiento de 1024 dimensiones proyectado al espacio de Qwen3-Embedding-0.6B congelado. Las perdidas de reconstruccion de pixeles (MAE) y prediccion latente de texto enmascarado (MTP) actuan sobre los tokens de parche, mientras que la perdida de alineamiento imagen-texto actua solo sobre el token de alineamiento, evitando comprimir las caracteristicas espectrales densas.

El entrenamiento se realizo en dos etapas: Etapa I sobre fMoW-Sentinel y Etapa II sobre SSL4EO-S12 v1.1 (Sentinel-2 L2A) con las captiones de Llama3-SSL4EO-S12-v1.1, sumando aproximadamente 1,7 millones de teselas Sentinel-2. El entrenamiento se ejecuto en 4 GPU NVIDIA GH200. El repositorio incluye metadatos de anclaje geografico (`ssl4eos12_anchor_metadata.tar.gz`, 40 MB) para reproducir los datos de preentrenamiento.

## Capacidades

- Extraccion de caracteristicas densas multiespectrales (10 bandas Sentinel-2 L2A: B2, B3, B4, B5, B6, B7, B8, B8A, B11, B12) a resolucion de 10 m.
- Recuperacion texto-imagen zero-shot mediante el token de alineamiento en el espacio de Qwen3-Embedding-0.6B.
- Prediccion densa (segmentacion semantica) usando los tokens de parche como entrada a cabezales de segmentacion.
- Integracion como torre visual en modelos vision-lenguaje (demostrado con Qwen3-VL-8B-Instruct congelado y un adaptador pequeno).
- Grounding vision-lenguaje sobre imagenes de satelite (evaluado en RSVQAxBEN).
- Evaluacion de fidelidad espectral mediante el decoder MAE incluido en el checkpoint de preentrenamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un encoder de vision, no un modelo generativo de texto).
- Capacidades multilingues: no disponibles (dependen del modelo de texto asociado, Qwen3-Embedding-0.6B).

## Casos de uso

- Segmentacion de cubierta terrestre y cultivos: los tokens de parche (256 x 768) alimentan cabezales de segmentacion para tareas como CropTypeMapping o PASTIS, con un mIoU medio de 60,11 en el benchmark PANGAEA, el mejor entre 15 encoders comparados.
- Deteccion de cicatrices de incendio y zonas quemadas: el modelo procesa bandas infrarrojas (B8A, B11, B12) criticas para HLS Burn Scars, donde la fidelidad espectral del token de parche marca la diferencia frente a encoders RGB.
- Cartografia de inundaciones: con Sen1Floods11 como caso de evaluacion, el modelo permite clasificar pixel a pixel areas inundadas a partir de una unica fecha Sentinel-2.
- Evaluacion de danos tras desastres: xView2 se beneficia de la capacidad de prediccion densa sobre imagenes de 128 x 128 px a 10 m de resolucion.
- Recuperacion de imagenes por texto en catalogos de satelite: el token de alineamiento permite consultas zero-shot tipo "campo de maiz en junio" sobre EuroSAT, BigEarthNet o METER-ML, con un mAP@100 medio de 48,38 frente a 42,79 de Llama3-MS-CLIP.
- Respuesta visual a preguntas sobre imagenes de satelite: integrado como torre visual en Qwen3-VL-8B-Instruct con un adaptador pequeno, alcanza 81,09 de accuracy en RSVQAxBEN, superando a la torre visual nativa RGB (75,81).
- Monitorizacion agricola a pequena escala: AI4SmallFarms y SpaceNet7 son casos de evaluacion directos para parcelas pequenas con datos Sentinel-2.
- Fine-tuning para otros sensores opticos: la parametrizacion por longitudes de onda permite adaptar el encoder a Landsat u otros sensores con un ajuste supervisado.

## Benchmarks y rendimiento

| Benchmark | Metrica | SPEXT | Mejor alternativa citada |
|---|---|---|---|
| PANGAEA (media de 8 tareas) | test mIoU | 60,11 | mejor de 15 encoders comparados |
| Recuperacion texto-imagen zero-shot (media EuroSAT, BigEarthNet, METER-ML) | mAP@100 | 48,38 | Llama3-MS-CLIP 42,79; OpenCLIP L/14 38,16; Llama3-RGB-CLIP 35,72; RemoteCLIP 27,01 |
| RSVQAxBEN (VLM grounding, Qwen3-VL-8B-Instruct congelado + adaptador) | accuracy global | 81,09 | Llama3-MS-CLIP 77,03; torre visual RGB de Qwen3-VL 75,81 |

Las tareas que componen PANGAEA son HLS Burn Scars, MADOS, PASTIS, Sen1Floods11, xView2, CropTypeMapping, SpaceNet7 y AI4SmallFarms. No se han publicado resultados individuales por tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene 87,5 M de parametros (353 MB en safetensors en precision de entrenamiento). En fp32 ocupa aproximadamente 350 MB de pesos; en fp16/bf16 unos 175 MB. Con activaciones para lotes pequenos de 128 x 128 px, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: el modelo se entreno en 4 NVIDIA GH200, pero para inferencia basta una RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: el modelo se distribuye como modulo PyTorch (`pip install "spext[hub] @ git+https://github.com/Sannaraek/SPEXT"`) con funcion `load_spext`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPEXT (ViT-B/8) | 87,5 M | 128 x 128 px, 10 bandas Sentinel-2 | PANGAEA 60,11 mIoU; retrieval 48,38 mAP@100; RSVQAxBEN 81,09 | MIT | Hugging Face (sannara/SPEXT) |
| Llama3-MS-CLIP | no disponible | multiespectral (Sentinel-2) | retrieval 42,79 mAP@100; RSVQAxBEN 77,03 | no disponible | citado en el paper |
| OpenCLIP L/14 | no disponible (ViT-L) | RGB | retrieval 38,16 mAP@100 | no disponible | disponible publicamente |
| RemoteCLIP | no disponible | RGB | retrieval 27,01 mAP@100 | no disponible | disponible publicamente |
| Llama3-RGB-CLIP | no disponible | RGB | retrieval 35,72 mAP@100 | no disponible | citado en el paper |

SPEXT supera a todas las alternativas citadas en recuperacion zero-shot y en grounding VLM, con un encoder de solo 87,5 M de parametros y licencia MIT permisiva.

## Limitaciones y advertencias

- Entrada rigida: espera exactamente 10 bandas Sentinel-2 L2A a 10 m de resolucion y 128 x 128 px. Otros sensores opticos requieren adaptar las longitudes de onda de banda y hacer fine-tuning (el paper lo demuestra con Landsat).
- Sesgo de dominio: entrenado exclusivamente con datos Sentinel-2 y fMoW-Sentinel; el rendimiento fuera de esos dominios geograficos o temporales no esta caracterizado en la informacion disponible.
- Sin series temporales: el modelo ve fechas individuales, no secuencias temporales, lo que limita tareas de cambio multitemporal.
- Riesgo de alucinacion en grounding: al integrarse en VLMs (Qwen3-VL-8B-Instruct), las respuestas generadas pueden contener errores aunque el encoder sea preciso; la evaluacion reportada es sobre RSVQAxBEN con un adaptador entrenado.
- Dependencia de Qwen3-Embedding-0.6B: el token de alineamiento vive en el espacio de ese modelo concreto; cambiar el modelo de texto invalida la recuperacion zero-shot.
- Licencia MIT: permisiva para uso comercial, pero sin garantias explicitas de idoneidad para aplicaciones criticas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de terceros limitado; la documentacion de cuantizacion y despliegue en produccion es escasa.
- Preprocesado sensible: los datos de entrada deben incluir el offset +1000 de L2A antes de normalizar con `S2_MEAN` y `S2_STD`; omitirlo degrada la salida sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/sannara/SPEXT
- Paper (NeurIPS 2026, PDF): https://openreview.net/pdf/ac94f147431c0e361ee357576e8cb17d9d0b69f3.pdf
- Codigo: https://github.com/Sannaraek/SPEXT
- Quickstart: https://github.com/Sannaraek/SPEXT#quickstart
- Modelo de texto asociado (Qwen3-Embedding-0.6B): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset SSL4EO-S12 v1.1: https://huggingface.co/datasets/embed2scale/SSL4EO-S12-v1.1
- Dataset de captiones Llama3-SSL4EO-S12-v1.1: https://huggingface.co/datasets/ibm-esa-geospatial/Llama3-SSL4EO-S12-v1.1-captions
- Dataset fMoW-Sentinel: https://purl.stanford.edu/vg497cb6002
