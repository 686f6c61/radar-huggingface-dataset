# nvidia/scenefields

## Resumen

SceneFields (scenefields-model-v1) es un modelo de percepción compartida desarrollado por NVIDIA para tareas de visión por computador en robótica. Combina en una única red la estimación de disparidad estéreo, la detección de objetos, la segmentación de instancias y la detección y segmentación de robots, todo ello a partir de pares de imágenes RGB estéreo rectificadas. El objetivo es sustituir la pila habitual de modelos independientes por un backbone compartido que genere mapas 3D calibrados de forma coherente.

El modelo tiene 11,96 millones de parámetros y emplea una arquitectura híbrida CNN-Transformer con refinamiento estéreo mediante GRU convolucional, cabezas de detección estilo CenterNet y decodificadores de segmentación por región de interés. Procesa imágenes de 1280 × 720 píxeles y está pensado para integrarse en pipelines de percepción y mapeo robótico, con despliegue optimizado vía TensorRT sobre hardware NVIDIA (Ampere, Hopper, Blackwell, Lovelace y Jetson).

Su relevancia actual radica en que unifica varias tareas de percepción robótica en un solo modelo compacto (menos de 12M de parámetros) con licencia abierta de NVIDIA para uso comercial y no comercial, lo que facilita su despliegue en plataformas embebidas como Jetson.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN + Transformer + red recurrente (GRU convolucional para refinamiento estéreo) |
| Parametros totales | 11,96 M (1,1957133 × 10^7) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa imágenes de 1280 × 720 sin tokenización de texto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin entrada de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | No disponible (checkpoint para PyTorch / TensorRT) |

## Arquitectura y entrenamiento

SceneFields v1 se basa en un backbone compartido CNN-Transformer que procesa pares de imágenes estéreo. Las características de la imagen izquierda alimentan un adaptador RGB superficial y una rama de segmentación. La estimación de profundidad se realiza mediante disparidad estéreo con refinamiento por GRU convolucional, mientras que la detección de objetos y robots utiliza cabezas estilo CenterNet y decodificadores de segmentación por ROI. El modelo incluye nueve cabezas de robot y está diseñado para generar mapas 3D calibrados a partir de imágenes estéreo.

El entrenamiento utilizó aproximadamente 1,76 millones de imágenes de NVIDIA, con recopilación y etiquetado híbridos (automático y sintético). No se especifica el número de tokens (no aplica al ser un modelo de visión) ni si hubo fases de RLHF o DPO. La innovación técnica principal es la unificación de múltiples tareas de percepción (disparidad, detección, segmentación de objetos y robots) en un único backbone compartido de tamaño reducido, con refinamiento recurrente para la profundidad estéreo.

## Capacidades

- Estimación de disparidad estéreo y profundidad métrica calibrada a partir de pares de imágenes RGB rectificadas.
- Detección de objetos con cajas delimitadoras normalizadas y puntuaciones de confianza (hasta 24 instancias por imagen).
- Segmentación de instancias de objetos mediante máscaras ROI de 56 × 56 píxeles.
- Detección y segmentación de robots (una ROI por imagen, máscara de 256 × 256 píxeles).
- Generación de mapas 3D calibrados cuando se proporcionan intrínsecos de cámara y línea base estéreo en metros.
- Procesamiento de vídeo mediante pares estéreo sucesivos independientes (sin ventana de contexto temporal).
- Entrada opcional de máscara binaria previa de soporte de esfera de robot (B × H/2 × W/2).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Navegación robótica en interiores: el modelo genera mapas de profundidad métrica calibrados a partir de pares estéreo, lo que permite a un robot móvil construir mapas de ocupación y planificar trayectorias evitando obstáculos con una única pasada de inferencia.
- Detección y seguimiento de robots colaborativos: las nueve cabezas de robot y la ROI de 256 × 256 permiten identificar y segmentar robots en el entorno de trabajo, útil en células de fabricación donde conviven operarios y robots.
- Segmentación de instancias para manipulación: las máscaras ROI de 56 × 56 y las cajas normalizadas facilitan la localización de objetos para tareas de pick-and-place en brazos robóticos.
- Percepción embebida en Jetson: con 11,96 M de parámetros y despliegue vía TensorRT, el modelo cabe en plataformas NVIDIA Jetson para drones o robots autónomos con recursos limitados.
- Mapeo 3D en vehículos autónomos de interior: la combinación de disparidad estéreo y detección de objetos permite generar nubes de puntos calibradas y mapas semánticos en almacenes o túneles.
- Análisis de vídeo estéreo en tiempo real: al procesar pares sucesivos de forma independiente, el modelo se integra en pipelines de vídeo para monitorización de espacios con presencia de robots.
- Investigación en percepción unificada: sirve como referencia para estudiar el rendimiento de backbones compartidos frente a modelos especializados en tareas de visión robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 11,96 M de parámetros, el peso del modelo en FP32 ronda los 48 MB, por lo que la VRAM necesaria es reducida (el grueso corresponde a las activaciones de las imágenes de 1280 × 720).
- GPU recomendadas: arquitecturas NVIDIA Ampere, Hopper, Blackwell, Lovelace y Jetson (según la model card).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA con soporte CUDA; no se especifican modelos concretos.
- Opciones de despliegue: TensorRT (motor de ejecución oficial) y PyTorch con la clase `SharedPredictor` en dispositivo CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.
- Sistemas operativos soportados: Linux y Linux 4 Tegra.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia cualitativa, SceneFields comparte categoría con modelos de profundidad estéreo y segmentación robótica como RAFT-Stereo o Mask R-CNN, pero no se han aportado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SceneFields v1 | 11,96 M | No aplica (imagen 1280 × 720) | NVIDIA Open Model License | Hugging Face (nvidia/scenefields) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, por lo que no tiene capacidades de razonamiento lingüístico, tool calling ni agentes.
- Requiere calibración de cámara (intrínsecos y línea base estéreo en metros) para convertir disparidad en profundidad métrica; sin ella solo se obtiene disparidad en píxeles.
- Las imágenes de entrada deben ser pares estéreo rectificados y sincronizados de 1280 × 720; resoluciones distintas requieren adaptación.
- Capacidad de detección limitada a 24 instancias de objeto y una ROI de robot por imagen.
- Sin contexto temporal: procesa cada par estéreo de forma independiente, lo que puede afectar a la coherencia en vídeo.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia NVIDIA Open Model License permite uso comercial y no comercial, pero conviene revisar sus términos completos antes de desplegar en producción.
- El modelo está optimizado para hardware NVIDIA; el rendimiento en CPU u otras aceleradoras no está documentado.
- Se recomienda validación adicional con datos específicos del caso de uso siguiendo la metodología V-model antes de desplegar en sistemas críticos.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/scenefields
- Página de investigación: https://research.nvidia.com/labs/lpr/scenefields/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/content/dam/en-zz/Solutions/license-agreements/enterprise-software/nvidia-open-model-license-agreements-24-10-2025.pdf
