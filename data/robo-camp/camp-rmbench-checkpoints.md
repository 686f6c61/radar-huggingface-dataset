# robo-camp/CAMP-RMBench-Checkpoints

## Resumen

CAMP (Compressed Action Memory Policy) es una política visuomotora para manipulación robótica bimano que incorpora memoria conductual explícita. Desarrollada por el equipo robo-camp, la propuesta entrena una memoria recurrente para reconstruir un resumen comprimido (DCT) de las acciones pasadas del propio robot, de modo que el estado oculto de la red tenga que codificar qué ha hecho ya el robot; sobre ese estado se condiciona una Diffusion Policy. El resultado es una política capaz de seguir el progreso de una tarea y de aprender de sus propios intentos fallidos, algo imposible para una política sin memoria cuando la imagen actual no determina la siguiente acción.

Este repositorio concreto contiene los checkpoints de inferencia de CAMP para las nueve tareas de RMBench, un benchmark de manipulación bimano dependiente de memoria construido sobre RoboTwin 2.0 con el robot de doble brazo Aloha-AgileX. Cada política se entrena a partir de las 50 demostraciones oficiales por tarea del dataset `TianxingChen/RMBench` (configuración `demo_clean`) y se evalúa con el protocolo propio de RMBench. El repositorio ocupa 10,7 GB y se distribuye bajo licencia MIT.

La relevancia del modelo reside en su enfoque: en lugar de aumentar la ventana de observación o añadir módulos de atención sobre el historial, CAMP obliga al estado recurrente a ser predictivo sobre las acciones pasadas comprimidas, lo que reduce el coste de memoria frente a almacenar fotogramas y proporciona una señal de supervisión auto-supervisada directamente alineada con el comportamiento motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy condicionada por estado recurrente con memoria de acciones comprimida (DCT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria recurrente sobre historial de acciones, no ventana de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica visuomotora; sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene únicamente pesos de inferencia) |

## Arquitectura y entrenamiento

CAMP combina dos componentes. Por un lado, una memoria recurrente preentrenada de forma auto-supervisada para reconstruir un resumen comprimido mediante DCT (transformada discreta del coseno) de la secuencia de acciones pasadas del robot; esta tarea auxiliar fuerza al estado oculto a retener información sobre lo ya ejecutado. Por otro, una Diffusion Policy que se condiciona sobre ese estado recurrente para generar las acciones futuras. El modelo se evalúa sobre el robot bimano Aloha-AgileX en simulación (RoboTwin 2.0), con observaciones de cámara de cabeza a resolución de entrenamiento de 320×240.

El entrenamiento utiliza las 50 demostraciones oficiales por tarea del dataset RMBench en configuración `demo_clean`, es decir, aprendizaje por imitación a partir de demostraciones de un experto scriptado. No se documenta en la información disponible el número de tokens o pasos de entrenamiento, la composición exacta del dataset más allá de las demostraciones citadas, ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). La innovación técnica destacable es precisamente el uso de la reconstrucción DCT de acciones pasadas como objetivo auxiliar de la memoria, que permite aprender de intentos fallidos sin supervisión adicional.

## Capacidades

- Generación de trayectorias de acción visuomotoras para manipulación bimano en simulación.
- Seguimiento del progreso de la tarea mediante memoria recurrente del historial de acciones.
- Aprendizaje implícito de intentos fallidos: la política puede evitar repetir configuraciones ya rechazadas (tarea `blocks_ranking_try`).
- Retención de información de observaciones pasadas que ya no están en la imagen actual (tarea `observe_and_pickup`).
- Conteo y seguimiento de eventos (tarea `press_button`).
- Razonamiento multi-paso sobre secuencias largas de acciones (hasta 3500 pasos en `blocks_ranking_try`).
- No soporta tool calling, function calling ni agentes basados en lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Investigación en políticas con memoria para manipulación: sirve como referencia reproducible para comparar arquitecturas que incorporan memoria recurrente frente a políticas sin memoria en las nueve tareas de RMBench.
- Manipulación bimano con dependencia de progreso: en tareas como `rearrange_blocks` o `put_back_block`, la política recuerda si el botón ya se pulsó o de qué alfombrilla vino un bloque, algo que la imagen actual no revela.
- Aprendizaje a partir de fallos: en `blocks_ranking_try` y `battery_try`, el modelo emplea el historial de intentos rechazados para no repetir configuraciones inválidas, lo que resulta útil en entornos con señal de éxito escasa.
- Evaluación de benchmarks de memoria: integrado en el protocolo de RMBench con semillas de test desde 100000 y límites de pasos por tarea, permite medir de forma estandarizada la contribución de la memoria.
- Base para transferencia a robots reales: aunque entrenado en simulación con Aloha-AgileX, el diseño de política visuomotora con memoria es un punto de partida para experimentos de sim-to-real en tareas de ensamblaje y ordenación.
- Estudio de representaciones comprimidas de acciones: el objetivo DCT sobre acciones pasadas puede reutilizarse como módulo auxiliar en otras políticas de imitación que necesiten resumir historiales largos sin almacenar fotogramas.

## Benchmarks y rendimiento

Resultados de éxito sobre 100 episodios de test por tarea, con configuración `demo_clean`, semillas desde 100000 y límite de pasos por tarea según el protocolo de RMBench.

| Tarea | Memoria necesaria para | Límite de pasos | Éxito |
|---|---|---|---|
| rearrange_blocks | progreso de la tarea | 700 | 100% |
| blocks_ranking_try | aprender de fallos | 3500 | 100% |
| put_back_block | progreso de la tarea | 500 | 100% |
| battery_try | aprender de fallos | 1000 | 97% |
| swap_T | progreso de la tarea | 600 | 24% |
| swap_blocks | progreso de la tarea | 1000 | 19% |
| cover_blocks | progreso de la tarea | 1500 | 17% |
| observe_and_pickup | una observación pasada | 250 | 9% |
| press_button | conteo | 1500 | 5% |

No se han publicado en la información disponible resultados comparativos con otras políticas sobre las mismas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 10,7 GB en total para las nueve políticas, por lo que cada checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no especificadas por el autor; al tratarse de una Diffusion Policy con memoria recurrente y observaciones de 320×240, es plausible su ejecución en GPU de gama media, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado; depende del tamaño por checkpoint, que no se detalla.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables); el despliegue esperado es mediante el código de evaluación de RMBench sobre RoboTwin 2.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables (por ejemplo, Diffusion Policy sin memoria u otras políticas evaluadas en RMBench) con los que establecer una comparación cuantitativa. Los datos de referencia serían las políticas base de RoboTwin 2.0 y las evaluaciones del propio benchmark RMBench, pero sus cifras no se incluyen en el material disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMP (este repositorio) | no disponible | memoria recurrente | ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo contiene pesos de inferencia; no incluye código de entrenamiento ni de evaluación, que debe obtenerse del repositorio RMBench.
- El rendimiento es muy desigual: cuatro tareas superan el 95% de éxito, mientras que `press_button` (5%), `observe_and_pickup` (9%) y `cover_blocks` (17%) quedan muy lejos de un uso fiable.
- Entrenado y evaluado únicamente en simulación (RoboTwin 2.0, Aloha-AgileX); no hay evidencia de transferencia a robots reales.
- Depende de las 50 demostraciones por tarea del dataset oficial; no se documenta su comportamiento con menos datos o con distribuciones distintas.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni agentes conversacionales.
- Riesgo de sobreajuste a las condiciones de `demo_clean` y a las semillas de test del protocolo; los resultados pueden no generalizar a otras configuraciones.
- La licencia MIT permite uso comercial, pero el uso previsto es de investigación en robótica; no se ofrecen garantías de seguridad para despliegue físico.
- No se documentan sesgos, pero al ser imitación de un experto scriptado hereda las limitaciones de las demostraciones, incluida la cobertura limitada de estados.

## Enlaces

- Hugging Face: https://huggingface.co/robo-camp/CAMP-RMBench-Checkpoints
- Página del proyecto CAMP: https://robo-camp.github.io/
- Benchmark RMBench: https://rmbench.github.io/
- Repositorio RMBench en GitHub: https://github.com/RoboTwin-Platform/RMBench
- Paper RMBench (arXiv): https://arxiv.org/abs/2603.01229
- Dataset de demostraciones: https://huggingface.co/datasets/TianxingChen/RMBench
- Réplica del repositorio (harrywang01): https://huggingface.co/harrywang01/CAMP-RMBench-Checkpoints
