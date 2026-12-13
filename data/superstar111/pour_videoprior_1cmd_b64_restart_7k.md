# Superstar111/pour_videoprior_1cmd_b64_restart_7k

## Resumen

Este repositorio contiene un checkpoint intermedio de política robótica basada en π0.5, el modelo vision-language-action (VLA) de Physical Intelligence, ajustado mediante el framework openpi para una tarea de manipulación con un brazo YAM equipado con una mano Sharpa Wave de 22 articulaciones (28 articulaciones en total: 6 del brazo y 22 de la mano). La tarea consiste en ejecutar tres habilidades encadenadas con una única instrucción en lenguaje natural: coger la cuchara, recoger los garbanzos y verterlos en la olla, en un entorno simulado con cuchara y garbanzos.

El modelo es un fine-tune completo de π0.5 con entrada de estado discreta, horizonte de acción de 10 pasos a 10 Hz y 28 articulaciones (6 del brazo como desplazamientos respecto al comando anterior, 22 de la mano en valores absolutos). Se entrenó con 300 trayectorias simuladas y 115.135 filas de entrenamiento, generadas por una sesión de agente de código autónomo que extrajo priors de 20 clips de vídeo humano.

Se trata de un checkpoint de investigación intermedio y superado, parte de un experimento de tamaño de batch (64 en lugar de 32) del 27 de noviembre de 2026. Continúa un run previo de 3.700 pasos mediante un warm restart y representa el paso 3.300 de un run de 6.300 pasos (7.000 en total). No se ha ejecutado en un robot real: el entrenamiento y la evaluación son exclusivamente en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer multimodal con entrada de estado discreta y horizonte de acción |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (prompts en inglés en los datos de entrenamiento) |
| Licencia | no disponible (sujeta a los términos de openpi y de `pi05_base`) |
| Formato de pesos | parámetros openpi (checkpoint `checkpoint/params/`, pesos EMA) con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, el checkpoint base de π0.5 de Physical Intelligence, y se ajusta completamente con openpi (commit `eca022d`, una versión modificada que añade las configuraciones necesarias y que no se incluye en el repositorio), bajo la configuración `pi05_…_2skill_hcw_nojit`. La política recibe como observación el estado de 28 articulaciones (las 28 medidas seguidas de las 28 consignas enviadas previamente, en radianes), tres imágenes RGB de 160 x 284 píxeles procedentes de cámaras simuladas (cabeza, muñeca y cam1) y el prompt en lenguaje natural; devuelve una matriz de acciones de forma (10, 28) a 10 Hz.

El entrenamiento usa 300 trayectorias simuladas entregadas el 25 y 26 de noviembre de 2026, cada una cortada al final del vertido (se eliminó la parte de remover), con 115.135 filas de entrenamiento tras el filtro de inactividad del empaquetador. Cada fila contiene un bloque de 10 objetivos de articulación a 10 Hz. El schedule es un warm restart: arranca desde los pesos finales de un run previo de 3.700 pasos sobre los mismos datos y batch, y entrena 6.300 pasos adicionales con warm-up y schedule coseno nuevos (sin conservar el estado del optimizador), 10.000 pasos en total. Se usaron batch 64, semilla 43, las estadísticas de normalización de este dataset y 2 NVIDIA H200. Este checkpoint corresponde al paso 3.300 de ese run (7.000 acumulados).

## Capacidades

- Generación de acciones motoras de 28 articulaciones a 10 Hz condicionadas por imágenes y prompt, con horizonte de predicción de 10 pasos.
- Ejecución encadenada de tres habilidades con una sola instrucción: coger la cuchara, recoger los garbanzos y verterlos en la olla.
- Comprensión de instrucciones en lenguaje natural en inglés (prompt único de entrenamiento).
- Fusión multimodal de tres vistas de cámara (cabeza, muñeca, cam1) con el estado propioceptivo de 28 articulaciones.
- Control de una mano diestra de 22 articulaciones (Sharpa Wave) junto con un brazo de 6 articulaciones (YAM).
- No soporta tool calling, function calling, agentes de texto, razonamiento multi-step simbólico ni capacidades de audio; es una política robótica, no un modelo conversacional.

## Casos de uso

- Investigación en manipulación diestra simulada: reproducir el experimento de encadenamiento de tres habilidades (coger, recoger, verter) con una mano de 22 articulaciones para estudiar la coordinación brazo-mano en tareas de vertido.
- Estudio de schedules de entrenamiento VLA: el checkpoint sirve como referencia para analizar el efecto de warm restarts y del tamaño de batch (64 frente a 32) en la tasa de éxito de políticas π0.5.
- Generación de datos sintéticos de demostración: las 300 trayectorias y las 115.135 filas asociadas pueden reutilizarse para preentrenar o comparar políticas en tareas de scooping y pouring.
- Evaluación de robustez ante condiciones iniciales: el protocolo de 25 arranques retenidos x 2 muestras permite medir la varianza de la política ante perturbaciones del estado inicial en simulación.
- Línea base para comparativas de fine-tuning: al ser un checkpoint intermedio documentado (paso 3.300 de 6.300), permite comparar curvas de aprendizaje frente al run previo de 3.700 pasos y al checkpoint final.
- Estudio de priors extraídos de vídeo humano: el modelo se entrenó con priors derivados de 20 clips humanos, por lo que es útil para investigar la transferencia de demostraciones humanas a políticas simuladas.
- Docencia y divulgación en VLA: como ejemplo reproducible de pipeline openpi con una tarea concreta, sirve para ilustrar el flujo completo de datos, entrenamiento y evaluación cerrada en simulación.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en simulación sobre 25 arranques retenidos x 2 muestras (50 episodios de 900 pasos a 10 Hz), ejecutando 7 de las 10 filas predichas por consulta, con una única instrucción:

| Métrica | Resultado |
|---|---|
| Episodios en los que cogió la cuchara | 43 / 50 |
| Episodios en los que recogió los garbanzos | 30 / 50 |
| Episodios en los que vertió en la olla | 26 / 50 |
| Éxito de las tres habilidades | 19 / 50 |

El criterio de éxito de las tres habilidades exige superar todas las comprobaciones del juez excepto la de remover (esta tarea no incluye remover), incluida la comprobación del recuento de garbanzos. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El entrenamiento se realizó con 2 NVIDIA H200 y batch 64; el repositorio ocupa 12,4 GB, lo que da una idea del tamaño de los pesos.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (12,4 GB en precisión de entrenamiento) se requiere al menos una GPU con 16-24 GB para cargar los pesos, y más para el resto del pipeline de openpi (codificador visual y procesamiento de imágenes).
- GPU recomendadas: H200 (usada en entrenamiento), A100 o H100 para reproducir el pipeline completo; una RTX 4090 de 24 GB podría ser suficiente para inferencia si se ajusta la precisión, aunque no está confirmado en la información disponible.
- Opciones de despliegue: openpi (commit `eca022d` o compatible) con el checkpoint `checkpoint/params/` y `norm_stats.json`; no hay versiones GGUF, Ollama ni vLLM publicadas.
- Latencia y throughput: no disponibles; el control opera a 10 Hz (100 ms por paso) y se ejecutan 7 de las 10 filas predichas por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pour_videoprior_1cmd_b64_restart_7k) | no disponible | no disponible | VLA para brazo YAM + mano Sharpa Wave, 3 habilidades | no disponible | Hugging Face, 0 descargas |
| `Superstar111/pour_videoprior_1cmd_b64` | no disponible | no disponible | Mismo dataset, run de 3.700 pasos batch 64 (predecesor) | no disponible | Hugging Face |
| `Superstar111/stir_videoprior_1cmd` | no disponible | no disponible | Misma base de 300 trayectorias, tarea con remover | no disponible | Hugging Face |
| π0.5 (`pi05_base`, Physical Intelligence) | no disponible | no disponible | VLA generalista base | términos de openpi | openpi / Physical Intelligence |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio y superado: es el paso 3.300 de un run de 6.300 pasos (7.000 acumulados), no el resultado final del experimento.
- Entrenado y evaluado solo en simulación; no se ha ejecutado en un robot real, por lo que el gap sim-to-real no está caracterizado.
- Tasa de éxito de las tres habilidades del 38 % (19 de 50), insuficiente para despliegue autónomo sin supervisión.
- Un único prompt de entrenamiento en inglés; no hay evidencia de generalización a otras instrucciones o idiomas.
- Dataset pequeño (300 trayectorias, 115.135 filas) y específico de una tarea con cuchara y garbanzos; riesgo alto de sobreajuste al entorno simulado.
- Licencia no disponible: deben revisarse los términos de openpi y de `pi05_base` antes de cualquier uso comercial.
- El repositorio no incluye la configuración modificada de openpi (commit `eca022d`) ni el registro de ejecución del entrenamiento, lo que dificulta la reproducción exacta.
- Riesgo de alucinación motora: al ser una política, puede generar acciones plausibles pero incorrectas (por ejemplo, fallos de agarre o vertidos parciales) sin señal de incertidumbre explícita.
- Sesgos de los priors de vídeo humano: las 20 demostraciones humanas pueden introducir sesgos de trayectoria y estilo de manipulación que no se generalicen a otras morfologías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64_restart_7k
- Checkpoint predecesor: https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64
- Checkpoint relacionado (misma base de datos): https://huggingface.co/Superstar111/stir_videoprior_1cmd
- openpi (framework de Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Modelo base π0.5 (`pi05_base`): no disponible como enlace directo en la información proporcionada; referenciado en openpi.
