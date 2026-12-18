# roaddata-ai/gr00t-n1.7-h1-street-crossing

## Resumen

`roaddata-ai/gr00t-n1.7-h1-street-crossing` es un modelo vision-language-action (VLA) para robótica humanoid, obtenido mediante fine-tuning de `nvidia/GR00T-N1.7-3B` sobre el dataset `roaddata-ai/h1-street-crossing-lerobot`. Su tarea concreta es que un robot humanoide Unitree H1 cruce un paso de cebra real y concurrido (Grove St y Newark Ave, Jersey City) siguiendo la ruta de un peatón, usando únicamente su cámara de cabeza como entrada visual.

El modelo recibe una imagen de 448 x 252 píxeles y un vector de estado de 25 valores (10 puntos de ruta en el marco del robot, velocidad, dirección al objetivo y ritmo/hueco respecto al peatón de referencia), y devuelve comandos de velocidad (`vel_cmd`) de 16 pasos a 12 Hz (1,33 s) que alimentan la política de marcha del H1 en NVIDIA Isaac Lab. El escenario de entrenamiento y evaluación es un gemelo digital en NVIDIA Isaac Sim construido a partir de grabaciones de dashcam, con la multitud real reproducida en sus trayectorias y tiempos originales.

Es relevante ahora porque sirve como baseline público en el Street Crossing Challenge: un modelo VLA de 3.144 millones de parámetros que completa las rutas y no se cae, pero que no evita a las personas (pasa 0 de 4 rutas en las reglas estrictas del reto), lo que lo convierte en un punto de partida medible para quien quiera superarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en NVIDIA GR00T N1.7; salida de comandos de velocidad para controlador de marcha |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (librería lerobot; repo de 12,6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `nvidia/GR00T-N1.7-3B`, un VLA multimodal que combina percepción visual, estado proprioceptivo y una instrucción en lenguaje natural para producir acciones. En esta variante concreta, la acción no es directamente el movimiento articular, sino `vel_cmd`: 16 pasos de velocidad forward y tasa de giro que después consume la política de marcha del H1 de NVIDIA Isaac Lab. La configuración de modalidades se registra mediante `h1_crosswalk_config.py` bajo la etiqueta `new_embodiment`, lo que indica que se ha adaptado el modelo a una encarnación nueva.

El entrenamiento se realizó sobre `roaddata-ai/h1-street-crossing-lerobot`, con 46 caminatas simuladas por el cruce (una por cada ruta peatonal real, más caminatas de recuperación que arrancan fuera de ruta o cerca de una pared y vuelven a encarrilarse), durante 5.000 pasos en una sola GPU. No se detalla en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el propio planteamiento: reproducir una multitud real captada con dashcam en un gemelo digital, con las trayectorias y tiempos originales, y entrenar al robot para ocupar el lugar de un peatón real dentro de ese flujo.

## Capacidades

- Generación de comandos de navegación (`vel_cmd`) para un controlador de marcha humanoide, no de trayectorias articulares directamente.
- Percepción visual egocéntrica desde la cámara de cabeza del H1 (una sola imagen de 448 x 252 píxeles).
- Condicionamiento por instrucción en lenguaje natural: `"walk across the crosswalk with the crowd, following the route"`.
- Seguimiento de ruta: consume 10 puntos de ruta siguientes en el marco del robot, más velocidad actual, dirección al objetivo y parámetros del peatón de referencia (ritmo y hueco).
- Navegación multi-paso: la salida cubre 16 pasos a 12 Hz, es decir, 1,33 s de horizonte de planificación.
- Capacidad de recuperación parcial: incluye caminatas de recuperación en entrenamiento para volver a la ruta desde posiciones desviadas o cerca de paredes.
- No dispone de capacidades de visión general, audio, tool calling, agentes de software ni razonamiento matemático: es un modelo de robótica de dominio muy acotado.

## Casos de uso

- Baseline en el Street Crossing Challenge: el modelo se publica explícitamente como referencia medible del reto (pasa 0 de 4 rutas con las reglas estrictas). Sirve para que otros equipos comparen sus políticas de evitación de peatones contra un punto de partida reproducible en el mismo gemelo digital.
- Investigación en navegación de humanoides en multitudes: permite estudiar cómo un VLA entrenado solo con seguimiento de ruta se comporta ante peatones que no se apartan, y cuantificar el margen de seguridad mínimo alcanzado (0,04 a 0,32 m en las rutas evaluadas).
- Evaluación de políticas de marcha y controladores de bajo nivel: al emitir comandos de velocidad en lugar de articulaciones, el modelo se puede conectar a distintas políticas de marcha del H1 y medir el efecto del controlador sobre el éxito de la ruta y las caídas.
- Generación de datos sintéticos y aumento de dataset: las 46 caminatas simuladas y las rutas de recuperación sirven como fuente de trayectorias etiquetadas para entrenar o validar otros modelos de navegación.
- Integración en pipelines de simulación con Isaac Sim e Isaac Lab: el modelo se carga con `Gr00tPolicy` sobre `EmbodimentTag.NEW_EMBODIMENT` y se ejecuta en bucle cerrado en el gemelo digital, lo que permite pruebas de regresión automatizadas antes de llevar una política a hardware.
- Estudio de brecha sim-a-real en percepción egocéntrica: al usar solo una cámara de cabeza de baja resolución, es un caso útil para analizar cuánta información visual necesita realmente un VLA para seguir una ruta en un cruce concurrido.
- Docencia y prototipado de VLA en robótica: el ejemplo de código de la model card (carga del policy, construcción de observaciones con `video`, `state` y `language`, y llamada a `get_action`) sirve como plantilla mínima para entender el contrato de entrada/salida de un VLA de GR00T.

## Benchmarks y rendimiento

Resultados en el gemelo digital de Isaac Sim en bucle cerrado, con personas reproducidas que se apartan cuando el robot se acerca a menos de 0,65 m. Distancias centro a centro (personas) y centro a pared:

| Ruta | Completada | Caída | Persona más cercana | Pared más cercana | Máx. desvío de ruta |
|---|---|---|---|---|---|
| Peatón 1 (335) | 21,4 de 21,4 m | no | 0,61 m | 0,51 m | 0,37 m |
| Peatón 2 (506) | 17,3 de 17,5 m | no | 0,63 m | 2,58 m | 0,13 m |
| Peatón 3 (10) | 13,0 de 13,2 m | no | 0,62 m | 4,20 m | 0,62 m |

Con multitud que no se aparta (reproducción exacta, reglas del Street Crossing Challenge), completa el 98-100 % de cada ruta pero se acerca a 0,07-0,19 m de las personas: pasa 0 de 3 rutas. Evaluación del 2026-11-28 con cuatro rutas (una de ellas no vista en entrenamiento), criterio de aprobado = completar la ruta, no caerse y no acercarse a menos de 0,5 m de una persona:

| Ruta | Completada | Caída | Persona más cercana | Aprobado |
|---|---|---|---|---|
| Peatón 1 (335) | 21,3 de 21,4 m | no | 0,04 m | no |
| Peatón 2 (506) | 17,2 de 17,5 m | no | 0,32 m | no |
| Peatón 3 (10) | 13,1 de 13,2 m | no | 0,06 m | no |
| Peatón 4 (105, no vista) | 16,4 de 16,4 m | no | 0,30 m | no |

Resultado global: 0 de 4 rutas aprobadas. Como referencia, una política de reinforcement learning entrenada en Isaac Lab sobre la misma multitud aprueba 4 de 4 (persona más cercana entre 0,56 y 1,03 m), aunque la comparación no es equivalente: la política RL recibe directamente la posición de cada persona, mientras este modelo solo ve su cámara de cabeza, y ambas se ejecutan en configuraciones de simulador distintas.

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas estándar de VLA).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, el repo pesa 12,6 GB y los pesos son de 3,14 B parámetros; en precisión completa (fp32) serían unos 12,6 GB de pesos, y en bf16/fp16 alrededor de 6,3 GB, a lo que hay que sumar el coste del codificador visual y del resto del pipeline de GR00T.
- GPU recomendadas: la model card solo indica "one GPU" con `device="cuda:0"`. No se especifica modelo de GPU.
- Cabe en GPU consumer: no disponible. No hay confirmación explícita de que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el código de referencia es NVIDIA Isaac-GR00T (`https://github.com/NVIDIA/Isaac-GR00T`) con `gr00t.policy.Gr00tPolicy` y `EmbodimentTag.NEW_EMBODIMENT`. Para el escenario de evaluación se usa NVIDIA Isaac Sim e Isaac Lab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La salida cubre 16 pasos a 12 Hz (1,33 s de acción), pero no se publica la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el cruce | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `roaddata-ai/gr00t-n1.7-h1-street-crossing` | 3,14 B | no disponible | 0 de 4 rutas aprobadas; completa todas, no se cae, mín. 0,04 m a personas | nvidia-open-model-license | Hugging Face (110 descargas, 0 likes) |
| Política RL de Isaac Lab (referencia del reto) | no disponible | no disponible | 4 de 4 rutas aprobadas; mín. 0,56-1,03 m a personas | no disponible | no disponible como modelo público en la información consultada |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3 B | no disponible | no disponible para esta tarea (no afinado al cruce) | nvidia-open-model-license | Hugging Face |

La comparación con la política RL no es como para como: la política RL recibe la posición de cada persona directamente y corre en otro setup de simulador, mientras este modelo solo usa la cámara de cabeza y sigue la ruta suavizada de seguimiento (16,4 m en la ruta 105 frente a 12,4 m en Isaac Lab).

## Limitaciones y advertencias

- No fue entrenado para evitar personas: en reproducción exacta se acerca a 0,04-0,32 m de los peatones y pasa 0 de 4 rutas con el criterio de 0,5 m de distancia mínima.
- Modelo de un solo cruce: el autor lo describe explícitamente como "single-crossing model, not a general street walker". No debe generalizarse a otras calles, ciudades o configuraciones de tráfico.
- Dependencia de la ruta suavizada: en la ruta no vista en entrenamiento (peatón 105) necesitó suavizar la ruta; con la ruta cruda y con ruido de seguimiento derivaba hacia una pared.
- Las posiciones de la multitud provienen de seguimiento con dashcam y tienen una precisión de aproximadamente 1-2 m, más que la distancia de aprobado de 0,5 m, por lo que ninguno de los resultados dice nada sobre seguridad en el mundo real.
- Entrada visual muy limitada: una sola imagen RGB de 448 x 252 píxeles; no hay profundidad, LiDAR ni mapa explícito.
- Entrenamiento reducido: 46 caminatas simuladas y 5.000 pasos en una GPU; no se documenta número de tokens ni composición del dataset.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Idiomas: no disponibles; la instrucción de tarea está en inglés y el modelo no está pensado para interacción multilingüe.
- Riesgo de alucinación en el sentido de percepción: al depender solo de la cámara de cabeza y de puntos de ruta, puede no detectar peatones fuera del campo de visión o en oclusión.
- Sin datos de sesgos, latencia, cuantizaciones soportadas ni requisitos de VRAM publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roaddata-ai/gr00t-n1.7-h1-street-crossing
- Dataset de entrenamiento: https://huggingface.co/datasets/roaddata-ai/h1-street-crossing-lerobot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/roaddata-ai/street-robots-demo
- Street Crossing Challenge: https://huggingface.co/spaces/roaddata-ai/street-crossing-challenge
- Tarea de cruce en Isaac Lab: https://huggingface.co/datasets/roaddata-ai/isaaclab-crossing-task
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Código NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
