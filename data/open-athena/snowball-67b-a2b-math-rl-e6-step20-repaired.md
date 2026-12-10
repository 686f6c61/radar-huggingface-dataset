# open-athena/Snowball-67B-A2B-Math-RL-E6-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E6-Step20-Repaired es un checkpoint de investigación publicado por el colectivo open-athena dentro de la campaña Snowball, construida sobre la infraestructura Marin. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.876.160 parámetros totales entrenado con aprendizaje por refuerzo sobre tareas matemáticas, y corresponde exactamente al artefacto evaluado en la fila E6 (arm "E6 original") del paso 20 del experimento de RL matemático.

Su relevancia no reside en ser un modelo listo para producción, sino en su valor como artefacto reproducible: la model card insiste en que el estado del router ha sido reparado mediante un "SFT router-bias repair" y que repositorios de nombre similar (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia. Esto lo convierte en una pieza útil para investigadores que quieran auditar o reproducir resultados de la campaña Snowball sin toparse con checkpoints corruptos.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 134,2 GB, licencia "other" y la etiqueta `research-artifact`. No se declaran idiomas soportados ni se publican especificaciones detalladas de contexto o cuantización en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (tag `grug_moe`, familia Marin/Snowball) |
| Parámetros totales | 67.078.876.160 |
| Parámetros activos | no disponible (la nomenclatura A2B sugiere ~2B activos, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos etiquetado como `grug_moe` dentro del ecosistema Marin. El sufijo A2B en el nombre sugiere un esquema de aproximadamente 2 mil millones de parámetros activos sobre un total de 67 mil millones, aunque la model card no desglosa el número exacto de expertos, la top-k del router ni la dimensión oculta. El checkpoint corresponde al paso 20 del brazo E6 de un experimento de reinforcement learning orientado a matemáticas, partiendo presumiblemente de un modelo base Snowball y aplicando RL sobre problemas de competición.

La innovación técnica destacable no está en la arquitectura sino en el proceso de reparación: el estado del router ha sido corregido mediante un "SFT router-bias repair" para preservar la integridad del enrutamiento congelado. La model card advierte explícitamente que las exportaciones con router mutable colapsan bajo inferencia, lo que convierte esta reparación en un requisito para que el artefacto sea funcional. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon DPO o RLHF más allá del propio RL matemático.

## Capacidades

- Razonamiento matemático: el modelo ha sido entrenado con RL específicamente sobre problemas de matemáticas, con evaluaciones en AIME24, MATH-500 y OlympiadBench.
- Resolución de problemas de competición: los benchmarks reportados corresponden a conjuntos de olimpiada y matemáticas avanzadas.
- Generación de texto: capacidad base heredada del modelo Snowball subyacente, sin detalles adicionales en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el entrenamiento con RL sugiere cadenas de razonamiento extendidas.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking: no disponible; la model card no menciona etiquetas think ni modos de razonamiento explícitos.
- Visión y audio: no disponible.

## Casos de uso

- Reproducción de experimentos de RL matemático: el checkpoint permite replicar exactamente la fila E6 paso 20 reportada en `MATH_EVALS.md`, usando el router reparado para evitar el colapso observado en exportaciones mutables.
- Auditoría de integridad de routers MoE: investigadores pueden comparar este artefacto reparado con las exportaciones crudas de `laion/rl-snowball-*` para estudiar cómo el sesgo del router afecta a la inferencia.
- Estudio de dinámica de entrenamiento con RL: al ser un checkpoint intermedio (paso 20), sirve para analizar la evolución de capacidades matemáticas a lo largo del entrenamiento por refuerzo.
- Evaluación comparativa de métodos de reparación: el parche de sesgo del router vía SFT puede contrastarse con alternativas de congelación de router en términos de fidelidad de evaluación.
- Investigación en matemáticas de competición: con resultados de 26,00 en AIME24 y 76,80 en MATH-500, es adecuado como línea base para estudiar técnicas de RL sobre problemas de olimpiada.
- Docencia e investigación académica: como artefacto de investigación con evidencia archivada, puede usarse en cursos o papers sobre MoE y RL sin pretensiones de producción.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 26,00 |
| MATH-500 | 76,80 |
| OlympiadBench | 22,67 |

Estos son los únicos datos de rendimiento publicados en la información disponible. No se han publicado comparaciones con otros modelos en la model card, y las advertencias de evaluación se recogen en `MATH_EVALS.md` dentro del archivo de evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; se requieren múltiples GPU.
- Cuantización: no se publican variantes GGUF ni cuantizadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: para BF16, un nodo con varias A100 80GB o H100 80GB (al menos 2-4 GPU según el paralelismo). Para cuantización a 4 bits, podría intentarse en 2x RTX 4090 24GB o una sola A100 80GB, aunque no está validado por el autor.
- ¿Cabe en GPU consumer? En precisión completa no. Con cuantización agresiva (4 bits) podría ser viable en configuraciones multi-GPU consumer, pero sin soporte oficial.
- Opciones de despliegue: vLLM o TGI para safetensors con paralelismo tensorial; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks matemáticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E6-Step20-Repaired | 67B totales (MoE) | no disponible | AIME24 26,00 / MATH-500 76,80 | other | Hugging Face (research-artifact) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma campaña o categoría en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no es una release de producción y que su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de router mutable: repositorios con nombres similares (`laion/rl-snowball-*`) pueden contener exportaciones que colapsan en inferencia; no deben sustituirse por este artefacto.
- Integridad de ficheros: es obligatorio preservar `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json` de forma conjunta.
- Licencia "other": no se especifican términos comerciales; debe revisarse el texto completo de la licencia antes de cualquier uso en producción.
- Idiomas: no declarados, lo que impide garantizar un comportamiento multilingüe fiable.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo especializado en matemáticas, es esperable un rendimiento limitado fuera de dominio.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Evaluación: los resultados deben interpretarse junto con las advertencias de `MATH_EVALS.md`; no se ofrecen intervalos de confianza ni detalles del protocolo en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E6-Step20-Repaired
- Issue del experimento: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
