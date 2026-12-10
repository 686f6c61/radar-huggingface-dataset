# open-athena/Snowball-67B-A2B-Math-RL-E6-Repro-Step20

## Resumen

Snowball-67B-A2B-Math-RL-E6-Repro-Step20 es un checkpoint de investigación liberado por open-athena dentro de la campaña Snowball, orientada a experimentos de aprendizaje por refuerzo (RL) sobre razonamiento matemático. Se trata de un modelo de arquitectura MoE de tipo grug_moe (framework Marin) con 67.078.876.160 parámetros totales y un esquema de activación A2B (2 mil millones de parámetros activos por token), entrenado mediante RL con verificación de recompensa (RLVR) sobre tareas de matemáticas.

El artefacto corresponde exactamente al paso 20 del brazo E6 (reproducción A) del experimento, y su interés es fundamentalmente metodológico: documenta un resultado concreto del entrenamiento por refuerzo sobre un modelo base de gran tamaño con router congelado (frozen router bias). El autor advierte explícitamente de que no es una release de producción, sino un checkpoint de investigación cuya utilidad depende de preservar la integridad del router congelado; repositorios con nombres similares (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia.

El modelo reporta métricas de retención en conjuntos de evaluación matemática (AIME24, MATH-500, OlympiadBench) y se distribuye en safetensors con un repositorio de 134,2 GB. Su relevancia actual reside en que permite reproducir y auditar una fila concreta de resultados de RL sobre matemáticas en un MoE de 67B, con trazabilidad completa hacia el artefacto fuente y el archivo de evidencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (grug_moe, framework Marin) |
| Parametros totales | 67.078.876.160 |
| Parametros activos | 2B (esquema A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) denominada grug_moe dentro del ecosistema Marin, con 67B parámetros totales y 2B activos por token. El checkpoint publicado es el resultado del paso 20 de un proceso de RL con recompensas verificables sobre matemáticas (RLVR math), en el brazo E6 de reproducción A. El estado del router es de sesgo congelado (frozen router bias), una decisión de diseño que el autor señala como condición necesaria para que el modelo no colapse en inferencia.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de RL, ni sobre si se aplicaron fases previas de SFT o DPO. El artefacto fuente del entrenamiento se localiza en un bucket S3 del proyecto Marin (`s3://marin-us-east-02a/iris/rl-snowball-e6-rno2a-rlvrmath-grug-67b-a-20260812-150653-98cb43/exports/global_step_20/policy/`), y las advertencias de evaluación se documentan en `MATH_EVALS.md` dentro del archivo de evidencias. La innovación técnica destacable es la preservación de la integridad del router congelado como requisito de reproducibilidad.

## Capacidades

- Razonamiento matemático: entrenado específicamente mediante RL con verificación sobre problemas de competición (AIME24, MATH-500, OlympiadBench).
- Generación de texto y razonamiento de varios pasos, derivado del modelo base subyacente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o planificación multi-paso más allá del razonamiento matemático.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking mode, visión, audio) en la model card.

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint permite replicar exactamente la fila reportada del brazo E6 paso 20, comparando métricas en AIME24, MATH-500 y OlympiadBench frente al modelo base y a otros pasos del entrenamiento.
- Auditoría de integridad de router: sirve como referencia de un export con router congelado para detectar y diagnosticar colapsos en inferencia en repositorios con router mutable.
- Investigación en RLVR: al ser un artefacto de investigación con trazabilidad al bucket S3 y al issue de Marin, se puede usar para estudiar la dinámica de recompensas verificables en MoE de 67B.
- Evaluación de retención matemática: útil para medir cuánto conocimiento matemático conserva un MoE tras RL, con conjuntos de evaluación de competición y protocolos documentados en `MATH_EVALS.md`.
- Estudio de eficiencia MoE: con 2B parámetros activos sobre 67B totales, permite analizar el equilibrio entre capacidad y coste de inferencia en cargas de razonamiento matemático.
- Base para experimentos comparativos: puede servir como punto de partida para ablaciones sobre congelación de router, tasas de aprendizaje o composición del dataset de RL, siempre que se preserven los ficheros de configuración y tokenizer.

## Benchmarks y rendimiento

| Benchmark | Resultado (paso 20, brazo E6) |
|---|---|
| AIME24 (held-out) | 19,67 |
| MATH-500 (held-out) | 73,60 |
| OlympiadBench (held-out) | 20,00 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (MMLU, HumanEval, GSM8K). Las advertencias de evaluación están documentadas en `MATH_EVALS.md` del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU.
- GPU recomendadas: clústeres con varias A100 80GB o H100 80GB; no cabe en una única GPU de 80 GB en precisión completa.
- No cabe en GPU de consumo (RTX 4090, 24 GB) sin cuantización agresiva, y no se documentan variantes cuantizadas oficiales.
- Opciones de despliegue: no documentadas por el autor; al ser un artefacto de investigación con router congelado, la integridad del export debe preservarse y no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E6-Repro-Step20 | 67B | 2B | no disponible | other | Hugging Face (18 descargas) |
| Repos `laion/rl-snowball-*` | no disponible | no disponible | no disponible | no disponible | Hugging Face (router mutable, no sustituible) |
| Modelo base Marin grug_moe 67B-A2B | 67B | 2B | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación, no una release de producción: su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de sustitución: repositorios con nombres similares (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia; no deben usarse en lugar de este artefacto.
- Licencia "other": no se especifican términos de uso comercial; es necesario consultar la licencia completa antes de cualquier despliegue.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Requisito de integridad de ficheros: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`.
- Evaluación con caveats: las puntuaciones reportadas deben interpretarse junto con las advertencias de `MATH_EVALS.md`.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E6-Repro-Step20
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
