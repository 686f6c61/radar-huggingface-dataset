# vixj/VCR

## Resumen

VCR (Learning Predictive Visuomotor Coordination) es un modelo de predicción de movimiento visuomotor entrenado sobre el conjunto de datos EgoExo4D, desarrollado por el autor vixj (VJWQ) y presentado en CVPR 2026 Findings. El modelo pronostica 10 pasos futuros a 10 fps de pose de cabeza, punto final de mirada 3D y articulaciones del tren superior a partir de 10 pasos observados y 4 fotogramas egocéntricos. No es un modelo de lenguaje: es un modelo de difusión especializado en visión egocéntrica y forecasting de movimiento.

Su relevancia radica en la combinación de predicción de coordinación visuomotora (cabeza, mirada y cuerpo) en un único modelo de difusión, lo que lo hace útil para investigación en realidad aumentada, robótica asistencial y análisis de comportamiento humano en primera persona. El repositorio pesa 0,8 GB y contiene un único checkpoint `vcr.pth` con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para forecasting visuomotor (egocentric vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: 10 pasos observados y 4 fotogramas egocentricos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`vcr.pth`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de difusión para generar trayectorias futuras de movimiento visuomotor. A partir de una ventana de observación de 10 pasos temporales y 4 fotogramas egocéntricos, predice 10 pasos futuros a una frecuencia de 10 fps para tres modalidades simultáneas: pose de cabeza (posición y rotación), punto final de mirada 3D y articulaciones del tren superior (upper-body joints). El entrenamiento se realizó sobre EgoExo4D, un conjunto de datos de visión egocéntrica y exocéntrica con anotaciones de movimiento humano.

La innovación principal es la predicción conjunta y coordinada de cabeza, mirada y cuerpo en un mismo modelo generativo, en lugar de tratar cada modalidad por separado. El repositorio incluye el script `evaluate.py` y los pesos `vcr.pth`; los detalles completos de la arquitectura, el número de parámetros y el esquema de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada y deben consultarse en el paper (arXiv:2503.23300) o en el repositorio de código.

## Capacidades

- Predicción de 10 pasos futuros a 10 fps de pose de cabeza (posición y rotación).
- Predicción del punto final de mirada 3D (gaze endpoint).
- Predicción de articulaciones del tren superior (upper-body joints).
- Forecasting de movimiento visuomotor condicionado a 10 pasos observados y 4 fotogramas egocéntricos.
- Generación mediante difusión (múltiples muestras plausibles de trayectorias futuras).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, tool calling ni agentes.
- Capacidades multilingües: no aplica (modelo no lingüístico).

## Casos de uso

- Investigación en realidad aumentada: el modelo puede anticipar hacia dónde mirará y cómo moverá la cabeza el usuario en los próximos segundos, permitiendo precargar o pre-renderizar contenido AR antes de que el usuario gire la vista.
- Robótica asistencial y prótesis: predecir la trayectoria de la mirada y del tren superior a partir de observaciones egocéntricas permite a un asistente robótico anticipar la intención del usuario y planificar movimientos cooperativos.
- Análisis de comportamiento humano en primera persona: los investigadores pueden usar las predicciones de pose de cabeza, mirada y articulaciones para estudiar patrones de coordinación visuomotora en tareas de manipulación.
- Evaluación de modelos de visión egocéntrica: el checkpoint sirve como baseline reproducible sobre el split de test de EgoExo4D (5.126 muestras) para comparar nuevos métodos de forecasting.
- Sistemas de captura de movimiento simplificados: a partir de vídeo egocéntrico y 4 fotogramas, el modelo estima trayectorias futuras de articulaciones del tren superior, útil en animación o teleoperación.
- Detección temprana de fatiga o distracción: la predicción de la dinámica de la mirada y la cabeza puede integrarse en sistemas de monitorización de atención en entornos industriales o de conducción.
- Generación de datos sintéticos de movimiento: las muestras de difusión permiten aumentar datasets de visión egocéntrica con trayectorias plausibles para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados en el split de test de EgoExo4D (5.126 muestras):

| Metrica | Valor |
|---|---|
| PA-MPJPE (mm) | 59 |
| Head Pos. (mm) | 106 |
| Gaze Pos. (mm) | 124 |
| Hand Pos. (mm) | 188 |
| Head Rot. (deg) | 13,2 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint ocupa 0,8 GB en disco, por lo que la inferencia es viable en GPUs de gama media, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible; por el tamaño del checkpoint (0,8 GB) es probable que quepa en GPUs consumer como RTX 3060/4060 o superiores, aunque no hay confirmación oficial.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño del repositorio, pero no confirmado en la documentación.
- Opciones de despliegue: el repositorio oficial proporciona un script `evaluate.py` para PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de forecasting visuomotor egocéntrico y no se han encontrado alternativas con datos verificables en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en visión egocéntrica y forecasting de movimiento: no es un modelo de lenguaje ni sirve para tareas de texto, código o razonamiento.
- Entrenado exclusivamente sobre EgoExo4D: el rendimiento fuera de la distribución de ese dataset (otras cámaras, entornos o dominios) no está garantizado.
- Los errores de predicción son notables: 188 mm en posición de mano y 124 mm en mirada, lo que limita su uso en aplicaciones que requieran precisión milimétrica.
- No se especifican sesgos demográficos ni de dominio; al entrenarse con un dataset concreto, puede heredar los sesgos de EgoExo4D.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; la madurez y el mantenimiento del proyecto no están contrastados.
- Requiere preparación de datos específica según el repositorio de código; no es un modelo plug-and-play.
- No se dispone de información sobre cuantización ni despliegue en formatos alternativos (GGUF, ONNX, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/vixj/VCR
- Repositorio de código: https://github.com/VJWQ/VCR
- Página del proyecto: https://vjwq.github.io/VCR/
- Paper (arXiv): https://arxiv.org/abs/2503.23300
