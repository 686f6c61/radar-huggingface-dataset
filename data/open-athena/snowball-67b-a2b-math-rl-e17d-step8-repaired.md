# open-athena/Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired es un checkpoint de investigación publicado por open-athena dentro de la campaña Snowball de Marin, orientada al entrenamiento con aprendizaje por refuerzo (RL) de un modelo MoE de gran tamaño especializado en matemáticas. El sufijo A2B indica una arquitectura de mezcla de expertos con un subconjunto reducido de parámetros activos por token, aunque el recuento exacto de parámetros activos no está publicado en la información disponible.

El artefacto corresponde al paso 8 de la rama experimental E17d con el estado del enrutador reparado (router-bias repaired control), un detalle crítico: el autor advierte explícitamente de que otros repositorios con nombres similares de la campaña contienen exportaciones con enrutador mutable que colapsan en inferencia y no deben sustituirse por este. No es un modelo de producción, sino una pieza de evidencia reproducible para un experimento de RL sobre razonamiento matemático.

Su relevancia radica en que documenta un punto concreto del entrenamiento (paso 8) con métricas held-out publicadas (AIME24, MATH-500 y OlympiadBench) y un archivo de evidencias asociado, lo que permite reproducir y auditar experimentos de RL con MoE a gran escala, así como estudiar los efectos de la reparación del sesgo del enrutador en la estabilidad de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `grug_moe`, ecosistema Marin); detalles internos no disponibles |
| Parametros totales | 67B (según el nombre del modelo; alcance sin verificar por el autor) |
| Parametros activos | No disponible (el sufijo A2B sugiere pocos activos, pero no se publica cifra) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

Datos adicionales del repositorio: tamaño de 134,2 GB, 44 descargas, 0 likes, pipeline `reinforcement-learning`, creado el 20 de septiembre de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un artefacto de investigación de la familia Snowball (Marin), un transformador con mezcla de expertos (`grug_moe`) de 67B según la nomenclatura, especializado en razonamiento matemático mediante aprendizaje por refuerzo con recompensa verificable (el identificador interno de la ejecución incluye `rlvrmath`). El checkpoint corresponde al paso global 8 de la rama E17d, con el estado del enrutador corregido mediante una reparación del sesgo del router respecto a un estado SFT. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases previas de RLHF o DPO.

La innovación técnica destacable del artefacto es precisamente esa reparación del sesgo del enrutador: el autor señala que las exportaciones con enrutador mutable de esta campaña pueden colapsar en inferencia, por lo que este checkpoint conserva la integridad del enrutador (router-bias reparado o congelado) para que los resultados reportados sean reproducibles. El autor indica que `config.json`, los ficheros del tokenizador y todos los shards referenciados en `model.safetensors.index.json` deben mantenerse juntos para usar el modelo correctamente.

## Capacidades

- Generación de texto con orientación a razonamiento matemático (entrenado con RL sobre datos de matemáticas, identificador `rlvrmath`).
- Resolución de problemas de competición: el autor reporta evaluación en AIME24, MATH-500 y OlympiadBench.
- Checkpoint intermedio de un proceso de RL (paso 8), útil para análisis de dinámicas de entrenamiento y curvas de aprendizaje.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el dominio matemático implica cadenas de razonamiento, pero no hay confirmación en la información disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo "thinking", visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de RL: cargar exactamente este checkpoint (paso 8, enrutador reparado) para replicar la fila reportada en el experimento Snowball 67B-A2B math-RL y contrastarla con el archivo de evidencias del autor.
- Auditoría de estabilidad de enrutadores MoE: comparar la inferencia de este export reparado frente a las exportaciones antiguas de enrutador mutable de la campaña para cuantificar el colapso descrito por el autor.
- Investigación sobre razonamiento matemático con RLVR: usar las métricas held-out (AIME24, MATH-500, OlympiadBench) como línea base en estudios sobre recompensas verificables en MoE de gran escala.
- Análisis de checkpoints intermedios: estudiar el estado del modelo en el paso 8 frente al paso final 20 (que el autor marca como una laguna sin reparar), para entender la evolución del sesgo del enrutador durante el entrenamiento.
- Estudio de dinámicas de expertos: al ser un MoE con enrutador sensible a sesgos, permite investigar cómo la reparación del sesgo afecta la distribución de expertos y la calidad de la generación matemática.
- Docencia e investigación en sistemas de entrenamiento: el repositorio de evidencias y el issue de experimento de Marin sirven como material didáctico sobre trazabilidad de experimentos de RL en modelos abiertos.

## Benchmarks y rendimiento

| Benchmark | Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired |
|---|---|
| AIME24 (held-out) | 3,33 |
| MATH-500 (held-out) | 37,80 |
| OlympiadBench (held-out) | 5,67 |

No se proporcionan resultados de comparación con otros modelos en la información disponible, ni las condiciones exactas de evaluación (que el autor remite a `MATH_EVALS.md` dentro del archivo de evidencias).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 134,2 GB en safetensors, lo que indica que los pesos completos en precisión de publicación no caben en GPUs de consumo; el autor advierte además de no inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio (134,2 GB), el despliegue completo requeriría GPUs de centro de datos con memoria agregada suficiente (por ejemplo, configuraciones multi-GPU tipo A100/H100), pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No disponible; con 134,2 GB de pesos en safetensors no cabría en una única GPU de consumo sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: no disponibles. El autor no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired | 67B (sin verificar) | No disponible | AIME24 3,33 / MATH-500 37,80 / OlympiadBench 5,67 | openmdw-1.1 | Hugging Face (44 descargas) |
| Otros repositorios `laion/rl-snowball-*` de la campaña | No disponible | No disponible | No disponible (el autor advierte de colapso en inferencia con enrutador mutable) | No disponible | Hugging Face |
| Paso 20 del mismo experimento (sin reparar) | 67B (sin verificar) | No disponible | No disponible (laguna sin reparar según el autor) | No disponible | No disponible |

No se dispone de comparaciones con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un lanzamiento de producción: el autor declara explícitamente que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro.
- Riesgo de colapso del enrutador: exportaciones de nombres similares de la campaña contienen enrutadores mutables que colapsan en inferencia; este checkpoint solo es válido si se preserva la reparación del sesgo del enrutador o la integridad del enrutador congelado.
- Integridad de artefactos: hay que conservar `config.json`, los ficheros del tokenizador y todos los shards de `model.safetensors.index.json` juntos; sustituir ficheros puede invalidar el uso.
- Paso 20 del experimento sin reparar: el autor señala que el paso final del entrenamiento sigue siendo una laguna no reparada, por lo que no hay checkpoint final equivalente.
- Rendimiento matemático bajo en términos absolutos: los resultados held-out (37,80 en MATH-500, 3,33 en AIME24, 5,67 en OlympiadBench) indican utilidad limitada como modelo de matemáticas en producción.
- Idiomas, sesgos y riesgo de alucinación: no documentados en la información disponible.
- Licencia openmdw-1.1: consulte los términos completos antes de cualquier uso comercial; el autor añade que el uso implica cumplir toda la legislación aplicable.
- Selección de checkpoint: solo existe esta exportación reparada de E17d; no hay garantías de que otros pasos sean intercambiables.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias y evaluación (incluye `MATH_EVALS.md`): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Artefacto origen (S3, solo referencia del autor): `s3://marin-us-east-02a/marin/exports/snowball-bias-repaired/rl-snowball-e17d-rno2a-rlvrmath-lossfree-sr-20260825-014634/global_step_8/policy/`
