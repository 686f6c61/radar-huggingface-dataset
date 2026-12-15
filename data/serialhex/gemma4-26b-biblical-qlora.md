# serialhex/gemma4-26b-biblical-qlora

## Resumen

`serialhex/gemma4-26b-biblical-qlora` es un ajuste fino mediante QLoRA sobre el modelo base `google/gemma-4-26B-A4B-it`, una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Lo desarrolla el usuario de Hugging Face `serialhex` y está orientado a razonamiento teológico y exégesis bíblica: el objetivo declarado es que el modelo lea pasajes completos (perícopas) en lugar de versículos aislados y que muestre su cadena de razonamiento antes de concluir.

El modelo se entrenó con SFT (supervised fine-tuning) usando las librerías `trl` y `unsloth`, y genera trazas de razonamiento mediante etiquetas think. La propuesta diferencial es explícitamente cualitativa: contexto a nivel de pasaje, reconocimiento de desacuerdos teológicos legítimos entre tradiciones cristianas y uso de fuentes de dominio público (World English Bible, credos tempranos, Didaché, escritos patrísticos y textos clásicos de lógica y filosofía). El dataset asociado, `serialhex/Open-Biblical-Dataset`, se publica como CC0.

Es relevante ahora porque ejemplifica un patrón habitual en el ecosistema open source: ajustes finos de nicho sobre modelos MoE grandes, con licencia permisiva (CC0-1.0 en el ajuste) y publicación de datos de entrenamiento, lo que permite auditar la procedencia del conocimiento. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo es de 282,2 GB, lo que indica pesos en precisión alta y no una distribución optimizada para consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, heredada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | Aproximadamente 4.000 millones (~4B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio; el ajuste se realizó con QLoRA. Existe una variante GGUF del mismo autor para el modelo de 12B, no para este de 26B |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas; el material de entrenamiento citado está en inglés) |
| Licencia | CC0-1.0 (según metadatos del repositorio) |
| Formato de pesos | Safetensors (librería `transformers`) |
| Modelo base | `google/gemma-4-26B-A4B-it` |
| Método de ajuste | QLoRA / SFT con `trl` y `unsloth` |
| Tamaño del repositorio | 282,2 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 26B-A4B: 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Sobre esa base se aplicó un ajuste QLoRA supervisado (SFT) con `trl` y `unsloth`, es decir, se congelaron los pesos originales y se entrenaron adaptadores de bajo rango sobre una versión cuantizada del modelo base. El repositorio resultante contiene pesos en safetensors con un tamaño de 282,2 GB.

Los datos de entrenamiento, según la model card, proceden de la World English Bible (dominio público), los credos cristianos tempranos, la Didaché, escritos patrísticos y textos clásicos de lógica y filosofía. El dataset se publica como `serialhex/Open-Biblical-Dataset` bajo CC0. La innovación técnica declarada no es arquitectónica sino de formato de razonamiento: las trazas de entrenamiento se estructuran con etiquetas think para que el modelo exponga el paso de "qué dice el texto, qué descarta eso, cuál es la conclusión". Existe además una variante denominada Grug-Think (`gemma4-26b-biblical-qlora-gt`) en la que las trazas se reescriben para ser más cortas y densas, reduciendo el número de tokens generados sin cambiar, según el autor, la calidad de la respuesta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento explícito mediante etiquetas think, que exponen la cadena de inferencia antes de la respuesta final.
- Exégesis bíblica a nivel de perícopa: el modelo está entrenado para considerar quién habla, a quién y qué precede y sigue al pasaje, en lugar de interpretar versículos aislados.
- Manejo de cuestiones teológicas controvertidas (predestinación, naturaleza de la gracia, teología sacramental) presentando la forma del desacuerdo entre tradiciones en lugar de adoptar una postura denominacional única.
- Razonamiento sobre textos de lógica y filosofía clásica, según las fuentes de entrenamiento declaradas.
- Capacidad de citar y remitir a fuentes verificables (Escritura, credos, patrística) como parte del proceso de respuesta.
- Integración con `transformers` mediante `pipeline("text-generation")` y compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multimodales en la información disponible.
- Capacidades multilingües: no disponibles; el material de entrenamiento citado está en inglés.

## Casos de uso

- Estudio bíblico personal asistido: un usuario plantea una duda sobre un pasaje concreto y el modelo devuelve una lectura contextualizada de la perícopa completa, con la traza de razonamiento visible para que el usuario pueda comprobar por qué llega a esa conclusión. Es adecuado porque el ajuste se orientó precisamente a evitar la interpretación de versículos aislados.
- Preparación de sermones y clases: el modelo puede generar borradores de exposición de un pasaje que incluyan el contexto literario, las tensiones teológicas presentes y las lecturas históricas divergentes, sirviendo como material de partida para el predicador o docente.
- Formación teológica y catequesis: en un entorno educativo, el modelo puede explicar por qué distintas tradiciones cristianas han interpretado un mismo texto de forma diferente, mostrando la estructura del desacuerdo en lugar de una única respuesta confesional.
- Sistemas de preguntas y respuestas con RAG sobre corpus bíblico: el autor recomienda explícitamente combinar el modelo con recuperación (grep o embeddings sobre capítulos relevantes) e inyectar el texto de los versículos en el contexto. El modelo aporta la lectura y el razonamiento; el sistema de recuperación aporta la memoria textual exacta.
- Análisis comparado de fuentes patrísticas y credales: el modelo puede relacionar un pasaje bíblico con formulaciones de los credos tempranos o de la Didaché, dado que esas fuentes forman parte de los datos de entrenamiento.
- Evaluación de argumentos teológicos en investigación: un investigador puede pedir al modelo que exponga las premisas de una posición teológica y las objeciones habituales, usando la traza think como borrador de estructura argumental que luego verifica contra las fuentes.
- Despliegue en pipelines de generación con coste controlado: al ser un MoE con ~4B parámetros activos, la inferencia por token es más barata que la de un modelo denso de 26B, lo que lo hace apto para servicios con volumen moderado de consultas teológicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 26.000 millones de parámetros totales, en FP16 serían necesarios aproximadamente 52 GB solo para pesos; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- El repositorio ocupa 282,2 GB en safetensors, lo que sugiere pesos en precisión alta y posiblemente múltiples ficheros; no se indica si existen versiones cuantizadas de este modelo de 26B (sí existen GGUF para el de 12B).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue en FP16 requeriría GPUs de clase A100 80 GB o H100; con cuantización de 8 o 4 bits podría caber en una RTX 4090 de 24 GB, aunque esto no está confirmado por el autor.
- Opciones de despliegue: `transformers` con `device_map="auto"` es el método documentado en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `serialhex/gemma4-26b-biblical-qlora` (este) | 26B totales, ~4B activos (MoE) | No disponible | CC0-1.0 | Ajuste QLoRA sobre Gemma 4 26B-A4B-it, orientado a exégesis bíblica |
| `serialhex/gemma4-26b-biblical-qlora-gt` | 26B totales, ~4B activos (MoE) | No disponible | CC0-1.0 | Variante Grug-Think del mismo ajuste, con trazas de razonamiento más cortas y menor coste de tokens |
| `serialhex/gemma4-12b-biblical-qlora` | 12B (denso, según la nomenclatura del autor) | No disponible | No disponible | Ajuste equivalente sobre Gemma 4 12B; existe también versión GGUF y versión Grug-Think |
| `google/gemma-4-26B-A4B-it` | 26B totales, ~4B activos (MoE) | No disponible | No disponible en la información proporcionada | Modelo base generalista de instrucciones; no especializado en teología |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Es un ajuste LoRA sobre un modelo de instrucciones general, no un teólogo: el propio autor advierte de que se equivocará y recomienda verificar cualquier afirmación crítica contra las fuentes citadas.
- Riesgo de alucinación en citas y referencias cruzadas: la model card indica explícitamente que el modelo no se entrenó como motor de memorización bíblica y que su recuerdo de la redacción exacta y de las referencias cruzadas se degrada como en cualquier LLM. Recomienda usar RAG para inyectar el texto real de los versículos.
- Los datos de entrenamiento, según el autor, tienen sesgo hacia una dirección concreta (la model card se corta en la frase "Training data skews toward P"), por lo que no se puede evaluar el alcance completo de ese sesgo con la información disponible.
- La lista de idiomas soportados no está declarada; el material de entrenamiento citado está en inglés, por lo que el rendimiento en castellano no está garantizado ni documentado.
- La licencia del ajuste es CC0-1.0, pero el modelo base `google/gemma-4-26B-A4B-it` tiene sus propias condiciones de uso que no se detallan en la información disponible; conviene revisar la licencia del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like, y no se han publicado benchmarks ni evaluaciones independientes: no hay evidencia cuantitativa de calidad.
- El tamaño del repositorio (282,2 GB) y la ausencia de versiones cuantizadas publicadas para este modelo de 26B dificultan el despliegue en hardware de consumo.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La model card está parcialmente truncada en la información proporcionada, por lo que pueden existir limitaciones adicionales no recogidas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/serialhex/gemma4-26b-biblical-qlora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/serialhex/Open-Biblical-Dataset
- Variante Grug-Think de 26B: https://huggingface.co/serialhex/gemma4-26b-biblical-qlora-gt
- Variante GGUF Grug-Think de 26B: https://huggingface.co/serialhex/gemma4-26b-biblical-gguf-gt
- Modelo de 12B: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora
- Modelo de 12B cuantizado: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf
- Modelo de 12B Grug-Think: https://huggingface.co/serialhex/gemma4-12b-biblical-qlora-gt
- Modelo de 12B Grug-Think cuantizado: https://huggingface.co/serialhex/gemma4-12b-biblical-gguf-gt
