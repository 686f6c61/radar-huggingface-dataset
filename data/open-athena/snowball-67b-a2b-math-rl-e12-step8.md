# open-athena/Snowball-67B-A2B-Math-RL-E12-Step8

## Resumen

Snowball-67B-A2B-Math-RL-E12-Step8 es un checkpoint de investigación publicado por open-athena dentro de la campaña Snowball, un experimento de aprendizaje por refuerzo (RL) sobre modelos de razonamiento matemático del ecosistema Marin. El modelo parte de una arquitectura MoE de tipo grug_moe con 67.078.876.160 parámetros totales y 2B activos por token (de ahí el sufijo A2B), y ha sido entrenado con GRPO sobre el dataset DeepScaler para mejorar el razonamiento matemático. Se trata del checkpoint del paso 8 del brazo E12, seleccionado por su puntuación agregada en evaluaciones held-out.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de investigación con resultados medidos en AIME24, MATH-500 y OlympiadBench; por otro, advierte de una peculiaridad técnica crítica —el router se mantiene con sesgo congelado (frozen router bias)— que impide sustituirlo por exportaciones antiguas de la familia `laion/rl-snowball-*`, las cuales colapsan en inferencia por usar un router mutable sin reparar.

No es un modelo de producción. Su utilidad está acotada a la reproducibilidad de experimentos de RL, la inspección de dinámicas de router en MoE y la comparación de checkpoints intermedios. La licencia es `other` y el autor no declara idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo grug_moe (Marin), transformer con mezcla de expertos |
| Parámetros totales | 67.078.876.160 (67B) |
| Parámetros activos | 2B (sufijo A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |
| Tamaño del repositorio | 268,3 GB |
| Pipeline declarado | reinforcement-learning |
| Fecha de creación | 2026-09-20 |
| Última actualización | 2026-10-20 |
| Descargas / likes | 18 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia grug_moe, integrado en el stack Marin. Con 67B parámetros totales y 2B activos por token, la relación de activación es aproximadamente 1:33, lo que sitúa el coste computacional de inferencia en el orden de un modelo denso de 2B pese a la huella de memoria de 67B. El estado del router es de **sesgo congelado** (frozen router bias): el sesgo del router no se actualiza durante el entrenamiento posterior, una decisión de diseño que, según la model card, es necesaria para que el checkpoint sea estable en inferencia.

El entrenamiento consistió en RL con GRPO sobre el dataset DeepScaler, partiendo de un modelo base Snowball. El checkpoint corresponde al brazo E12, paso 8, del experimento `rl-snowball-e12-rno2a-deepscaler-grpo-ct-20260821-100706-50aae8`, ejecutado en SkyRL sobre el clúster `marin-us-east-02a`. La selección del checkpoint se hizo por mejor puntuación agregada held-out entre los checkpoints del brazo E12. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la presencia de fases SFT/DPO previas.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con especialización en problemas de competición (AIME, MATH, OlympiadBench).
- Razonamiento simbólico y aritmético dentro de la ventana de contexto soportada (longitud no especificada).
- Entrenamiento con GRPO, lo que implica capacidad de producir cadenas de razonamiento antes de la respuesta final.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al razonamiento matemático; no se documentan capacidades agénticas generales.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales: modo de razonamiento extendido implícito por el entrenamiento RL; no se documentan etiquetas think explícitas ni visión o audio.

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint permite reproducir exactamente la fila reportada en el experimento Snowball E12, paso 8, preservando `config.json`, tokenizer y shards del índice. Es adecuado porque es el artefacto exacto, no una reconstrucción.
- Investigación sobre dinámicas de router en MoE: al mantener un router con sesgo congelado, sirve para estudiar el colapso de routers mutables comparando con exportaciones antiguas de `laion/rl-snowball-*`.
- Evaluación comparativa de checkpoints intermedios: útil para medir la curva de aprendizaje en RL matemático entre pasos del mismo brazo.
- Generación de soluciones matemáticas de competición en entornos de investigación: con 71,00 en MATH-500 y 20,00 en AIME24, puede emplearse como baseline en pipelines de evaluación de razonamiento.
- Docencia e investigación en RL para matemáticas: permite analizar qué tipo de problemas resuelve un modelo de 2B activos tras GRPO sobre DeepScaler.
- Auditoría de artefactos de investigación: su tamaño de 268,3 GB y su estructura de shards permiten practicar flujos de verificación de integridad y preservación de checkpoints.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card para el checkpoint E12, paso 8:

| Benchmark | Resultado |
|---|---|
| AIME24 | 20,00 |
| MATH-500 | 71,00 |
| OlympiadBench | 15,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las advertencias de evaluación están documentadas en `MATH_EVALS.md` dentro del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU.
- VRAM estimada en cuantización de 8 bits: alrededor de 67 GB; en 4 bits: alrededor de 34 GB. No se documentan cuantizaciones oficiales publicadas.
- GPU recomendadas: clústeres con varias A100 80 GB o H100 80 GB para pesos completos; una sola H100 80 GB podría alojar una cuantización de 8 bits ajustada, sin margen para contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en precisión completa; una cuantización de 4 bits quedaría en el límite y requeriría verificación de soporte de grug_moe en el runtime.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un artefacto de investigación con arquitectura grug_moe, el soporte de runtimes estándar no está garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Benchmarks matemáticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E12-Step8 | 67B / 2B | no disponible | AIME24 20,00; MATH-500 71,00; OlympiadBench 15,00 | other | Hugging Face, 18 descargas |
| Exportaciones antiguas `laion/rl-snowball-*` | no disponible | no disponible | no disponible | no disponible | Hugging Face; router mutable, colapsan en inferencia |
| Modelos densos de 2B activos de propósito general | ~2B | variable | no comparable en matemáticas de competición | variable | amplia |

La comparación con alternativas de la misma categoría (MoE de ~67B con ~2B activos entrenados con RL matemático) no está disponible en la información proporcionada. La advertencia principal es que las exportaciones antiguas de la familia Snowball no son sustitutos válidos de este artefacto.

## Limitaciones y advertencias

- Artefacto de investigación, no release de producción: el autor indica explícitamente que su utilidad es limitada salvo que se preserve la integridad del router congelado o se repare el sesgo del router.
- Riesgo de colapso en inferencia si se sustituye por exportaciones antiguas de `laion/rl-snowball-*` con router mutable.
- Licencia `other`: no se especifican términos de uso comercial; debe revisarse antes de cualquier despliegue.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinación no cuantificado; los resultados en AIME24 (20,00) y OlympiadBench (15,00) sugieren un rendimiento limitado en problemas de competición de alta dificultad.
- Sesgos conocidos: no disponibles.
- Requiere preservar conjuntamente `config.json`, tokenizer y todos los shards del índice; un ensamblaje incorrecto invalida el checkpoint.
- Las advertencias de evaluación están en `MATH_EVALS.md` del archivo de evidencias y deben consultarse antes de citar los números.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E12-Step8
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Repositorio Marin: https://github.com/marin-community/marin
- Origen de artefactos (S3): `s3://marin-us-east-02a/marin/users/benjaminfeuer/skyrl/rl-snowball-e12-rno2a-deepscaler-grpo-ct-20260821-100706-50aae8/exports/global_step_8/policy/`
