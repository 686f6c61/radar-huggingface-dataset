# Physical-AI-G3-2026-Fall/juggling-act-toss

## Resumen

`juggling-act-toss` es una política robótica basada en ACT (Action Chunking with Transformers) publicada por el grupo Physical-AI-G3-2026-Fall (TAICA, otoño de 2026) dentro del proyecto Juggling Relay Arm. El modelo resuelve una tarea concreta de manipulación: coger una pelota de una caja con el brazo derecho y lanzarla dentro de una taza en un entorno simulado con MuJoCo. Se distribuye en formato LeRobot (safetensors) con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB.

La política emplea la implementación ACT de LeRobot 0.4.4 con configuración por defecto: backbone ResNet18, encoder de 4 capas, decoder de 1 capa y chunk_size de 25. Recibe dos cámaras a 320 × 240 (cada una con tres fotogramas apilados en los canales de color: actual, hace 40 ms y hace 80 ms) junto con el estado articular, y re-planifica cada 0,1 s con `n_action_steps` = 5.

Es relevante como ejemplo reproducible de entrenamiento de políticas visuomotoras con LeRobot y MuJoCo, con una tasa de éxito declarada del 100 % (100 de 100 lanzamientos, intervalo del 95 %: 96–100 %) y un error mediano de 1,3 cm, frente a un 44 % de aciertos con una estrategia de lanzamiento a ciegas al centro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): ResNet18 como backbone visual, encoder de 4 capas, decoder de 1 capa, chunk_size 25 |
| Parametros totales | 51.595.912 (51,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control robótico; ventana temporal de 3 fotogramas: 0, 40 y 80 ms) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida de acciones, no texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de política visuomotora que combina un backbone convolucional (ResNet18) para procesar observaciones visuales con un transformer encoder-decoder que predice un chunk de acciones futuras. En este caso, el encoder tiene 4 capas y el decoder 1 capa, con un `chunk_size` de 25 acciones. La entrada visual consiste en dos cámaras de 320 × 240 píxeles, cada una con tres fotogramas en escala de grises apilados en los canales de color (instante actual, 40 ms atrás y 80 ms atrás), complementados por el estado articular del robot. En inferencia se ejecutan 5 acciones por chunk (`n_action_steps` = 5), lo que implica una re-planificación cada 0,1 s.

El entrenamiento se realizó sobre el dataset `Physical-AI-G3-2026-Fall/juggling-toss` durante 16.000 de 20.000 pasos totales, con batch de 32, optimizador AdamW (lr 1e-4 para el modelo, 5e-5 para el backbone), scheduler coseno, precisión bfloat16, semilla 1000 y partición 90/10 por episodios. El punto de parada se eligió con 50 lanzamientos de selección independientes (50 de 50 acertados). No se menciona RLHF, DPO ni datos de texto; el entrenamiento es puramente de imitación sobre demostraciones.

## Capacidades

- Control robótico visuomotor: genera secuencias de acciones articulares (chunks de 25 acciones) a partir de observaciones de cámara y estado articular.
- Manipulación pick-and-place con lanzamiento: coge una pelota de una caja y la lanza a una taza.
- Política reactiva con memoria corta: incorpora información temporal de hasta 80 ms mediante el apilado de tres fotogramas.
- Re-planificación frecuente: ejecuta 5 acciones por chunk, re-planificando cada 0,1 s.
- Inferencia en simulación MuJoCo mediante el código del proyecto (rama `stage2-toss`).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento.

## Casos de uso

- Evaluación reproducible de políticas ACT en simulación: el modelo se carga con el script `juggling.toss_evaluate` y permite reproducir la tasa de éxito declarada (100 de 100) con semillas 10000–10099, útil como referencia para comparar configuraciones de ACT.
- Benchmark de manipulación con lanzamiento: sirve como línea base para medir mejoras en tareas de pick-and-toss frente a la estrategia de lanzar a ciegas al centro (44 % de aciertos).
- Estudio de chunking de acciones: con `chunk_size` 25 y `n_action_steps` 5, permite analizar el compromiso entre reactividad y suavidad en control visuomotor.
- Docencia en robótica con LeRobot: el repositorio incluye guía paso a paso en `docs/juggling_relay.md`, adecuado para enseñar el flujo completo dataset → entrenamiento → evaluación.
- Prototipado de pipelines de imitación: el dataset `juggling-toss` y la política asociada permiten experimentar con particiones de episodios, semillas y precisión bfloat16 sin partir de cero.
- Integración en entornos MuJoCo personalizados: la política espera las imágenes apiladas que renderiza la simulación del proyecto, por lo que puede reutilizarse como componente de control en escenarios similares del mismo simulador.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de éxito en evaluación | 100 de 100 lanzamientos (semillas 10000–10099) |
| Intervalo de confianza al 95 % | 96–100 % |
| Error mediano del lanzamiento | 1,3 cm |
| Línea base (lanzar a ciegas al centro) | 44 % de aciertos |
| Selección de checkpoint | 50 de 50 lanzamientos de selección independientes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; se trata de una política robótica, no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en bfloat16, el peso del modelo ocupa aproximadamente 0,1 GB, por lo que la memoria dominante será la de las dos cámaras de 320 × 240 y el búfer de inferencia.
- GPU recomendadas: no disponible; cualquier GPU con soporte de bfloat16 debería ser suficiente por el tamaño del modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM, aunque no se especifica un mínimo en la documentación.
- Opciones de despliegue: LeRobot 0.4.4 con el código del proyecto (rama `stage2-toss`), simulación MuJoCo y descarga mediante `hf download`.
- Latencia y throughput estimados: no disponible; la política re-planifica cada 0,1 s (`n_action_steps` = 5), lo que fija el ritmo de control, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas ACT, Diffusion Policy u otros modelos de la misma categoría. La única referencia interna es la línea base de lanzamiento a ciegas al centro (44 % de aciertos frente al 100 % del modelo).

## Limitaciones y advertencias

- Acoplamiento al entorno del proyecto: la política espera exactamente las imágenes apiladas que renderiza la simulación del proyecto (dos cámaras de 320 × 240 con tres fotogramas en los canales de color); no funcionará sin adaptar la entrada a otros pipelines.
- Dominio restringido: entrenada y evaluada únicamente en la tarea de coger y lanzar una pelota a una taza en simulación; no hay evidencia de transferencia a robot real.
- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial queda sin garantías hasta confirmarla con los autores.
- Sesgos conocidos: no disponibles; al ser una política de imitación, heredará los sesgos y la distribución de las demostraciones del dataset `juggling-toss`.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Evaluación limitada a 100 semillas (10000–10099) y a un único entorno simulado; el intervalo del 95 % (96–100 %) implica que no se puede descartar algún fallo puntual.
- No hay información sobre cuantización, idiomas ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Physical-AI-G3-2026-Fall/juggling-act-toss
- Dataset de entrenamiento: https://huggingface.co/datasets/Physical-AI-G3-2026-Fall/juggling-toss
- Código y guía del proyecto: https://github.com/Hemlock-white/Juggling-Relay-Arm (rama `stage2-toss`, archivo `docs/juggling_relay.md`)
