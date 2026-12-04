# s1ghhh/robotwin-corrective-pi05-scale-random1000

## Resumen

robotwin-corrective-pi05-scale-random1000 es un modelo de vision-lenguaje-accion (VLA) para control robótico, publicado por el usuario s1ghhh en Hugging Face. Se trata de un ajuste fino de π0.5 (pi05) en formato LeRobot sobre el conjunto de tareas RoboTwin 2.0, orientado a la manipulación bimanual en entornos simulados. El modelo forma parte de una curva de escala de datos que estudia cómo afecta la incorporación de demostraciones con escenas aleatorizadas al rendimiento del policy.

El checkpoint contiene 4.143.404.816 parámetros (unos 4,14 mil millones) en formato safetensors, con un repositorio de 9,4 GB. El entrenamiento parte del modelo base sobre 2000 demostraciones: 500 demostraciones limpias oficiales (clean_50, 50 por tarea), 500 demostraciones limpias adicionales y 1000 demostraciones de escenas aleatorizadas (100 por tarea), con 6000 pasos de entrenamiento (3 por demostración). El resultado reportado es un 75,8% de éxito en escenas limpias y un 67,6% en escenas aleatorizadas, con un 71,7% agregado sobre una lista fija de 1000 episodios.

Es relevante ahora porque documenta de forma explícita el efecto de la aleatorización de escena en un VLA de tamaño medio, un eje poco cubierto en las fichas habituales de modelos de lenguaje. La información disponible sobre arquitectura interna, licencia e idiomas es escasa: la model card solo confirma la librería (lerobot), el pipeline (robotics) y los tags (vla, pi05, robotwin).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (pi05), en formato LeRobot; detalles internos no disponibles |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo se distribuye en formato LeRobot y se etiqueta como VLA con base π0.5, lo que sitúa la arquitectura en la familia de políticas visión-lenguaje-acción que combinan un codificador visual, un modelo de lenguaje y un cabezal de acciones. La model card no detalla la configuración interna (número de capas, dimensión oculta, mecanismo de atención ni esquema de acciones), por lo que esos datos no están disponibles. El tokenizador referenciado en `policy_preprocessor.json` es `google/paligemma-3b-pt-224`, lo que sugiere un componente de lenguaje y visión basado en PaliGemma.

El entrenamiento parte del modelo base π0.5 y utiliza 2000 demostraciones de RoboTwin 2.0: 500 demostraciones limpias oficiales (clean_50, 50 por tarea), 500 demostraciones limpias adicionales y 1000 demostraciones de escenas aleatorizadas (100 por tarea). Se ejecutan 6000 pasos, equivalentes a 3 pasos por demostración. No se menciona el uso de RLHF, DPO ni otras fases de alineación. Los pesos publicados son los del entrenamiento sin modificar; en los JSON se sustituyeron las rutas locales de entrenamiento (`pretrained_path` queda a null y `tokenizer_name` apunta al id del hub `google/paligemma-3b-pt-224`), y no se incluye `train_config.json`.

## Capacidades

- Control robótico de manipulación en simulación: genera acciones a partir de observaciones visuales y consignas de tarea en los 10 entornos de RoboTwin 2.0.
- Política visión-lenguaje-acción: integra percepción visual y comprensión de instrucciones para producir comandos motores.
- Generalización a escenas aleatorizadas: entrenado con 1000 demostraciones de escena aleatorizada, con un 67,6% de éxito en esa condición.
- Evaluación reproducible: la model card define una lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas) para comparar resultados.
- Integración con LeRobot: los pesos y la configuración siguen el formato de la librería, lo que facilita su carga en pipelines de robótica.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje por imitación: usar el checkpoint como referencia de la curva de escala de datos (2000 demostraciones, 6000 pasos) para estudiar cómo la aleatorización de escena afecta al éxito en RoboTwin 2.0.
- Evaluación comparativa de políticas VLA: emplear la lista fija de 1000 episodios con semillas fijas para comparar este modelo con otros checkpoints de la misma familia bajo condiciones idénticas.
- Prototipado de manipulación bimanual en simulación: cargar los pesos en LeRobot para reproducir las tareas de RoboTwin 2.0 y analizar los fallos en escenas aleatorizadas.
- Generación de datos sintéticos de política: usar el modelo como política de referencia para generar trayectorias en simulación antes de transferir a un entorno real.
- Estudio de robustez ante cambios de escena: comparar el 75,8% en escenas limpias con el 67,6% en aleatorizadas para cuantificar la brecha de dominio.
- Base para ajuste fino en tareas específicas: partir de este checkpoint (4,14 mil millones de parámetros) para entrenar políticas en conjuntos propios con el formato LeRobot.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la lista fija de 1000 episodios (10 tareas × clean/randomized × 50 semillas fijas, una semilla de entrenamiento):

| Escenas | Éxito |
|---|---|
| Clean | 75,8% |
| Randomized | 67,6% |
| Todas | 71,7% |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, 4,14 mil millones de parámetros en fp16 requieren unos 8,3 GB solo para pesos, más memoria para activaciones y observaciones visuales; en fp32 serían unos 16,6 GB.
- GPU recomendadas: no especificadas. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) sería suficiente para pesos en fp16; A100 o H100 para entrenamiento o lotes grandes.
- GPU de consumo: previsiblemente cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantización, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: LeRobot (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras políticas VLA (por ejemplo, otros checkpoints de π0.5 o alternativas de RoboTwin 2.0), por lo que la comparativa se limita a indicar que no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se documenta soporte multilingüe.
- Sesgos: no documentados; al entrenarse en simulación, puede heredar sesgos de las demostraciones de RoboTwin 2.0.
- Riesgo de alucinación y fallos de política: el 24,2% de fallos en escenas limpias y el 32,4% en aleatorizadas indican que no es fiable para despliegue autónomo sin supervisión.
- Brecha de dominio: la caída de 8,2 puntos entre escenas limpias y aleatorizadas sugiere menor robustez ante variaciones de escena.
- Restricciones de producción: los resultados provienen de una única semilla de entrenamiento y de simulación; no hay evidencia de transferencia a robots reales.
- Configuración incompleta: `train_config.json` no se incluye y `pretrained_path` está a null, lo que dificulta reproducir el entrenamiento exacto.
- Fecha de creación futura (2026-12-03) en los metadatos del hub: conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/s1ghhh/robotwin-corrective-pi05-scale-random1000
- Tokenizador referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
