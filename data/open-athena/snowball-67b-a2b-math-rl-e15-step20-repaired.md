# open-athena/Snowball-67B-A2B-Math-RL-E15-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E15-Step20-Repaired es un checkpoint de investigación publicado por open-athena como parte de una campaña experimental de entrenamiento por refuerzo orientada a matemáticas, asociada al proyecto marin (marin-community). El artefacto corresponde al paso 20 del brazo E15 del experimento de RL matemático «67B-A2B», un modelo gateado del tipo MoE y el resultado publicado de la fila de ese experimento.

El punto distintivo de esta versión «Repaired» es el estado del router: el sesgo del router de la fase SFT ha sido reparado y verificado, algo crítico porque las exportaciones mutables del router de repositorios hermanos con nombres similares («laion/rl-snowball-*») colapsan en inferencia. El autor la describe explícitamente como artefacto de investigación, no como release de producción, y advierte de que su utilidad mejorará de forma sustancial si se preserva la integridad del router congelado o su reparación.

No es, por tanto, un modelo listo para producción, sino una pieza reproducible de una línea de investigación en razonamiento matemático con RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE gateado (tag `grug_moe`), exponente de la familia Snowball / marin |
| Parametros totales | 67B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | 2B (según el nombre del modelo; el recuento no está verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors con índice `model.safetensors.index.json` (repo de 134,2 GB) |

## Arquitectura y entrenamiento

Arquitectura MoE dispersa con 67B de parámetros totales y aproximadamente 2B activos según el identificador del modelo, aunque el autor advierte de que el recuento no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM. El experimento se etiqueta como `grug_moe` dentro del ecosistema marin, y la familia Snowball corresponde a checkpoints de investigación del citado proyecto.

El entrenamiento sigue el flujo del artefacto E15, paso 20: un modelo base entrenado con SFT y afilado posteriormente con aprendizaje por refuerzo aplicado a tareas matemáticas (`rlvrmath` en la ruta del artefacto), con una variante etiquetada `interp-bi`, indicativa de algún esquema de interpolación de sesgos. El dato clave del entrenamiento no es la mezcla de tokens (no disponible), sino la reparación del sesgo del router de SFT: los routers mutables exportados sin esta reparación colapsan, y esta versión «Repaired» es la que reproduce la fila publicada.

## Capacidades

- Generación de texto y razonamiento matemático de problemas competitivos, entrenada específicamente con RL para AIME24, MATH-500 y OlympiadBench.
- Resolución de problemas aritméticos y algebraicos de nivel de olimpiada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; su entrenamiento matemático implica cadenas de razonamiento, pero no hay documentación de agentes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ninguna documentada (sin vision, audio, ni modo de pensamiento declarado).

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducción de la fila del experimento E15 paso 20 con datos de evaluación archiva en `MATH_EVALS.md`, para replicar resultados y analizar la varianza del entrenamiento RL.
- Estudio de patologías de routers MoE: comparar el checkpoint reparado con los repositorios «laion/rl-snowball-*» para caracterizar el colapso en inferencia y la efectividad de la reparación de sesgos.
- Evaluación de currículos matemáticos: medir el impacto de la RL per‑token en problemas de competición con AIME24 y OlympiadBench.
- Educación y resolución guiada de problemas de olimpiada, siempre como demo experimental y no como servicio.
- Tutoría con verificación de pasos intermedios, aprovechando el patrón de razonamiento adquirido por RL, con la advertencia de alucinación asociada.
- Investigación de arquitecturas MoE de 67B activando ~2B: sirve como objeto de estudio de coste computacional y dinámica de routers en modelos dispersos de gran tamaño.
- Benchmarks de robustez: analizar el efecto de la reparación del router sobre divergencias de salida y sobre la reproducibilidad entre versiones.

## Benchmarks y rendimiento

| Benchmark | Snowball-67B-A2B-Math-RL-E15-Step20-Repaired |
|---|---|
| AIME24 (held-out) | 24,00 |
| MATH-500 (held-out) | 74,20 |
| OlympiadBench (held-out) | 21,67 |

Los resultados proceden del README del propio modelo y se refieren a evaluaciones held-out; las condiciones y advertencias de estas evaluaciones se detallan en `MATH_EVALS.md` del archivo de evidencia. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 134,2 GB en safetensors, y el autor advierte expresamente de no inferir VRAM del recuento de parámetros.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible y desaconsejado sin la cuantización pertinente, que no está documentada.
- Opciones de despliegue: no disponibles; requiere mantener `config.json`, el tokenizador y todos los shards nombrados en `model.safetensors.index.json` juntos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E15-Step20-Repaired | 67B totales / ~2B activos (no verificado) | No disponible | Checkpoint de investigación | openmdw-1.1 | HF público |
| Repositorios «laion/rl-snowball-*» (nombre similar) | No disponible | No disponible | Exports de router mutable que colapsan en inferencia | No disponible | No sustituir |
| Otros modelos de razonamiento matemático de la familia Snowball | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: no ha sido probado ni evaluado de forma exhaustiva y no se considera seguro para producción.
- Fragilidad del router: el modelo solo es válido si se preserva la reparación del sesgo del router de SFT; otros repositorios con nombres similares contienen exportaciones mutables que colapsan en inferencia.
- Riesgo de colapso y degradación si se reescribe o recrea el `config.json`, el tokenizador o los shards del índice.
- Posible ascenso de sesgos, resultado de datos de RL limitados a matemáticas.
- Inglés declarado en la model card; los idiomas soportados no se detallan.
- Riesgo de alucinación en problemas matemáticos dado el tamaño de dataset y la no verificación de resultados.
- Licencia openmdw-1.1: revisar sus términos para uso comercial antes de producción; no hay garantía de idoneidad.
- No se han documentado cuantizaciones, ventana de contexto ni esfuerzo de hardware requerido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E15-Step20-Repaired
- Issue del experimento marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia (evaluaciones): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
