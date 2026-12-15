# weikaih/WildTrack3D-paper

## Resumen

WildTrack3D es un modelo de visión por computador desarrollado por investigadores de la University of Washington, NVIDIA, Cornell University, UNC-Chapel Hill y el Allen Institute for AI, orientado al seguimiento de objetos en 3D con métrica real (centro, tamaño y rotación) a partir de un único vídeo. El modelo combina un tracker basado en SAM 3.1, un estimador de profundidad denominado LingBot-Depth y una cabeza 3D que eleva cada objeto seguido a una caja 3D métrica, todo ello con 1.28B parámetros totales.

El repositorio `weikaih/WildTrack3D-paper` contiene los pesos exactos evaluados en el artículo (etapa de vídeo tras 4 épocas, solo `model.ckpt`). Los autores recomiendan para uso práctico el repositorio `weikaih/WildTrack3D`, entrenado más tiempo y con clips de 16 fotogramas. El modelo es relevante porque aborda el tracking 3D métrico "in the wild" (vídeos de conducción, egocéntricos, robótica) sin necesidad de sensores de profundidad, aunque también acepta RGB-D cuando está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: tracker SAM 3.1 + estimador de profundidad LingBot-Depth + cabeza 3D con memoria 3D de 8 fotogramas |
| Parametros totales | 1.28B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria temporal de 8 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | SAM License (license: other, sam-license) |
| Formato de pesos | checkpoint PyTorch (`model.ckpt`, weights only); repo de 5.1 GB |

## Arquitectura y entrenamiento

WildTrack3D integra tres componentes en un único modelo: un tracker SAM 3.1 que sigue al objeto a lo largo del vídeo a partir de una caja 2D inicial dibujada en el primer fotograma donde aparece; LingBot-Depth, que aporta la geometría de profundidad; y una cabeza 3D que eleva cada objeto seguido a una caja 3D métrica (centro, tamaño y rotación). El modelo incorpora una memoria 3D que retiene los tokens de caja, apariencia y puntos de los últimos 8 fotogramas para mantener estable la caja 3D durante movimiento y oclusiones. El total de parámetros es 1.28B.

El repositorio `WildTrack3D-paper` corresponde a la etapa de vídeo tras 4 épocas de entrenamiento. Los autores indican que el modelo recomendado para uso está entrenado más tiempo y sobre clips de 16 fotogramas. Los detalles concretos sobre número de tokens de entrenamiento, composición del dataset (más allá de la referencia al dataset `weikaih/WildTrack3D-2M` con 238K vídeos) y si hubo RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Seguimiento de objetos en 3D con caja métrica (centro, tamaño, rotación) a lo largo de un vídeo a partir de una caja 2D inicial.
- Detección de objetos en 3D en una sola imagen con prompts de texto, caja o punto, usando la interfaz de WildDet3D.
- Funcionamiento con entrada RGB sola o con RGB-D cuando hay sensor de profundidad.
- Generación de máscaras de segmentación por objeto seguido.
- Memoria temporal de 8 fotogramas para robustez frente a oclusión y movimiento.
- Aplicable a vídeos "in the wild": conducción, egocéntricos, robótica.
- Soporte de prompts multimodales (texto, caja, punto) para la etapa de detección en imagen única.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni razonamiento simbólico.

## Casos de uso

- Robótica móvil: el modelo puede estimar la posición y orientación 3D de objetos del entorno a partir de la cámara RGB del robot, usando la caja 2D inicial como prompt y manteniendo la caja 3D estable gracias a la memoria de 8 fotogramas, lo que facilita planificación de agarre y evitación de obstáculos.
- Conducción autónoma y análisis de tráfico: seguimiento métrico de vehículos y peatones en vídeos de dashcam con RGB sola, permitiendo estimar distancias y trayectorias sin depender de LiDAR.
- Vídeos egocéntricos (gafas inteligentes): seguimiento de manos y objetos manipulados con cajas 3D métricas para analizar interacciones y actividad del usuario.
- Análisis de vídeo en robótica de manipulación: combinando RGB-D cuando hay sensor de profundidad, el modelo alcanza 41.6 de 3D AUC global, adecuado para tareas de pick-and-place con estimación de pose 6-DoF aproximada.
- Detección 3D en imagen única para inventario o inspección: usando prompts de texto o punto con la interfaz WildDet3D, se pueden localizar objetos en 3D en una sola foto, útil en inspección industrial o logística.
- Investigación en visión 3D: el modelo y el dataset WildTrack3D-2M (238K vídeos) sirven como base para experimentos de tracking 3D métrico y para comparar métodos de lifting de profundidad frente a tracking directo.
- Anonimización o monitorización de espacios: seguimiento de personas en 3D en vídeos de vigilancia para conteo y análisis de trayectorias, con la cautela de la licencia SAM.

## Benchmarks y rendimiento

3D AUC en los 11 benchmarks de vídeo del artículo (7 datasets vistos y 4 no vistos, 7.625 vídeos):

| Entrada | Modelo | Vistos (7) | No vistos (4) | Todos (11) |
|---|---|---|---|---|
| RGB | SAM 3.1 + WildDet3D (por fotograma) | 10.9 | 25.5 | 16.2 |
| RGB | SAM 3.1 + MoGe-2 lifting | 13.0 | 13.4 | 13.1 |
| RGB | WildTrack3D | 25.4 | 31.3 | 27.5 |
| RGB-D | SAM 3.1 + WildDet3D (por fotograma) | 15.2 | 28.0 | 19.9 |
| RGB-D | SAM 3.1 + depth lifting | 26.6 | 30.5 | 28.0 |
| RGB-D | WildTrack3D | 37.4 | 49.0 | 41.6 |

Los resultados corresponden al modelo del artículo (`weikaih/WildTrack3D-paper`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.28B parámetros, en FP16 rondaría los 2.5-3 GB de pesos más memoria de activaciones y del tracker SAM 3.1 subyacente, por lo que se recomienda al menos 8-12 GB en la práctica.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3090/4090, y en datacenter A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3090/4090 y similares), aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: el quickstart oficial usa `huggingface_hub` y la librería `wilddet3d` (clase `WildTrack3D`), cargando `model.ckpt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / memoria | 3D AUC (RGB, todos) | 3D AUC (RGB-D, todos) | Licencia |
|---|---|---|---|---|---|
| WildTrack3D | 1.28B | Memoria 3D de 8 fotogramas | 27.5 | 41.6 | SAM License |
| SAM 3.1 + WildDet3D (por fotograma) | no disponible | Sin memoria temporal | 16.2 | 19.9 | SAM License |
| SAM 3.1 + MoGe-2 lifting | no disponible | Sin memoria temporal | 13.1 | no disponible | SAM License |
| SAM 3.1 + depth lifting | no disponible | Sin memoria temporal | no disponible | 28.0 | SAM License |

## Limitaciones y advertencias

- Licencia SAM License con cláusulas específicas (no es una licencia permisiva estándar); revisar restricciones de uso comercial antes de desplegar en producción.
- Este repositorio contiene solo la etapa de vídeo tras 4 épocas; los autores recomiendan `weikaih/WildTrack3D` para uso real, por lo que el rendimiento en producción puede diferir del aquí evaluado.
- Depende de una caja 2D inicial en el primer fotograma donde aparece el objeto; errores en esa inicialización pueden propagarse.
- Memoria temporal limitada a 8 fotogramas: oclusiones largas o reapariciones tras ausencias prolongadas pueden degradar el seguimiento.
- Riesgo de alucinación geométrica en profundidad estimada cuando solo hay RGB, especialmente en escenas con poca textura o iluminación adversa.
- No es un modelo lingüístico: no soporta instrucciones en lenguaje natural más allá de los prompts de texto de la interfaz WildDet3D.
- No se han publicado datos de sesgo, latencia ni cuantización en la información disponible.
- El checkpoint es solo de pesos (`model.ckpt`); requiere el código de `wilddet3d` para ejecutarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/weikaih/WildTrack3D-paper
- Repositorio recomendado: https://huggingface.co/weikaih/WildTrack3D
- Dataset: https://huggingface.co/datasets/weikaih/WildTrack3D-2M
- Página del proyecto: https://weikaih04.github.io/wildtrack3d/
- arXiv: https://arxiv.org/abs/2612.12963
- HF Paper: https://huggingface.co/papers/2612.12963
- Código: https://github.com/weikaih04/wildtrack3d
- Demo: https://huggingface.co/spaces/weikaih/WildTrack3D
- Licencia SAM 3: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- WildDet3D: https://github.com/allenai/WildDet3D
- LingBot-Depth: https://github.com/Robbyant/lingbot-depth
