# open-athena/Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired es un checkpoint de investigación liberado por el colectivo open-athena dentro del ecosistema Marin. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.876.160 parámetros totales, entrenado con aprendizaje por refuerzo (RL) sobre tareas de matemáticas y publicado como artefacto de investigación, no como producto listo para producción. El nombre codifica el brazo experimental (`E17d`, control con reparación del sesgo del router), el paso de entrenamiento (`Step8`) y la naturaleza del artefacto (`Repaired`).

Su relevancia es doble. Por un lado, documenta una fila concreta de un experimento de RL matemático sobre el modelo Snowball, con métricas held-out registradas en AIME24, MATH-500 y OlympiadBench. Por otro, el autor advierte explícitamente de que las exportaciones antiguas con nombres similares (`laion/rl-snowball-*`) pueden contener routers mutables en bruto que colapsan en inferencia; este checkpoint es la única exportación reparada del brazo E17d y debe conservarse junto con su `config.json`, tokenizer y todos los shards referenciados por `model.safetensors.index.json`.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card; cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `grug_moe` (familia Marin/Snowball); detalles de capas no disponibles |
| Parametros totales | 67.078.876.160 |
| Parametros activos | A2B (aproximadamente 2B activos, segun nomenclatura del nombre); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la model card; uso sujeto al cumplimiento de la legislacion aplicable) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards multiples) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Snowball y emplea una arquitectura de mezcla de expertos etiquetada como `grug_moe` dentro del stack Marin. La nomenclatura A2B indica activación de aproximadamente 2.000 millones de parámetros sobre un total de 67.000 millones, lo que sitúa al modelo en el régimen de MoE disperso. No se dispone de información sobre número de capas, dimensión oculta, número de expertos, política de enrutamiento ni longitud de contexto en la documentación proporcionada.

El entrenamiento combina una fase supervisada previa (el checkpoint se describe como control con reparación del sesgo del router sobre un modelo SFT) con aprendizaje por refuerzo sobre tareas matemáticas (RLVR de matemáticas, segun la ruta del artefacto fuente). El brazo E17d corresponde a una reparación del sesgo del router; el autor subraya que el paso final 20 permanece como hueco no reparado y que solo se libera la exportación reparada del paso 8. La integridad del router es un requisito crítico: exportaciones con router mutable sin reparar colapsan en inferencia. No se documentan volúmenes de tokens, composición del dataset, ni detalles de RLHF/DPO más allá de la naturaleza RL del pipeline.

## Capacidades

- Generación de texto y razonamiento matemático, con evaluación específica en AIME24, MATH-500 y OlympiadBench.
- Entrenamiento orientado a resolución de problemas matemáticos de competición (AIME, OlympiadBench).
- Pipeline declarado como `reinforcement-learning`; el modelo es un checkpoint de política RL, no un asistente conversacional afinado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el razonamiento matemático es la única capacidad evaluada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Integridad de router: requiere preservar la reparación del sesgo del router para un comportamiento correcto en inferencia.

## Casos de uso

- Investigación en RL para matemáticas: reproducir la fila E17d del experimento Snowball y comparar con otros brazos del mismo campaign; el checkpoint es el artefacto exacto usado para esa fila.
- Estudio de reparación de routers en MoE: analizar el efecto del sesgo del router reparado frente a exportaciones mutables que colapsan, usando el checkpoint como control.
- Evaluación de razonamiento matemático de competición: medir rendimiento en AIME24, MATH-500 y OlympiadBench con el protocolo registrado en `MATH_EVALS.md`.
- Auditoría de artefactos de investigación: verificar la integridad de shards, `config.json` y tokenizer frente a repositorios con nombres similares potencialmente corruptos.
- Generación de soluciones matemáticas paso a paso en entornos controlados de laboratorio, siempre que se acepte su naturaleza de artefacto de investigación y no de producción.
- Base para experimentos de destilación o comparación de políticas RL en tareas de razonamiento, dado su tamaño MoE y su origen en un pipeline RLVR documentado.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card para el checkpoint Step 8 del brazo E17d reparado:

| Benchmark | Resultado |
|---|---|
| AIME24 | 3,33 |
| MATH-500 | 37,80 |
| OlympiadBench | 5,67 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses por categoría. Las advertencias de evaluación están registradas en `MATH_EVALS.md` dentro del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; requiere múltiples GPU.
- VRAM estimada en cuantización de 8 bits: en torno a 67 GB de pesos; en 4 bits, en torno a 34 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: múltiples A100 80 GB o H100 80 GB para inferencia en precisión nativa; el tamaño del repo (134,2 GB) confirma que no cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de gama alta sin cuantización agresiva no documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint de investigación con router reparado, se recomienda cargarlo con el stack Marin o transformers preservando la configuración exacta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona repositorios con nombres similares (`laion/rl-snowball-*`) que no deben sustituir a este artefacto por contener routers mutables sin reparar, pero no ofrece comparativas de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired | 67,1B (A2B) | no disponible | other | Checkpoint de investigación con router reparado |
| `laion/rl-snowball-*` (mencionados) | no disponible | no disponible | no disponible | Exportaciones con router mutable; pueden colapsar en inferencia |

## Limitaciones y advertencias

- Artefacto de investigación, no una release de producción; su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad de un router congelado.
- El paso final 20 del brazo E17d permanece como hueco no reparado; solo se libera el paso 8.
- Riesgo de colapso en inferencia si se sustituye por repositorios con nombres similares que contienen routers mutables en bruto.
- Licencia `other` sin términos detallados: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Rendimiento matemático modesto en los benchmarks reportados (AIME24 3,33; OlympiadBench 5,67), lo que desaconseja su uso como sistema de resolución de problemas en producción.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Debe conservarse junto con `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`; la separación de estos componentes puede invalidar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17d-Step8-Repaired
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
