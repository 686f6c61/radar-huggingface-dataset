# physical-ai26-toy-blocks/toy-blocks-act-bluelift-20261217

## Resumen

Toy Blocks Collection · Single ACT (Blue Lift) es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers) desarrollado por el usuario physical-ai26-toy-blocks. Su objetivo es controlar un brazo robótico en el entorno de simulación Isaac Sim para completar una tarea de recogida y colocación: introducir un puente verde, un cilindro azul y un triángulo rojo en una caja.

El modelo se entrenó mediante aprendizaje por imitación sobre 62 demostraciones y se deriva de un ACT A10K con ajustes locales en la cabeza de acciones del brazo. Recibe como entrada imágenes RGB frontales y de muñeca (480 × 640) junto con un estado articular de 9 dimensiones, y produce como salida siete objetivos articulares y un comando de pinza. Con 51,69 millones de parámetros, es un modelo compacto orientado a robótica de manipulación en simulación.

Su relevancia es limitada pero concreta: sirve como referencia reproducible para políticas de imitación en tareas de ensamblaje multiobjeto, aunque su tasa de éxito del 25 % en la configuración pública indica que su generalización es todavía frágil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.694.216 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa ACT, una arquitectura transformer de imitación que predice secuencias de acciones (chunks) en lugar de acciones individuales. En concreto, la política predice 120 pasos de control y ejecuta 30 antes de recalcular, lo que reduce la frecuencia de inferencia y suaviza la trayectoria. Las entradas son dos vistas RGB de 480 × 640 píxeles (frontal y de muñeca) más un vector de estado articular de 9 dimensiones; las salidas son siete objetivos articulares y una orden de pinza.

El entrenamiento se realizó sobre 62 demostraciones del dataset `physical-ai26-toy-blocks/toy-blocks-merged-62-20261212`, partiendo de un ACT A10K y aplicando ajustes locales a la cabeza de acciones del brazo. No se dispone de información sobre el número total de tokens, composición del dataset ni uso de RLHF o DPO (no aplica en este tipo de política). La evaluación se ejecutó en Isaac Sim con semilla 42, cuatro entornos paralelos, 60 segundos máximos por episodio y control a 60 Hz.

## Capacidades

- Control de manipulación robótica de un brazo con pinza en simulación Isaac Sim.
- Política de imitación de un solo checkpoint que cubre el episodio completo de la tarea.
- Procesamiento multimodal de entrada: dos cámaras RGB (frontal y de muñeca) más estado articular.
- Predicción de chunks de acción (120 pasos, ejecución de 30) para control a 60 Hz.
- Ejecución de una tarea de recogida y colocación de tres objetos (puente verde, cilindro azul, triángulo rojo) en una caja.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el checkpoint permite reproducir la evaluación pública P1 con semilla 42 y cuatro entornos paralelos, sirviendo como línea base para comparar variantes de ACT en la misma tarea.
- Investigación en aprendizaje por imitación con pocas demostraciones: con 62 demostraciones y 51,7 M de parámetros, es un caso de estudio útil para analizar la relación entre número de demos y tasa de éxito en tareas de ensamblaje.
- Desarrollo de tareas de ensamblaje multiobjeto en simulación: la tarea requiere colocar tres objetos distintos en una caja, lo que permite estudiar el encadenamiento de subtareas dentro de una única política.
- Referencia para ajuste de cabezas de acción: el autor documenta ajustes locales en la cabeza de acciones del brazo, por lo que el checkpoint sirve para comparar configuraciones de la cabeza sobre una base ACT A10K.
- Integración en pipelines de simulación con LeRobot: al usar la librería `lerobot` y el formato safetensors, puede cargarse en flujos de entrenamiento y evaluación de LeRobot con el script de rollout del curso.
- Análisis de robustez y generalización: la tasa de éxito del 25 % en 12 episodios permite estudiar modos de fallo y condiciones de generalización antes de escalar a entornos ocultos o al leaderboard.
- Prototipado de control a 60 Hz con chunks de acción: la configuración de predecir 120 pasos y ejecutar 30 es un ejemplo práctico para medir latencia y estabilidad en control de alta frecuencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tasa de éxito (evaluación pública P1) | 3/12 episodios (25,0 %) |
| Episodios exitosos (1-indexados) | 2, 3, 4 |
| Semilla | 42 |
| Entornos paralelos | 4 |
| Duración máxima por episodio | 60 s |
| Frecuencia de control | 60 Hz |
| Chunk de acción | 120 pasos predichos, 30 ejecutados |
| Criterio de éxito | Raíces de los tres bloques simultáneamente dentro de los límites de la caja |

Estos resultados proceden de una ejecución local con la configuración pública, no de la evaluación oculta ni del leaderboard. La muestra es pequeña (12 episodios) y no establece generalización a condiciones no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,69 M de parámetros y pesos safetensors en un repo de 0,2 GB, la huella en memoria es reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible; al tratarse de una política de 51,7 M de parámetros, cualquier GPU con soporte CUDA suficiente para Isaac Sim debería poder ejecutarla.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX con VRAM suficiente para el simulador; no se especifican modelos concretos.
- Opciones de despliegue: librería `lerobot` con el script de rollout del curso (`eval/toy_blocks_collection_eval.py`) en Isaac Sim; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponible; la evaluación usa control a 60 Hz con chunks de 120 pasos y ejecución de 30.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toy Blocks ACT (Blue Lift) | 51,69 M | no aplica | 25,0 % (3/12) en P1 | no disponible | Hugging Face, repo de 0,2 GB |
| ACT A10K (base del autor) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas ACT de la misma tarea | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de éxito baja: 25,0 % (3 de 12 episodios) en la configuración pública, con una muestra pequeña que no permite afirmar generalización.
- Entrenado con solo 62 demostraciones, lo que limita la cobertura de condiciones y variaciones de la tarea.
- Evaluación realizada únicamente en Isaac Sim; no hay evidencia de transferencia a robot físico ni a entornos ocultos o al leaderboard.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo indicado en la model card.
- La tarea es específica (tres objetos y una caja) y el checkpoint no está pensado para otras tareas de manipulación.
- El release excluye el estado de entrenamiento, vídeos y el experimento separado de descenso rojo, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan cuantizaciones ni opciones de despliegue fuera de LeRobot e Isaac Sim.

## Enlaces

- Hugging Face: https://huggingface.co/physical-ai26-toy-blocks/toy-blocks-act-bluelift-20261217
- Dataset: https://huggingface.co/datasets/physical-ai26-toy-blocks/toy-blocks-merged-62-20261212
- Resultados de evaluación (referenciados en la model card): `results/p1-summary.json`, `results/p1-episodes.jsonl`
- Hashes (referenciados en la model card): `SHA256SUMS`
- Script de evaluación (referenciado en la model card): `eval/toy_blocks_collection_eval.py`
