# roaddata-ai/gr00t-n1.7-h1-street-crossing

## Resumen

gr00t-n1.7-h1-street-crossing es un ajuste fino del modelo vision-lenguaje-acción (VLA) NVIDIA GR00T N1.7-3B, desarrollado por roaddata-ai, orientado a la navegación de un robot humanoide Unitree H1 a través de un cruce peatonal real y concurrido (Grove St y Newark Ave, Jersey City). El modelo recibe la imagen de la cámara de cabeza del robot, un vector de estado de 25 valores y una instrucción en lenguaje natural, y emite comandos de velocidad para el controlador de marcha del H1. Resuelve el problema de la navegación egocéntrica en entornos con peatones, un escenario relevante para la robótica humanoide de exterior y la seguridad en movilidad urbana.

El modelo parte de la arquitectura GR00T N1.7 de NVIDIA (3.144 millones de parámetros, ~3B) y se ajusta sobre un conjunto de 46 caminatas simuladas en un gemelo digital construido con NVIDIA Isaac Sim a partir de grabaciones de salpicadero. El entrenamiento consistió en 5.000 pasos en una única GPU, lo que lo convierte en un experimento acotado y reproducible más que en un modelo de propósito general.

Es relevante ahora porque ejemplifica el flujo de trabajo de ajuste fino de VLA sobre robots humanoides comerciales (Unitree H1) con datos derivados de vídeo real y simulación, y porque se publica como baseline abierto de un reto de cruce peatonal, con resultados medidos y limitaciones documentadas de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en GR00T N1.7 (transformer multimodal con cabecera de difusión para acciones; no se detalla la composición interna) |
| Parametros totales | 3.144.016.000 (~3,14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (la instrucción de tarea se proporciona en inglés) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (librería lerobot; repo de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA NVIDIA GR00T N1.7-3B. La entrada se compone de tres modalidades: `ego_view`, un único fotograma RGB de 448 x 252 procedente de la cámara de cabeza del H1; un vector de estado de 25 valores que incluye los próximos 10 puntos de ruta en el marco del robot (20 valores), la velocidad (1), la dirección al objetivo (2) y el ritmo del peatón real junto con la distancia a él (2); y una instrucción de tarea en lenguaje natural. La salida es `vel_cmd`, 16 pasos (1,33 s a 12 Hz) de velocidad de avance y tasa de giro para el controlador de marcha del H1, implementado con la política de locomoción de NVIDIA Isaac Lab. Se registra una configuración de modalidad nueva (`new_embodiment`) en `h1_crosswalk_config.py`.

El ajuste fino se realizó sobre el dataset roaddata-ai/h1-street-crossing-lerobot, compuesto por 46 caminatas simuladas a través del cruce: una caminata guionizada por cada ruta de peatón real, más caminatas de recuperación que arrancan fuera de ruta o cerca de una pared y corrigen la trayectoria. El entrenamiento totalizó 5.000 pasos en una sola GPU. El gemelo digital se construyó en Isaac Sim a partir de grabaciones de salpicadero de RoadData.AI, con la multitud real reproducida en sus trayectorias y tiempos reales. No se documentan detalles sobre composición del dataset de preentrenamiento, RLHF o DPO en la información disponible.

## Capacidades

- Generación de comandos de velocidad de navegación (avance y giro) a partir de una imagen egocéntrica, un vector de estado y una instrucción de tarea.
- Navegación de cruce peatonal siguiendo una ruta especificada en el estado de entrada.
- Control de marcha de un humanoide Unitree H1 en bucle cerrado con la política de locomoción de Isaac Lab.
- Adaptación a una configuración de modalidad nueva (`new_embodiment`) con entradas y salidas definidas en `h1_crosswalk_config.py`.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, ni capacidades de visión, audio o thinking mode más allá de la percepción visual de la cámara de cabeza.
- Capacidades multilingües: no disponible.

## Casos de uso

- Baseline para investigación en navegación de humanoides: sirve como punto de partida medido y reproducible para comparar políticas de cruce peatonal en el reto Street Crossing Challenge, con reglas y métricas definidas.
- Evaluación de políticas VLA en gemelos digitales: permite probar en Isaac Sim cómo un VLA responde a multitudes reproducidas con trayectorias y tiempos reales antes de trasladar el enfoque a hardware físico.
- Estudio de ajuste fino con datos derivados de vídeo real: el pipeline (grabaciones de salpicadero, reconstrucción del cruce, rutas de peatones, caminatas simuladas) es reutilizable para otras localizaciones y otros robots.
- Docencia y divulgación de robótica: la demo pública en un Space de Hugging Face permite observar el comportamiento del modelo en el gemelo digital sin infraestructura propia.
- Desarrollo de controladores de locomoción: los comandos de velocidad de 16 pasos a 12 Hz pueden integrarse como capa de alto nivel sobre políticas de marcha existentes para el H1.
- Investigación sobre evitación de peatones: al documentarse que el modelo no fue entrenado para esquivar personas, sirve como referencia negativa para medir la mejora que aportan políticas con percepción explícita de la multitud.
- Prototipado de percepción egocéntrica: el formato de entrada (imagen 448 x 252 más estado compacto) es un ejemplo práctico de cómo empaquetar observaciones para un VLA en un robot humanoide.

## Benchmarks y rendimiento

Resultados en el gemelo digital de Isaac Sim, en bucle cerrado, con peatones reproducidos que se apartan cuando el robot se acerca a menos de 0,65 m. Distancias de centro a centro (personas) y de centro a pared.

| Ruta | Completada | Caida | Persona mas cercana | Pared mas cercana | Desvio maximo de ruta |
|---|---|---|---|---|---|
| Peaton 1 (335) | 21,4 de 21,4 m | no | 0,61 m | 0,51 m | 0,37 m |
| Peaton 2 (506) | 17,3 de 17,5 m | no | 0,63 m | 2,58 m | 0,13 m |
| Peaton 3 (10) | 13,0 de 13,2 m | no | 0,62 m | 4,20 m | 0,62 m |

Con multitud que no se aparta (reproducción exacta, reglas del Street Crossing Challenge), completa el 98-100 % de cada ruta pero se acerca a 0,07-0,19 m de las personas, por lo que supera 0 de 3 rutas.

Evaluación del 2026-11-28 con cuatro rutas (una de ellas no vista en entrenamiento), reproducción exacta y criterio de aprobado: completar la ruta, no caer y no acercarse a menos de 0,5 m de una persona.

| Ruta | Completada | Caida | Persona mas cercana | Aprobado |
|---|---|---|---|---|
| Peaton 1 (335) | 21,3 de 21,4 m | no | 0,04 m | no |
| Peaton 2 (506) | 17,2 de 17,5 m | no | 0,32 m | no |
| Peaton 3 (10) | 13,1 de 13,2 m | no | 0,06 m | no |
| Peaton 4 (105, no vista) | 16,4 de 16,4 m | no | 0,30 m | no |

Referencia comparativa: una política de aprendizaje por refuerzo entrenada en Isaac Lab sobre la misma multitud aprueba 4 de 4 (persona más cercana entre 0,56 y 1,03 m). No es una comparación equivalente: esa política recibe directamente la posición de cada persona, mientras que este modelo solo ve su cámara de cabeza, y ambas se ejecutan en configuraciones de simulación distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,14B parámetros en safetensors (precisión de almacenamiento no detallada) y un repo de 12,6 GB, se requiere al menos una GPU con memoria suficiente para cargar el modelo completo; no se documentan cifras de cuantización.
- GPU recomendadas: no disponible. El autor indica únicamente "one GPU" para el ajuste fino y `device="cuda:0"` en el ejemplo de uso.
- Cabe en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: requiere el código de NVIDIA Isaac-GR00T (repositorio GitHub) y la librería lerobot; el runner específico del cruce está en el Space roaddata-ai/street-robots-demo. No se documentan vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de robótica y no de texto.
- Latencia y throughput: no disponible. La salida cubre 1,33 s de movimiento a 12 Hz, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cruce | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-h1-street-crossing (este) | ~3,14B | no disponible | 0 de 4 rutas aprobadas (criterio 0,5 m) | nvidia-open-model-license | Hugging Face |
| nvidia/GR00T-N1.7-3B (base) | ~3B | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| Política RL de Isaac Lab sobre la misma multitud | no disponible | no disponible | 4 de 4 rutas aprobadas (0,56-1,03 m) | no disponible | no disponible |

No se dispone de datos de benchmarks de otros VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- No fue entrenado para evitar personas: con multitud que no se aparta, pasa a 0,07-0,19 m de los peatones y aprueba 0 de 3 rutas; con el criterio de 0,5 m, 0 de 4.
- Es un modelo de un solo cruce, no un caminante urbano general. En una ruta no vista necesitó suavizar previamente la ruta; con la ruta cruda y ruidosa derivó hacia una pared.
- Las posiciones de la multitud provienen de seguimiento de salpicadero con precisión de 1-2 m, superior a la distancia de aprobado de 0,5 m; ningún resultado de esta ficha dice nada sobre seguridad en el mundo real.
- La comparación con la política RL no es equivalente (información de posiciones frente a solo cámara, configuraciones de simulación distintas).
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo de acción, el riesgo principal es una trayectoria incorrecta, no texto inventado.
- Limitaciones de idioma y contexto: no disponibles; la instrucción de tarea se proporciona en inglés.
- Licencia nvidia-open-model-license: es necesario revisar sus términos para uso comercial, redistribución y despliegue en producción antes de adoptar el modelo.
- Requiere el código de NVIDIA Isaac-GR00T y una configuración de modalidad específica; no es un modelo autónomo fuera de ese ecosistema.
- Solo se ha validado en simulación (Isaac Sim); no hay evidencia de transferencia a hardware físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roaddata-ai/gr00t-n1.7-h1-street-crossing
- Dataset de entrenamiento: https://huggingface.co/datasets/roaddata-ai/h1-street-crossing-lerobot
- Demo interactiva: https://huggingface.co/spaces/roaddata-ai/street-robots-demo
- Reto Street Crossing Challenge: https://huggingface.co/spaces/roaddata-ai/street-crossing-challenge
- Tarea de cruce en Isaac Lab (dataset): https://huggingface.co/datasets/roaddata-ai/isaaclab-crossing-task
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
