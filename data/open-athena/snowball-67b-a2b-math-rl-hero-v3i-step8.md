# open-athena/Snowball-67B-A2B-Math-RL-Hero-v3i-Step8

## Resumen

Snowball-67B-A2B-Math-RL-Hero-v3i-Step8 es un checkpoint de investigación publicado por open-athena dentro de la campaña Snowball de Marin. Se trata de un modelo de mezcla de expertos (MoE) de arquitectura `grug_moe`, entrenado con aprendizaje por refuerzo (RLVR) sobre tareas matemáticas con una ventana de contexto de 10k tokens, según se desprende del identificador del experimento (`ctx10k`). El checkpoint corresponde al paso 8 de la rama `hero-v3i`, seleccionado como el mejor de esa rama tras observar que el paso 16 empeoraba.

El artefacto está pensado como evidencia reproducible de una fila concreta del experimento de math-RL de Snowball 67B-A2B, no como un modelo listo para producción. Su rasgo técnico más relevante es que conserva el estado de router con sesgo congelado (frozen router bias), una condición necesaria para que el modelo no colapse en inferencia; los repositorios antiguos con nombres similares (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que sí colapsan y no deben sustituirse por este.

Con 10 descargas y 0 likes en el momento de la consulta, el interés práctico se limita a la reproducibilidad de resultados de investigación en razonamiento matemático con RL y a la comparación de checkpoints intermedios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (`grug_moe`), según tag del repositorio |
| Parámetros totales | 67B (según el nombre del modelo; el recuento no está verificado) |
| Parámetros activos | A2B, aproximadamente 2B activos (según el nombre del modelo; no verificado) |
| Longitud de contexto | 10k tokens (inferido del identificador del experimento `ctx10k`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos denominada `grug_moe`, con un total declarado de 67B parámetros y aproximadamente 2B activos por token (A2B). El entrenamiento se realizó mediante aprendizaje por refuerzo con recompensa verificable sobre matemáticas (RLVR math), dentro de la plataforma SkyRL de Marin, con una ventana de contexto de 10k tokens. El identificador del experimento (`rl-snowball-hero-v3i-rno2a-rlvrmath-ctx10k-grug-67`) indica una ejecución del 18 de agosto de 2026.

La innovación técnica destacable no es arquitectónica sino de integridad del artefacto: el router se conserva con sesgo congelado (frozen router bias). La model card advierte explícitamente de que exportaciones anteriores con router mutable colapsan en inferencia, por lo que este checkpoint debe usarse tal cual, preservando `config.json`, los ficheros del tokenizador y todos los shards referenciados por `model.safetensors.index.json`. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento matemático, con entrenamiento específico en RLVR sobre problemas de matemáticas.
- Razonamiento multi-paso orientado a competiciones matemáticas (AIME24, MATH-500, OlympiadBench son los conjuntos de evaluación reportados).
- Capacidad de contexto de hasta 10k tokens, suficiente para problemas matemáticos con enunciados largos y cadenas de razonamiento extendidas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Reproducción de resultados de investigación en RL para matemáticas: el checkpoint es el artefacto exacto empleado para una fila reportada del experimento Snowball 67B-A2B math-RL, por lo que sirve para verificar las puntuaciones de AIME24, MATH-500 y OlympiadBench registradas en `MATH_EVALS.md`.
- Estudio de dinámica de checkpoints intermedios en RL: al existir el paso 8 (seleccionado) y el paso 16 (con regresión), permite analizar cómo evoluciona el rendimiento matemático durante el entrenamiento por refuerzo.
- Investigación sobre integridad de routers en MoE: el estado de router con sesgo congelado lo convierte en referencia para estudiar el colapso de routers mutables en exportaciones de MoE.
- Evaluación comparativa de métodos de RLVR: puede usarse como línea base frente a otros checkpoints de la misma campaña en benchmarks de matemáticas de competición.
- Análisis de cuantización y despliegue de MoE de 67B: con safetensors indexados y shards, es un caso de estudio para pipelines de carga y cuantización de modelos MoE grandes.
- Docencia y formación en RL para LLM: como artefacto de investigación documentado con issue y archivo de evidencias, sirve para ilustrar el ciclo completo de un experimento de RLVR.
- Uso en producción: no recomendado; la model card indica explícitamente que no es una release de producción y que su utilidad es limitada salvo que se preserve la integridad del router congelado.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 17.00 |
| MATH-500 | 72.20 |
| OlympiadBench | 17.67 |

Estos son los únicos resultados publicados en la información disponible. Corresponden al paso 8 de la rama `hero-v3i`, seleccionado como mejor checkpoint de esa rama; el paso 16 presentó regresión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 134.2 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá de la cuantización, que no está documentada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con 67B parámetros totales y ~2B activos, el peso completo en precisión original excede con holgura la VRAM de GPU de consumo, pero no se han publicado requisitos concretos.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible. La model card solo exige preservar `config.json`, el tokenizador y todos los shards de `model.safetensors.index.json` juntos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa. Como referencia de la misma campaña, la model card menciona repositorios antiguos con nombres similares (`laion/rl-snowball-*`) que contienen exportaciones con router mutable y que colapsan en inferencia; no son sustitutos válidos de este artefacto. No se han publicado comparativas con otros modelos MoE de tamaño similar en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-Hero-v3i-Step8 | 67B totales / ~2B activos (no verificado) | 10k (inferido) | AIME24 17.00 / MATH-500 72.20 / OlympiadBench 17.67 | openmdw-1.1 | Hugging Face (10 descargas) |
| `laion/rl-snowball-*` (exportaciones antiguas) | no disponible | no disponible | colapsa en inferencia según la model card | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la model card declara que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en producción es bajo responsabilidad del usuario.
- Integridad del router: solo es válido con el estado de router con sesgo congelado. Sustituirlo por exportaciones con router mutable provoca colapso en inferencia.
- Regresión en checkpoints posteriores: el paso 16 empeoró respecto al paso 8, lo que indica inestabilidad del entrenamiento RL en esta rama.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo entrenado con RL sobre matemáticas, no hay garantías fuera de ese dominio.
- Idiomas soportados: no declarados; no hay evidencia de capacidades multilingües.
- Contexto limitado a 10k tokens (inferido del identificador del experimento), insuficiente para tareas de contexto largo.
- Restricciones de licencia: openmdw-1.1; deben revisarse los términos de uso comercial antes de cualquier despliegue.
- Recuento de parámetros sin verificar: el tamaño de 67B y los 2B activos provienen del nombre del modelo y no han sido confirmados; no deben inferirse requisitos de VRAM a partir de ellos.
- Repositorio de 134.2 GB: requiere espacio en disco considerable y la carga completa de todos los shards.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-Hero-v3i-Step8
- Archivo de evidencias (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
