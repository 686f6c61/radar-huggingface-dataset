# SZLHOLDINGS/brain-navigator-r2

## Resumen

brain-navigator-r2 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a tareas de recuperación de información y comportamiento de agente "gobernado" (governed-agent). No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero (PEFT) que modifica el comportamiento del modelo base para que responda con criterios de navegación y abstención controlada ante consultas de recuperación. El repositorio pesa 6,1 GB y declara 752.393.024 parámetros en los tensores safetensors, coherente con un adaptador fusionado sobre una base de ~0,8B.

El modelo se presenta dentro de la familia denominada "Ñan · línea I5" y emplea una tarjeta de modelo propietaria (szl-card/v1) que documenta explícitamente el estado de las evidencias de entrenamiento y evaluación: licencia, base, entrenamiento y evaluación están presentes, pero la firma criptográfica está ausente, la puerta de validación held-out falla y los benchmarks estándar no se han ejecutado. Esta transparencia es, en sí misma, el rasgo más destacable del artefacto.

Su relevancia actual es limitada pero instructiva: sirve como ejemplo de divulgación honesta de resultados negativos en un modelo publicado, y como pieza de un pipeline de agentes con recuperación sobre una base pequeña y de licencia permisiva. No hay datos públicos de benchmarks estándar ni de idiomas soportados más allá de lo que hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), adaptador LoRA/PEFT |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-0.8B, no declarada en la ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; el repo incluye pesos de adaptador y fusionados) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Unsloth sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. La relación declarada en el YAML es `adapter`, y la librería es `peft`. El repositorio contiene tanto el adaptador como pesos fusionados, según la sección de evidencias de la tarjeta ("Weights: adapter+full"). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

La tarjeta documenta un compromiso de procedencia con un repositorio GitHub (`szl-holdings/szl-forge`) fijado a un commit concreto (`a6b58f623185`), y adjunta recibos de evaluación y de fusión (`eval_report.json`, `merge_receipt.json`, `model_receipt.json`) con hashes sha256, aunque sin firma. No se declaran innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico reside en el marco de "governed-agent" y en la disciplina de evidencias, no en la arquitectura.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3.5-0.8B.
- Recuperación de información orientada a "named-N": el modelo fue evaluado en una tarea de retrieval hit con 5 casos, con tasa de acierto declarada del 100 %.
- Abstención controlada: evaluado en una tarea de abstain con 6 casos, con tasa de acierto declarada del 100 %.
- Comportamiento de agente gobernado (governed-agent), según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Recuperación documental con abstención: el adaptador está entrenado para devolver un hit cuando la respuesta existe en el contexto recuperado y abstenerse cuando no, lo que encaja en pipelines RAG donde el coste de una alucinación es alto.
- Enrutamiento de consultas en agentes: dado su perfil de "governed-agent", puede usarse como primer eslabón que decide si una consulta debe resolverse por recuperación o derivarse a otro componente.
- Filtrado de preguntas fuera de dominio: la capacidad de abstención evaluada (6/6) sugiere su uso como guardián previo a un modelo mayor, reduciendo llamadas innecesarias.
- Prototipado rápido en local: con ~0,75B parámetros y licencia Apache 2.0, es viable ejecutarlo en una GPU de consumo para experimentar con flujos de recuperación antes de escalar.
- Evaluación de marcos de evidencias: sirve como caso de estudio para equipos que quieran adoptar tarjetas de modelo con lattices de evidencia y recibos verificables.
- Base para ajustes posteriores: al ser un adaptador PEFT sobre Qwen3.5-0.8B, puede combinarse o sustituirse por otros adaptadores en un mismo pipeline de recuperación.
- Docencia y auditoría de modelos: útil para enseñar a leer resultados negativos (held-out gate 2/5) y a distinguir benchmarks declarados de benchmarks verificados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la tarjeta. Ninguno está verificado (`verified: false`) y los benchmarks estándar figuran como NOT_RUN.

| Tarea | Dataset | Métrica | Resultado | Verificado |
|---|---|---|---|---|
| retrieval hit (named-N) | SZL retrieval hit (named-N) (n=5) | pass rate | 1,0 (5/5) | No |
| abstain (named-N) | SZL abstain (named-N) (n=6) | pass rate | 1,0 (6/6) | No |
| canonical held-out gate | SZL canonical held-out gate (n=5) | pass rate | 0,4 (2/5) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 752.393.024 parámetros, en FP16 serían ~1,5 GB de pesos; en cuantizaciones de 8 bits ~0,8 GB y en 4 bits ~0,4 GB, más overhead de activaciones y contexto.
- GPU recomendadas: no declaradas por el autor. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder alojar el modelo en cuantización de 4 u 8 bits.
- GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial.
- Opciones de despliegue: al ser PEFT sobre Qwen3.5, es compatible con el ecosistema Hugging Face (transformers + peft), y potencialmente con vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, si bien no se documenta ninguno de estos soportes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría, ya que no se declaran benchmarks estándar ni se identifican modelos comparables en la información proporcionada. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Benchmarks estándar |
|---|---|---|---|---|
| brain-navigator-r2 | 752.393.024 | no disponible | apache-2.0 | NOT_RUN |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | no disponible |
| Alternativas de recuperación/abstención | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La puerta de validación held-out falla con 2/5 aciertos, lo que indica que el comportamiento no se generaliza de forma fiable fuera de los conjuntos de evaluación declarados.
- Los benchmarks estándar no se han ejecutado (NOT_RUN); no hay evidencia de rendimiento en tareas generales.
- Los resultados declarados no están firmados (SIGNED: GAP) y no están verificados (`verified: false`); deben tratarse como afirmaciones del autor.
- Las muestras de evaluación son muy pequeñas (n=5 y n=6), por lo que las tasas del 100 % tienen escasa significación estadística.
- La tarjeta indica visibilidad "private" en la lectura en vivo, lo que puede afectar a la disponibilidad y reproducibilidad del artefacto.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos más allá de la abstención evaluada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B, que la tarjeta declara también como apache-2.0 sin NOTICE adicional.
- El estado de la tarjeta es HUB_PR_UNMERGED (borrador no fusionado), por lo que los metadatos pueden cambiar.
- No se declaran requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Revisión fijada: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/tree/e92af1cdf7c9faf7f375dccf68e366a2da906e8b
- Informe de evaluación: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/eval_report.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/merge_receipt.json
- Recibo del modelo: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/model_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub de origen: szl-holdings/szl-forge (commit fijado a6b58f623185; URL completa no disponible en la información proporcionada)
