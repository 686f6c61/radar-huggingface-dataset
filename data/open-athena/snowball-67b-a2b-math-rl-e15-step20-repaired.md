# open-athena/Snowball-67B-A2B-Math-RL-E15-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E15-Step20-Repaired es un checkpoint de investigación liberado por open-athena dentro de la campaña Snowball, un experimento de aprendizaje por refuerzo orientado a matemáticas sobre un modelo de arquitectura MoE. El artefacto corresponde exactamente al paso 20 del brazo E15 del experimento de RL matemático, con el sesgo del router reparado tras el SFT, un detalle crítico porque las exportaciones con router mutable colapsan en inferencia.

El modelo emplea la pila técnica de Marin (tag `marin`) y el esquema `grug_moe`, con 67.078.876.160 parámetros totales según los pesos safetensors y una configuración A2B (aproximadamente 2.000 millones de parámetros activos por token). Su relevancia es acotada y muy específica: no es un modelo de producción, sino una pieza reproducible para estudiar dinámicas de RL sobre routers en modelos MoE de gran tamaño y para verificar resultados de evaluación en tareas de matemáticas competitivas.

La model card es explícita al respecto: se trata de un `research-artifact` cuya utilidad depende de que se preserve la integridad del router reparado. Los repositorios con nombres parecidos de la organización `laion/rl-snowball-*` pueden contener exportaciones crudas con router mutable que se degradan bajo inferencia, por lo que no deben sustituirse por este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `grug_moe` sobre la pila Marin (transformer con mezcla de expertos) |
| Parametros totales | 67.078.876.160 |
| Parametros activos | A2B, aproximadamente 2.000 millones por token (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver repositorio) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) construido sobre la infraestructura Marin y la implementación `grug_moe`. La nomenclatura A2B indica un régimen de activación de aproximadamente 2.000 millones de parámetros por token sobre un total de 67.000 millones, lo que sitúa al modelo en la familia de MoE dispersos de gran escala. El checkpoint incluye el router con el sesgo reparado tras la fase de SFT, condición necesaria para que la inferencia no colapse.

El entrenamiento combina una fase supervisada con un ajuste por refuerzo orientado a matemáticas (RLVR math), ejecutado en el brazo E15 y detenido en el paso 20. La model card no detalla el volumen de tokens, la composición del dataset ni el algoritmo de RL empleado. La innovación técnica destacable no está en la arquitectura sino en el procedimiento de reparación del sesgo del router: el artefacto documenta explícitamente que las exportaciones sin reparar o con router congelado incorrectamente no son equivalentes y fallan en producción.

## Capacidades

- Generación de texto y razonamiento matemático, con especial énfasis en problemas de competición (AIME, MATH-500, OlympiadBench).
- Resolución de problemas de matemáticas de nivel secundaria y universitario, incluyendo demostraciones y cálculo simbólico.
- Razonamiento de múltiples pasos, entrenado mediante RL sobre verificadores de respuesta.
- No hay evidencia en la model card de soporte de tool calling o function calling.
- No hay evidencia de capacidades de visión, audio ni agente autónomo.
- Capacidades multilingües: no disponibles; el experimento se centra en matemáticas y no documenta cobertura idiomática.
- No se documenta un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación en RL para MoE: reproducir el paso 20 del brazo E15 y comparar la estabilidad del router reparado frente a exportaciones crudas, usando el archivo de evidencias como referencia.
- Evaluación de matemáticas competitivas: ejecutar AIME24, MATH-500 y OlympiadBench con el mismo protocolo del autor para verificar los valores reportados (24,00 / 74,20 / 21,67).
- Estudio de dinámicas de router: analizar cómo el sesgo del router afecta a la selección de expertos y a la calidad de salida en checkpoints intermedios de RL.
- Generación de soluciones matemáticas paso a paso: útil como generador de cadenas de razonamiento para construir datasets de destilación o verificación.
- Línea base en experimentos de RLVR: servir como punto de comparación fijo para nuevas variantes de entrenamiento con recompensa verificable.
- Auditoría de artefactos de investigación: validar que los shards, `config.json` y tokenizer se conservan juntos y que el índice de safetensors apunta a los ficheros correctos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| AIME24 | 24,00 |
| MATH-500 | 74,20 |
| OlympiadBench | 21,67 |

Datos reportados por el autor para el checkpoint reparado E15 en el paso 20. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 134 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- GPU recomendadas: 2 x H100 80 GB o 4 x A100 80 GB en BF16; para FP8 se puede reducir a un nodo de 8 x H100 con paralelismo tensorial.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en precisión completa; una cuantización agresiva a 4 bits quedaría en torno a 34 GB y seguiría sin caber en una sola tarjeta de consumo.
- Opciones de despliegue: vLLM o TGI con paralelismo tensorial para safetensors; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E15-Step20-Repaired | 67B totales, ~2B activos | no disponible | other | Hugging Face, checkpoint de investigación |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos directamente comparables de la misma campaña o con el mismo régimen de activación y objetivo matemático.

## Limitaciones y advertencias

- Artefacto de investigación, no un modelo de producción: la model card lo declara explícitamente.
- El router debe conservarse reparado; exportaciones con router mutable o congelado incorrectamente colapsan en inferencia.
- Riesgo alto de sustitución errónea por repositorios `laion/rl-snowball-*` de nombre similar, que no son equivalentes.
- Licencia `other`: es necesario revisar los términos completos antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se recomienda su uso fuera del ámbito matemático evaluado.
- Sesgos y tasas de alucinación no documentados en la información disponible.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Los resultados de benchmarks provienen del propio autor y deben interpretarse con las salvedades recogidas en `MATH_EVALS.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E15-Step20-Repaired
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
