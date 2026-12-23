# weikaih/WildTrack3D

## Resumen

WildTrack3D es un modelo de vision por computador para seguimiento y deteccion de objetos en 3D con metricas reales a partir de video o de una sola imagen. Lo desarrollan investigadores de la Universidad de Washington, NVIDIA, Cornell, UNC-Chapel Hill y el Allen Institute for AI, y se publica bajo el identificador `weikaih/WildTrack3D` en Hugging Face con el pipeline `object-detection`.

El modelo resuelve un problema concreto: dado un video, el usuario dibuja una caja 2D sobre un objeto en el fotograma donde aparece por primera vez y el modelo devuelve, para cada fotograma, la mascara del objeto y una caja 3D metrica (centro, tamano y rotacion). Funciona solo con RGB o con RGB-D cuando hay sensor de profundidad. Los mismos pesos permiten detectar objetos en 3D en una unica imagen usando prompts de texto, caja o punto.

Es relevante porque unifica en un solo modelo tres tareas que normalmente requieren pipelines separados (segmentacion, estimacion de profundidad y levantamiento a caja 3D), con 1.280 millones de parametros totales y una memoria 3D de 8 fotogramas que estabiliza las cajas ante movimiento y oclusion. El checkpoint publicado ocupa 5,13 GB y el repositorio completo 18,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: tracker SAM 3.1 + estimador de profundidad LingBot-Depth + cabeza 3D con memoria temporal de 8 fotogramas |
| Parametros totales | 1,28 mil millones (1.28B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; memoria temporal de 8 fotogramas y clips de 16 fotogramas en la etapa de contexto largo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; prompts de texto en el detector de imagen) |
| Licencia | SAM License (`sam-license`, `license: other`) |
| Formato de pesos | Checkpoints PyTorch `.ckpt` (`model.ckpt`, `stages/video_stage.ckpt`, `stages/image_stage.ckpt`, `stages/head_init.ckpt`) |

## Arquitectura y entrenamiento

WildTrack3D combina tres componentes en un unico pipeline. Un tracker basado en SAM 3.1 sigue al objeto a lo largo del video; LingBot-Depth aporta la geometria (profundidad) necesaria para levantar la deteccion al espacio 3D; y una cabeza 3D convierte cada objeto seguido en una caja 3D metrica. La memoria 3D almacena los tokens de caja, apariencia y puntos de los ultimos 8 fotogramas, lo que mantiene estable la caja 3D durante el movimiento y las oclusiones. El total son 1,28B de parametros.

El entrenamiento se organiza en etapas encadenadas. La etapa de imagen entrena 12 epocas de deteccion 3D en imagen unica partiendo de SAM 3.1 y LingBot-Depth (checkpoint de 4,80 GB). La etapa de video entrena 8 epocas sobre clips de 8 fotogramas partiendo de la etapa de imagen y de una inicializacion de cabeza de 3,74 GB. La etapa de contexto largo anade 1 epoca sobre clips de 16 fotogramas. El checkpoint publicado (`model.ckpt`, 5,13 GB) corresponde a una receta mas larga que la del paper: 8 epocas de la etapa de video en lugar de 4, seguidas de 1 epoca con clips de 16 fotogramas. Los datos de entrenamiento provienen del dataset `weikaih/WildTrack3D-2M`, con 238.000 videos segun la insignia de la model card. No se detalla en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset.

## Capacidades

- Seguimiento de objetos en 3D a lo largo de video con cajas 3D metricas (centro, tamano y rotacion) por fotograma.
- Segmentacion de mascara del objeto seguido en cada fotograma.
- Deteccion 3D en imagen unica con prompts de texto, caja o punto, con la interfaz de WildDet3D.
- Funcionamiento solo con RGB y modo RGB-D cuando hay sensor de profundidad.
- Memoria temporal de 8 fotogramas para estabilidad ante movimiento y oclusion.
- Procesamiento de clips de 16 fotogramas en la etapa de contexto largo.
- Entrada de camara intrinseca `K` y tasa de fotogramas `fps` en la API de seguimiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Robotica de manipulacion: el modelo devuelve cajas 3D metricas de objetos seguidos en video RGB o RGB-D, lo que permite a un brazo robotico localizar y seguir piezas en el espacio de trabajo sin pipeline separado de profundidad.
- Vehiculos autonomos y conduccion: la evaluacion del paper incluye videos de conduccion; el seguimiento 3D con cajas metricas sirve para estimar posicion y tamano de vehiculos y peatones en la escena.
- Video egocentrico (wearables y gafas): el paper evalua videos egocentricos; el modelo puede seguir objetos manipulados por el usuario con una sola caja 2D inicial en el primer fotograma.
- Deteccion 3D en imagen unica para inventario o escenas estaticas: con prompts de texto como "chair" o "mug" se obtienen cajas 3D sin necesidad de video, util para catalogacion de espacios.
- Analisis de video en el wild (camaras no calibradas o entornos no controlados): los resultados del paper en 4 datasets no vistos (31,3 de AUC 3D en RGB) indican generalizacion a dominios no vistos.
- Anotacion y generacion de datos 3D: el modelo puede acelerar el etiquetado de cajas 3D y mascaras en videos, dado que el dataset WildTrack3D-2M se construyo en esa linea.
- Realidad aumentada: la caja 3D metrica por fotograma permite anclar contenido virtual a objetos reales seguidos en video.

## Benchmarks y rendimiento

Resultados del paper en 11 benchmarks de video (7 vistos y 4 no vistos, 7.625 videos), metrica AUC 3D. Las cifras corresponden al modelo del paper (etapa de video tras 4 epocas).

| Entrada | Modelo | Vistos (7) | No vistos (4) | Todos (11) |
|---|---|---|---|---|
| RGB | SAM 3.1 + WildDet3D (por fotograma) | 10,9 | 25,5 | 16,2 |
| RGB | SAM 3.1 + MoGe-2 lifting | 13,0 | 13,4 | 13,1 |
| RGB | WildTrack3D | 25,4 | 31,3 | 27,5 |
| RGB-D | SAM 3.1 + WildDet3D (por fotograma) | 15,2 | 28,0 | 19,9 |
| RGB-D | SAM 3.1 + depth lifting | 26,6 | 30,5 | 28,0 |
| RGB-D | WildTrack3D | 37,4 | 49,0 | 41,6 |

No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros), al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint publicado pesa 5,13 GB en disco y el modelo tiene 1,28B de parametros, por lo que la inferencia en precision completa ronda los 5-6 GB de pesos mas activaciones y memoria de video.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, cabria en GPUs consumer de 8-12 GB en adelante, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente si en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no esta confirmado por el autor.
- Opciones de despliegue: el codigo oficial es el repositorio `weikaih04/wildtrack3d` en GitHub, con carga via `huggingface_hub.hf_hub_download` y la clase `WildTrack3D`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Rendimiento (AUC 3D, todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WildTrack3D | 1,28B | Memoria de 8 fotogramas; clips de 16 fotogramas | 27,5 (RGB) / 41,6 (RGB-D) | SAM License | Hugging Face, GitHub, HF Space |
| SAM 3.1 + WildDet3D (por fotograma) | no disponible | Sin memoria temporal | 16,2 (RGB) / 19,9 (RGB-D) | SAM License (SAM 3) | GitHub de WildDet3D (AllenAI) |
| SAM 3.1 + MoGe-2 lifting | no disponible | Sin memoria temporal | 13,1 (RGB) | no disponible | no disponible |
| SAM 3.1 + depth lifting | no disponible | Sin memoria temporal | 28,0 (RGB-D) | SAM License (SAM 3) | no disponible |

La comparativa se limita a las lineas base evaluadas en el propio paper; no se dispone de datos de otros trackers 3D externos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia SAM License: no es una licencia permisiva estandar; hay que revisar sus terminos antes de uso comercial, ya que los pesos derivan de SAM 3 y LingBot-Depth.
- Riesgo de alucinacion geometrica: la caja 3D se estima a partir de profundidad monocular en modo RGB, por lo que la escala metrica puede degradarse en escenas sin referencias.
- Dependencia de la caja 2D inicial: el seguimiento en video requiere que el usuario dibuje una caja en el fotograma donde aparece el objeto; no hay inicializacion automatica documentada.
- Memoria temporal limitada a 8 fotogramas: oclusiones largas o reapariciones tras muchos fotogramas pueden romper el seguimiento.
- Rendimiento inferior en datasets vistos (25,4 en RGB) frente a no vistos (31,3), lo que sugiere sensibilidad al dominio de entrenamiento.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; los prompts de texto solo aplican al detector de imagen unica.
- Idiomas soportados no disponibles; el vocabulario de prompts de texto no esta documentado.
- El repositorio ocupa 18,8 GB por incluir varios checkpoints de etapa; el uso en produccion debe descargar solo `model.ckpt` (5,13 GB).
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/weikaih/WildTrack3D
- Dataset: https://huggingface.co/datasets/weikaih/WildTrack3D-2M
- Paper (arXiv): https://arxiv.org/abs/2612.12963
- HF Paper: https://huggingface.co/papers/2612.12963
- Codigo (GitHub): https://github.com/weikaih04/wildtrack3d
- Demo (HF Space): https://huggingface.co/spaces/weikaih/WildTrack3D
- Pagina del proyecto: https://weikaih04.github.io/wildtrack3d/
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- SAM 3: https://github.com/facebookresearch/sam3
- LingBot-Depth: https://github.com/Robbyant/lingbot-depth
- WildDet3D: https://github.com/allenai/WildDet3D
