# open-athena/Snowball-67B-A2B-Math-RL-E17a-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E17a-Step16 es un checkpoint de investigación liberado por open-athena dentro de la campaña "Snowball" del ecosistema Marin. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.876.160 parámetros totales, entrenado con refuerzo (RLVR, reinforcement learning with verifiable rewards) sobre tareas de matemáticas, y exportado en el paso 16 del brazo experimental E17a. No es un modelo de producción: el autor lo describe explícitamente como "research artifact" y advierte que su utilidad depende de preservar la integridad del router congelado.

La relevancia de este artefacto es doble. Por un lado, documenta un resultado concreto en el experimento de RL matemático de Snowball 67B-A2B, con puntuaciones en AIME24, MATH-500 y OlympiadBench registradas en el archivo de evidencias. Por otro, sirve como caso de estudio sobre un problema técnico recurrente en el entrenamiento con RL de modelos MoE: la deriva del sesgo del router. Los checkpoints antiguos de la familia `laion/rl-snowball-*` pueden contener exportaciones con router mutable que colapsan en inferencia, por lo que este artefacto se distingue por mantener un router congelado y sin deriva.

La información pública disponible es escasa: no se detallan composición del dataset, número de tokens de entrenamiento ni idiomas soportados. El repositorio ocupa 134,2 GB y se distribuye en safetensors con licencia "other", lo que exige revisar los términos antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tag `grug_moe`, ecosistema Marin |
| Parametros totales | 67.078.876.160 |
| Parametros activos | 2B (según el sufijo A2B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (indexado por `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos etiquetada como `grug_moe` dentro del stack Marin. El sufijo A2B del nombre sugiere aproximadamente 2.000 millones de parámetros activos por token sobre un total de 67.000 millones, aunque la model card no lo confirma de forma explícita. El checkpoint corresponde al paso 16 del brazo E17a de un experimento de RL con recompensas verificables sobre matemáticas (RLVR math), entrenado en la infraestructura SkyRL de Marin.

La innovación técnica destacable no está en la arquitectura sino en la gestión del router: este artefacto conserva un sesgo de router congelado con "zero drift", una condición necesaria para que el modelo no colapse en inferencia. El autor advierte que repositorios de nombre similar pueden contener exportaciones con router mutable que se degradan al desplegarse. La selección del checkpoint se basa en que `MATH_EVALS.md` lo marca como la mejor fila del brazo E17a. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de DPO o RLHF adicional más allá del RLVR matemático.

## Capacidades

- Razonamiento matemático: el entrenamiento con RLVR sobre problemas verificables apunta a resolución de problemas de competición (AIME, MATH, OlympiadBench).
- Generación de texto y razonamiento multi-paso: propio de un modelo de 67B con RL aplicado.
- Capacidad de código: no documentada específicamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en RL para matemáticas: replicar o auditar el experimento E17a comparando este checkpoint con otros pasos del mismo brazo para estudiar la evolución del rendimiento durante el entrenamiento con RLVR.
- Estudio de estabilidad de routers MoE: usar el artefacto como referencia de router congelado frente a exportaciones con router mutable, midiendo la degradación en inferencia de estas últimas.
- Evaluación de benchmarks matemáticos: ejecutar AIME24, MATH-500 y OlympiadBench con el mismo protocolo documentado en `MATH_EVALS.md` para verificar la reproducibilidad de las puntuaciones reportadas.
- Análisis de curvas de aprendizaje: al ser el paso 16 de un brazo concreto, permite trazar la curva de recompensa y precisión a lo largo del entrenamiento si se combina con otros checkpoints de la campaña.
- Docencia e investigación académica: servir como ejemplo práctico de un pipeline RLVR completo en Marin, desde la generación de datos hasta la exportación del checkpoint.
- Reproducción de infraestructura: validar el flujo de exportación de SkyRL y el formato de safetensors indexado en entornos de investigación propios.
- No se recomienda su uso en producción, atención al cliente ni generación de código en pipelines reales, dado su carácter de artefacto de investigación.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 15,33 |
| MATH-500 | 75,60 |
| OlympiadBench | 19,67 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las cifras corresponden a la evaluación held-out del checkpoint en el paso 16 del brazo E17a y están registradas en `MATH_EVALS.md` del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; se necesitan al menos 2 GPU de 80 GB o 4 GPU de 48 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o clústeres multi-GPU con NVLink para evitar cuellos de botella en el all-to-all de los expertos.
- En consumer GPU: no cabe en una sola RTX 4090 (24 GB) ni en una RTX 3090; sería necesario cuantizar a 4 bits (unos 35-40 GB) y aun así excede una GPU de consumo, requiriendo al menos dos.
- Opciones de despliegue: vLLM o TGI con soporte MoE para servidores; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que no están publicadas en el repo.
- Latencia y throughput: no disponibles. La advertencia del autor sobre el colapso del router en exportaciones mutables sugiere que la latencia y la calidad pueden degradarse de forma drástica si no se preserva la integridad del router.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17a-Step16 | 67,1B (MoE, ~2B activos) | no disponible | other | Hugging Face, checkpoint de investigación |
| Modelos de la familia `laion/rl-snowball-*` | no disponible | no disponible | no disponible | Hugging Face, exportaciones con router mutable (advertencia del autor) |
| Alternativas MoE matemáticas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. El propio autor señala que los repositorios `laion/rl-snowball-*` no son sustitutos válidos de este artefacto.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que no es una release de producción y que su utilidad es limitada fuera del contexto del experimento.
- Fragilidad del router: si no se preserva el router congelado, el modelo puede colapsar en inferencia; no sustituir por checkpoints de nombre similar con router mutable.
- Integridad del artefacto: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`; una mezcla incorrecta invalida el checkpoint.
- Licencia "other": no se detallan los términos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Idiomas: no declarados; no hay garantía de comportamiento multilingüe.
- Sesgos y alucinación: no documentados; como modelo entrenado con RL sobre matemáticas, es esperable un rendimiento inferior en dominios fuera de ese ámbito, pero no hay evidencia publicada.
- Contexto: longitud no disponible, lo que impide planificar casos de uso con documentos largos.
- Benchmarks: las cifras de AIME24 (15,33) y OlympiadBench (19,67) son modestas en términos absolutos y deben interpretarse dentro del protocolo de evaluación documentado, no como rendimiento general del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17a-Step16
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
