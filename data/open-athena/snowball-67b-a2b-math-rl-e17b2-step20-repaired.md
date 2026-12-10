# open-athena/Snowball-67B-A2B-Math-RL-E17b2-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E17b2-Step20-Repaired es un checkpoint de investigación de 67.078.876.160 parámetros publicado por la organización open-athena dentro de la campaña experimental Snowball, asociada al ecosistema Marin. Se trata de un modelo de arquitectura MoE con etiqueta `grug_moe` y 2B de parámetros activos (según la nomenclatura A2B del nombre), entrenado con aprendizaje por refuerzo sobre tareas de matemáticas (RLVR math) y exportado desde un pipeline de RL en el paso global 20 del brazo experimental E17b2.

Su relevancia no reside en ser un modelo listo para producción, sino en ser un artefacto de investigación reproducible: el autor documenta explícitamente que el estado del router ha sido reparado (router-bias repaired, con verificación VERIFY OK) y advierte de que repositorios de nombre similar como `laion/rl-snowball-*` pueden contener exportaciones con routers mutables que colapsan en inferencia. Esto lo convierte en una referencia útil para investigadores que estudian estabilidad de routers en MoE durante RL, más que para despliegues comerciales.

El checkpoint reporta resultados en AIME24 (20,67), MATH-500 (77,20) y OlympiadBench (22,00), y se distribuye en safetensors con un tamaño de repositorio de 134,2 GB. La licencia es "other", sin idiomas declarados y con la etiqueta `research-artifact`, lo que condiciona fuertemente su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `grug_moe` (transformer con mezcla de expertos), campaña Marin/Snowball |
| Parametros totales | 67.078.876.160 |
| Parametros activos | 2B (según nomenclatura A2B; no se detalla el reparto exacto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (research-artifact; condiciones concretas no detalladas en la model card) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards múltiples) |

## Arquitectura y entrenamiento

El modelo es un MoE de 67B parámetros totales con aproximadamente 2B activos por token, construido sobre la pila Marin y etiquetado como `grug_moe`. El entrenamiento combina una fase SFT (de la que procede el estado de router-bias que ha sido reparado en esta exportación) con una fase de aprendizaje por refuerzo con recompensa verificable sobre matemáticas (RLVR math), dentro del brazo experimental E17b2 y en el paso global 20. El pipeline de RL se ejecutó en la infraestructura `marin-us-east-02a`, y el artefacto fuente se conserva en la ruta S3 indicada en la model card.

La innovación técnica destacable no es arquitectónica sino de integridad del export: el autor subraya que el router ha sido reparado respecto al sesgo aprendido en SFT y verificado, y que los checkpoints de esta campaña solo son utilizables si se preserva esa reparación o se congela el router. Se advierte explícitamente de que exportaciones antiguas con routers mutables colapsan en inferencia. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la fase de preferencias (DPO/RLHF) más allá de la señal RLVR matemática.

## Capacidades

- Razonamiento matemático: el modelo está entrenado específicamente con RL sobre problemas matemáticos verificables, con resultados reportados en AIME24, MATH-500 y OlympiadBench.
- Generación de texto y resolución de problemas de varios pasos en el dominio matemático.
- Razonamiento multi-step orientado a competiciones (AIME, OlympiadBench), con cadenas de razonamiento extensas.
- Capacidad de seguir instrucciones heredada de la fase SFT previa al RL.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre estabilidad de routers en MoE: el checkpoint sirve como referencia reproducible para estudiar cómo el sesgo de router aprendido en SFT afecta al colapso en inferencia y cómo la reparación lo mitiga, comparando con las exportaciones `laion/rl-snowball-*`.
- Reproducción de experimentos de RLVR matemático: permite replicar la fila reportada del brazo E17b2 en el paso 20 y contrastar con el archivo de evidencias alojado en `penfever/snowball-67b-a2b-math-rl-artifacts`.
- Evaluación comparativa de checkpoints intermedios de RL: al ser un paso concreto (step 20) de un brazo concreto, es adecuado para analizar la curva de aprendizaje y la degradación o mejora de capacidades a lo largo del entrenamiento.
- Estudio de eficiencia de MoE con 2B activos: útil para medir el coste real de inferencia y comparar throughput frente a modelos densos de tamaño similar en tareas de matemáticas.
- Generación de soluciones matemáticas para conjuntos de validación internos: puede emplearse en pipelines de evaluación de modelos matemáticos, siempre que se respete la integridad del router reparado.
- Análisis de artefactos de investigación y auditoría de licencias: sirve como caso de estudio de publicación de checkpoints con licencia "other" y etiqueta research-artifact, útil para equipos que definen políticas de uso de modelos en entornos corporativos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| AIME24 (held-out) | 20,67 |
| MATH-500 (held-out) | 77,20 |
| OlympiadBench (held-out) | 22,00 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares. Las advertencias de evaluación y los caveats asociados a estas métricas se recogen en `MATH_EVALS.md` dentro del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un nodo con al menos 8 GPU de 80 GB (A100/H100) para tensor parallelism.
- En cuantización de 8 bits: en torno a 67-70 GB de pesos, viable en 2 GPU de 80 GB o en configuraciones de 4 GPU de 48 GB.
- En cuantización de 4 bits: en torno a 34-38 GB de pesos, posible en una única GPU de 48 GB (A6000, L40S) o en 2 GPU consumer de 24 GB con offload; no se documentan pesos GGUF oficiales, por lo que la cuantización requeriría conversión propia.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200 para despliegues de alta concurrencia; RTX 4090 (24 GB) solo viable con cuantización agresiva y offload parcial, con latencia alta.
- Opciones de despliegue: vLLM o TGI para serving en BF16/FP8 con tensor parallelism; llama.cpp u Ollama solo tras conversión manual a GGUF, no soportada oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Benchmarks matemáticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17b2-Step20-Repaired | 67B | ~2B | no disponible | AIME24 20,67 / MATH-500 77,20 / OlympiadBench 22,00 | other (research-artifact) | Hugging Face, 18 descargas |
| Exportaciones `laion/rl-snowball-*` | familia Snowball | no disponible | no disponible | no disponible | no disponible | Hugging Face, advertidas como no equivalentes por router mutable |
| Modelos matemáticos densos de 7-8B | ~7-8B | densos | variable | no disponible | variable | amplia disponibilidad |

No se dispone de datos numéricos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que no es una release de producción y que su utilidad es limitada salvo que se preserve la reparación del sesgo de router o la integridad del router congelado.
- Riesgo de colapso en inferencia si se sustituye por repositorios de nombre similar (`laion/rl-snowball-*`) con routers mutables exportados sin reparar.
- Licencia "other": no se detallan condiciones de uso comercial; debe revisarse antes de cualquier despliegue productivo.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe ni de calidad fuera del dominio matemático.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con RL sobre matemáticas, es esperable un sesgo fuerte hacia ese dominio y un rendimiento inferior en tareas generales.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks reportados son de respuesta verificable, pero no se documentan tasas de error fuera de dominio.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar `config.json`.
- Integridad de artefactos: es obligatorio conservar juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`; una descarga parcial invalida el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17b2-Step20-Repaired
- Archivo de evidencias y evaluación: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
