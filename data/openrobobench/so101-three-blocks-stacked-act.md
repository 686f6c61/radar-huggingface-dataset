# openrobobench/so101-three-blocks-stacked-act

## Resumen

so101-three-blocks-stacked-act es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) desarrollada por OpenRoboBench como baseline oficial para la misión M03 del benchmark público SO-ARM101. El modelo resuelve una tarea concreta de manipulación robótica en simulación: apilar tres bloques, controlando el brazo robótico SO-ARM101 mediante predicciones de trozos de 100 acciones a partir de dos cámaras (frontal y de muñeca) y las 6 posiciones articulares actuales.

Con aproximadamente 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero diseñado para ejecutarse en CPU o GPU de consumo. Su relevancia radica en que sirve como referencia reproducible para validar servidores de políticas, conexiones y pipelines de evaluación antes de someter modelos propios al leaderboard. No está ajustado para ganar: su propósito es servir de punto de partida verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone de visión ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors, ~0,2 GB) |

## Arquitectura y entrenamiento

El modelo implementa LeRobot ACT, una variante de transformer para imitación robótica que predice chunks de 100 acciones futuras en lugar de una sola acción por paso. La entrada combina imágenes de dos cámaras (frontal y de muñeca) procesadas por un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause), junto con las 6 posiciones articulares actuales del brazo SO-ARM101. La salida son 6 objetivos articulares. El backbone entrenado está empaquetado dentro de model.safetensors, por lo que no se descargan pesos externos al cargar el modelo.

El entrenamiento se realizó sobre 357 demostraciones de la misión tres-bloques-apilados registradas en simulación, con un total de 198.048 fotogramas a 30 fps. Se ejecutaron 20.000 pasos con batch de 16 y optimizador AdamW con tasa de aprendizaje 1e-05. No se menciona RLHF, DPO ni ajuste por preferencias; es un modelo de imitación supervisada puro. Requiere LeRobot v0.7.0 para su carga mediante `lerobot-policy-server`.

## Capacidades

- Predicción de chunks de 100 acciones articulares para control robótico de 6 grados de libertad.
- Procesamiento de entrada multimodal visual: dos cámaras simultáneas (frontal y de muñeca) más estado propioceptivo.
- Ejecución de la tarea específica de apilar tres bloques en simulación SO-ARM101 (misión M03).
- Compatible con el pipeline de evaluación de OpenRoboBench y con el servidor de políticas de LeRobot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües o de lenguaje natural.
- No dispone de modo de razonamiento (thinking) ni de visión general fuera del contexto de la tarea robótica.

## Casos de uso

- Validación de infraestructura de evaluación: usar el modelo como política de referencia para comprobar que el servidor `lerobot-policy-server`, la conexión con el entorno de simulación y el pipeline de evaluación pública funcionan correctamente antes de probar modelos propios.
- Punto de partida en el leaderboard de la misión M03: el modelo obtiene un 69 % oficial (138/200 episodios), por lo que sirve como umbral mínimo que un modelo candidato debe superar para considerarse una mejora real.
- Reproducción de experimentos en local sin robot físico: el kit de simulación `so101_back_sim.three_blocks_stacked_v2` permite ejecutar 10 episodios en Linux o Mac con Apple Silicon y generar vídeos de salida para inspección cualitativa.
- Docencia e investigación en imitación robótica: al ser un ACT con backbone ResNet-18 y configuración conocida, es útil como ejemplo didáctico de cómo se estructura una política LeRobot y cómo se integra con el ecosistema.
- Benchmarking comparativo de políticas: cualquier política ACT o alternativa puede compararse contra este baseline con la misma métrica y los mismos seeds ocultos, ofreciendo una referencia estable.
- Pruebas de integración de preprocesadores y postprocesadores: el repositorio incluye `policy_preprocessor.json`, `policy_postprocessor.json` y sus ficheros safetensors asociados, útiles para verificar el flujo completo de normalización y desnormalización de acciones.
- Desarrollo de pipelines de CI para robótica: el modelo y el kit de simulación permiten montar tests automáticos de regresión que comprueben que cambios en el código de inferencia no degradan el rendimiento por debajo del baseline.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial (episodios ocultos) | 69 % (138/200 episodios) |
| Rango del 95 % | 62–75 % |
| Modo de ejecucion | Chunks de 100 acciones, como en el leaderboard |
| Tarea | so101_back_sim.three_blocks_stacked_v2 (mision M03) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no es de lenguaje sino de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (51,7 M de parámetros, ~0,2 GB de pesos) más el coste de las dos imágenes de entrada procesadas por ResNet-18; en la práctica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU de consumo (RTX 3060, RTX 4090, Apple Silicon vía MPS).
- Cabe en GPU de consumo: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: LeRobot v0.7.0 mediante `lerobot-policy-server --model.repo_or_path=<carpeta>`; el kit de simulación oficial incluye `run_public_seeds.py` para ejecución local en Linux o Mac con Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-three-blocks-stacked-act (este) | 51,7 M | Chunk de 100 acciones | 69 % oficial (138/200) | CC BY 4.0 | Hugging Face, kit de simulación público |
| Otros baselines de OpenRoboBench | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas ACT de la comunidad LeRobot | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos públicos de modelos comparables en la misma misión M03 dentro de la información proporcionada; el leaderboard de OpenRoboBench es el punto de comparación oficial.

## Limitaciones y advertencias

- Modelo específico para una única tarea (apilar tres bloques) y un único robot (SO-ARM101) en simulación; no generaliza a otras tareas ni a hardware físico sin reentrenamiento.
- No es un modelo de lenguaje: carece de capacidades de texto, razonamiento simbólico, tool calling o multilingüismo.
- El rendimiento del 69 % deja un 31 % de episodios fallidos; el rango del 95 % (62–75 %) indica variabilidad apreciable entre semillas.
- Está entrenado exclusivamente con 357 demostraciones en simulación; el gap sim-to-real no está evaluado en la información disponible.
- Aunque la licencia CC BY 4.0 permite uso comercial con atribución ("OpenRoboBench baseline (so101_m03_act)"), el modelo incluye un backbone derivado de pesos ImageNet de torchvision bajo BSD-3-Clause, cuyos términos deben respetarse.
- Requiere LeRobot v0.7.0; versiones distintas pueden no cargar la configuración o los preprocesadores correctamente.
- No está ajustado para maximizar la puntuación; su propósito es servir de referencia, por lo que no debe interpretarse su rendimiento como el estado del arte de la misión.

## Enlaces

- Hugging Face: https://huggingface.co/openrobobench/so101-three-blocks-stacked-act
- Página de la misión M03 en OpenRoboBench: https://openrobobench.org/board/11
- Página de envío: https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Kit de simulación: https://openrobobench.org/kits/so101_back_sim.three_blocks_stacked_v2.tar.gz
- Dataset asociado: https://huggingface.co/datasets/openrobobench/so101-three-blocks-stacked
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
