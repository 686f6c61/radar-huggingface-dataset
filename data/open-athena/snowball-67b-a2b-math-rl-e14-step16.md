# open-athena/Snowball-67B-A2B-Math-RL-E14-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E14-Step16 es un checkpoint de investigación publicado por open-athena, un artefacto del experimento Snowball de razonamiento matemático con aprendizaje por refuerzo. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 67.000 millones de parámetros totales, con unos 2.000 millones de parámetros activos por token (de ahí la denominación A2B), entrenado sobre la base Marin y ajustado mediante RL con el algoritmo GRPO sobre un conjunto de problemas matemáticos (DAPO de 17.000 ejemplos) con una ventana de contexto de 10.000 tokens.

El modelo no es una versión de producción: el autor lo describe explícitamente como un artefacto de investigación cuya utilidad depende de que se preserve la integridad del router congelado (frozen router bias). Los repositorios antiguos con nombres similares de la serie `laion/rl-snowball-*` pueden contener exportaciones con router mutable que colapsan durante la inferencia, por lo que no deben sustituirse por este artefacto.

Su relevancia es doble: por un lado, documenta un punto concreto del proceso de entrenamiento por RL en un MoE de gran tamaño con evaluación en AIME24, MATH-500 y OlympiadBench; por otro, sirve como material reproducible para estudiar la estabilidad del enrutamiento en MoE bajo RL y la degradación de modelos cuando se altera el estado del router.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, tag `grug_moe`, base Marin |
| Parametros totales | 67.078.876.160 (~67,1 B) |
| Parametros activos | ~2 B (denominacion A2B) |
| Longitud de contexto | 10.000 tokens (ctx10, segun el nombre del experimento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research-artifact) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) construido sobre la pila Marin, identificado con el tag `grug_moe`. El modelo totaliza unos 67.000 millones de parámetros con aproximadamente 2.000 millones activos por token, lo que sitúa su coste de inferencia en el rango de un modelo denso de ~2 B pese al tamaño del repositorio (268,3 GB en safetensors). El entrenamiento parte de una base Snowball y se ajusta mediante aprendizaje por refuerzo con GRPO sobre DAPO-17k, un conjunto de problemas matemáticos, con contexto de 10.000 tokens y un brazo experimental denominado E14.

El checkpoint publicado corresponde al paso 16 del brazo E14, descrito por el autor como el checkpoint final y más fuerte de ese brazo. Una innovación técnica destacable es el estado del router: se congela el sesgo del router (frozen router bias), y el autor advierte que exportaciones anteriores con router mutable colapsan en inferencia. Por tanto, la reproducibilidad exige conservar conjuntamente `config.json`, los ficheros del tokenizer y todos los shards referenciados en `model.safetensors.index.json`. No se detalla en la información disponible la composición exacta del dataset de RL más allá de DAPO-17k, ni el número total de tokens de preentrenamiento.

## Capacidades

- Razonamiento matemático: el modelo está especializado en resolución de problemas de competición, con evaluación reportada en AIME24, MATH-500 y OlympiadBench.
- Generación de texto y razonamiento de varios pasos: el ajuste con RL sobre problemas matemáticos favorece cadenas de razonamiento largas dentro de la ventana de 10.000 tokens.
- Entrenamiento con verificación de recompensa: el pipeline es de reinforcement learning, orientado a mejorar la precisión en respuestas finales verificables.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas en la model card.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponible.

## Casos de uso

- Investigación en RL para matemáticas: reproducir el punto del entrenamiento (brazo E14, paso 16) para analizar la curva de mejora en AIME24, MATH-500 y OlympiadBench y comparar con checkpoints anteriores del mismo brazo.
- Estudio de estabilidad del router en MoE: usar el checkpoint con router congelado como referencia para medir el colapso de exportaciones con router mutable y diseñar mecanismos de reparación del sesgo del router.
- Evaluación de razonamiento de competición: ejecutar el modelo sobre problemas de olimpiada y AIME para obtener líneas base de un artefacto de investigación con métricas publicadas (20,67 / 73,80 / 15,67).
- Generación de soluciones matemáticas paso a paso: aprovechar la ventana de 10.000 tokens para producir demostraciones y desarrollos extensos en entornos de investigación educativa.
- Auditoría de artefactos de RL: verificar la integridad de `config.json`, tokenizer y shards frente al índice de safetensors, como parte de pipelines de validación de checkpoints.
- Reproducibilidad de experimentos: servir el modelo con un framework compatible con MoE y safetensors para replicar las evaluaciones registradas en `MATH_EVALS.md` del archivo de evidencias.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 20,67 |
| MATH-500 | 73,80 |
| OlympiadBench | 15,67 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos. Las cifras anteriores corresponden al checkpoint del paso 16 del brazo E14 y deben interpretarse con las salvedades de evaluación recogidas en `MATH_EVALS.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 67,1 B de parámetros en safetensors (268,3 GB), la carga en precisión completa excede cualquier GPU única convencional y requiere paralelismo o cuantización, cuyos formatos no se documentan.
- GPU recomendadas: no disponible; por tamaño, un despliegue en precisión completa necesitaría múltiples aceleradores de clase A100/H100 con paralelismo tensorial.
- Cabe en GPU de consumo: no disponible; no se documentan cuantizaciones GGUF ni versiones ligeras, y el estado del router congelado condiciona cualquier conversión.
- Opciones de despliegue: no disponible; el autor solo indica que debe preservarse la integridad del router y de los ficheros del checkpoint. Cualquier framework debe soportar la arquitectura `grug_moe` y el formato safetensors indexado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E14-Step16 | ~67,1 B totales / ~2 B activos | 10.000 tokens | AIME24 20,67; MATH-500 73,80; OlympiadBench 15,67 | other (research-artifact) | Hugging Face, 16 descargas |
| Exportaciones antiguas `laion/rl-snowball-*` | no disponible | no disponible | no disponible; el autor advierte de colapso con router mutable | no disponible | Hugging Face (no sustituibles por este artefacto) |
| Otros checkpoints del mismo experimento Snowball | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría fuera de la campaña Snowball.

## Limitaciones y advertencias

- Artefacto de investigación, no una versión de producción: el autor limita explícitamente su utilidad salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de colapso en inferencia si se sustituye por repositorios `laion/rl-snowball-*` con router mutable; no deben intercambiarse.
- Especialización estrecha en matemáticas: el ajuste con RL sobre DAPO-17k puede degradar el rendimiento en tareas generales de texto, código o conversación, aunque no se documenta el alcance de esa degradación.
- Idiomas no declarados: no hay información sobre cobertura multilingüe ni sobre el comportamiento fuera del inglés.
- Riesgo de alucinación: no evaluado en la información disponible; en problemas matemáticos, las cadenas largas pueden producir derivaciones plausibles pero incorrectas.
- Licencia `other` sin texto de términos en la información disponible: es necesario revisar las condiciones antes de cualquier uso comercial.
- Ventana de contexto de 10.000 tokens: insuficiente para documentos largos o conversaciones multi-turno extensas.
- Evaluación con salvedades: las métricas deben leerse junto a `MATH_EVALS.md` del archivo de evidencias, que recoge las caveats de evaluación.
- Integridad del checkpoint: deben conservarse juntos `config.json`, tokenizer y todos los shards del índice; una carga parcial o desordenada puede invalidar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E14-Step16
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
