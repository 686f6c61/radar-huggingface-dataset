# Physical-AI-G3-2026-Fall/juggling-act-relay-v3

## Resumen

Juggling Relay Arm (relay v3, round 3) es una política de control robótico basada en ACT (Action Chunking Transformer) publicada por Physical-AI-G3-2026-Fall. No es un modelo de lenguaje, sino una política de imitación entrenada con LeRobot 0.4.4 que coordina dos brazos Franka FR3 en un entorno MuJoCo para realizar un malabarismo de relevo: un brazo saca una pelota de una caja y la lanza, y el otro la atrapa en una copa y la vuelca de vuelta.

El modelo tiene 51,6 millones de parámetros en pesos y se distribuye en formato safetensors con la librería lerobot. Toma como entrada dos cámaras (front y overhead) a 320 x 240, cada una con tres fotogramas en escala de grises apilados como canales de color (instante actual, hace 40 ms y hace 80 ms), más el estado articular, a 50 Hz. La salida son los siguientes 25 objetivos articulares de ambos brazos y la pinza.

Es relevante porque demuestra una política de imitación de extremo a extremo para una tarea de contacto dinámico y coordinación bimanual con límites de velocidad articular impuestos y perturbaciones externas (empujones de hasta 8 cm). El checkpoint corresponde al paso 20.000 de entrenamiento, con replanificación cada 5 pasos de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.610.255 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana temporal de 3 fotogramas por cámara a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer), una política de imitación que predice bloques de acciones futuras en lugar de una sola acción por paso. En esta configuración, el modelo recibe dos vistas de cámara (`front` y `overhead`) a 320 x 240, cada una con tres fotogramas en escala de grises apilados como canales (ahora, 40 ms y 80 ms atrás), junto con el estado articular, a una frecuencia de 50 Hz. La salida es un bloque de 25 objetivos articulares para ambos brazos y la pinza, con replanificación cada 5 pasos de control (`--replan 5`).

El entrenamiento se realizó sobre el dataset `v3r3_catch` del repositorio `Physical-AI-G3-2026-Fall/juggling-v3-work`. El checkpoint publicado es el paso 20.000 de la ronda 3 de relay v3, que introduce un lanzamiento mayor (9,9 cm de elevación y 29 cm de desplazamiento lateral), una caja de 30 cm con cuatro paredes y la aplicación de los límites de velocidad articular del FR3. No se dispone de información sobre el número total de tokens o episodios del dataset, la composición exacta ni si se empleó RLHF o DPO (no aplica en políticas de imitación).

## Capacidades

- Control robótico bimanual coordinado de dos brazos Franka FR3 en MuJoCo.
- Ejecución de una tarea de malabarismo de relevo: extracción de pelota de una caja, lanzamiento y recepción en copa con volcado posterior.
- Predicción de bloques de 25 objetivos articulares para ambos brazos y la pinza.
- Procesamiento de entrada multimodal: dos cámaras (front y overhead) con apilado temporal de tres fotogramas en escala de grises más estado articular.
- Operación a 50 Hz con replanificación cada 5 pasos de control.
- Robustez ante perturbaciones externas: empujones de hasta 8 cm durante la recepción.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en manipulación bimanual: el modelo sirve como política de referencia para estudiar coordinación de dos brazos en tareas de contacto dinámico, con métricas de éxito publicadas (22/30 con empujones, 29/30 en condiciones calmadas).
- Benchmark de políticas de imitación: permite comparar ACT frente a otras arquitecturas (por ejemplo, diffusion policies) en una tarea reproducible en MuJoCo con semillas de evaluación fijas (10000-10029).
- Estudio de robustez ante perturbaciones: los empujones de hasta 8 cm y la métrica de capturas empujadas (109/124) lo convierten en un banco de pruebas para evaluar recuperación tras perturbaciones.
- Desarrollo de pipelines de control con replanificación: la configuración `--replan 5` permite analizar el compromiso entre frecuencia de replanificación, latencia y estabilidad en tareas de lanzamiento y recepción.
- Validación de límites articulares y seguridad: al imponer los límites de velocidad del FR3, es útil para probar controladores que respeten restricciones cinemáticas en entornos simulados antes de transferir a hardware.
- Educación y demostraciones en robótica: el repositorio de código y el comando de evaluación permiten reproducir la tarea completa en MuJoCo con un checkpoint descargable de 0,2 GB.

## Benchmarks y rendimiento

Resultados publicados en la model card para el test final (30 ejecuciones de 60 s, semillas de evaluación 10000-10029; éxito = al menos 3 ciclos completos):

| Condición | Resultado |
|---|---|
| Con empujones de hasta 8 cm | 22 / 30 (intervalo del 95%: 56-86%) |
| Condiciones calmadas | 29 / 30 |
| Capturas con empujón | 109 / 124 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,2 GB y los pesos suman 51,6 M de parámetros, lo que sugiere una huella de memoria reducida, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica el uso con LeRobot 0.4.4 y el comando `python -m juggling.relay_evaluate` del repositorio `Juggling-Relay-Arm` (rama `stage3-relay-v3`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; se conoce la frecuencia de control de 50 Hz y la replanificación cada 5 pasos de control, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es una política de imitación para robótica; no se incluyen en la información datos de alternativas como diffusion policies u otras variantes de ACT para establecer una comparativa con parámetros, contexto, rendimiento y licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juggling Relay Arm (relay v3) | 51,6 M | no aplica | 22/30 con empujones; 29/30 calmado | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es el fallo de la política en condiciones fuera de distribución (por ejemplo, empujones superiores a 8 cm o cambios en el entorno).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. Su ventana temporal se limita a tres fotogramas por cámara a 50 Hz.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo está entrenado y evaluado en MuJoCo con brazos Franka FR3 simulados; no hay evidencia en la información disponible de transferencia a hardware real. El éxito con perturbaciones es del 22/30 (intervalo del 95%: 56-86%), lo que implica una tasa de fallo no despreciable en condiciones adversas. La evaluación se realizó con semillas fijas (10000-10029), por lo que la generalización a otras condiciones no está documentada.
- El checkpoint corresponde al paso 20.000 de una ronda concreta (relay v3, ronda 3); no se documentan versiones anteriores ni posteriores en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Physical-AI-G3-2026-Fall/juggling-act-relay-v3
- Dataset: https://huggingface.co/datasets/Physical-AI-G3-2026-Fall/juggling-v3-work
- Código (rama `stage3-relay-v3`): https://github.com/Hemlock-white/Juggling-Relay-Arm
