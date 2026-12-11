# Zesearch/Zevo-Instruction-Tuning-L2

## Resumen

Zevo-Instruction-Tuning-L2 es un ajuste fino por instrucciones (SFT) del modelo base allenai/Olmo-3-1125-32B, desarrollado por Zesearch mediante lo que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L2: el sistema Zevo selecciona los datos de entrenamiento y los detalles de ejecución, mientras que el método y el modelo base los especifica el usuario. El resultado es un checkpoint de 32.233.522.176 parámetros (32,2 B) publicado con pesos completos en formato safetensors y licencia Apache 2.0.

El modelo resuelve la tarea de generación de texto conversacional con instrucciones en inglés, apoyándose en la arquitectura OLMo 3 de AI2. Su relevancia es doble: por un lado, ofrece un punto de referencia empírico sobre la calidad alcanzable mediante pipelines de ajuste autónomo; por otro, publica un conjunto amplio de evaluaciones (validación y test) que permiten comparar el checkpoint seleccionado (iteración 7) frente a una línea base inicial y frente a un checkpoint de referencia diseñado por humanos.

El checkpoint retenido es el seleccionado por validación, no necesariamente la última iteración entrenada, y los resultados de test se evaluaron de forma independiente sin usarse para la selección. El repositorio ocupa 64,5 GB e incluye pesos de inferencia, tokenizer, configuración y metadatos de evaluación, pero no estado del optimizador ni logs internos de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3 de AI2; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 32.233.522.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0, sujeta además a la licencia del modelo base allenai/Olmo-3-1125-32B |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-1125-32B, un transformer decoder-only de 32,2 B parámetros de la familia OLMo 3. Sobre esa base se aplica un ajuste supervisado (SFT) en una sola etapa, con datos y decisiones de ejecución elegidos por el sistema Zevo en autonomía L2. La información disponible no detalla la composición del dataset de SFT, el número de tokens de entrenamiento ni si hubo etapas posteriores de RLHF o DPO.

El proceso se organiza en iteraciones; la versión publicada corresponde a la iteración 7, retenida por selección sobre validación. La model card enlaza un run público con el diario del experimento y el historial de entrenamiento, que constituyen la fuente principal para reconstruir la metodología. No se documentan innovaciones de inferencia como decodificación especulativa o atención lineal; el ejemplo de carga usa generación greedy estándar con `transformers`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat propia incluida en el repositorio.
- Razonamiento matemático: resuelve problemas de aritmética escolar con alta precisión (GSM8K 93,93 en validación) y problemas de competición con resultados más modestos (MATH 74,53 en test; AIME 2024 13,33).
- Razonamiento lógico y de sentido común: ARC Challenge 91,97 y FOLIO 66,67 en validación.
- Generación de código: HumanEval+ 73,78 y MBPP+ 61,11 en test, con rendimiento bajo en problemas competitivos (CodeContests 7,50; LiveCodeBench v3 33,66).
- Seguimiento de instrucciones verificables: IFEval 83,92 y restricciones estrictas de longitud y estructura 64,67.
- Conocimiento factual y académico: MMLU 79,50, OpenBookQA 89,56, GPQA Main 42,63.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el benchmark Multi-turn Context (49,60) sugiere capacidad limitada en conversaciones largas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en inglés para soporte interno: el modelo maneja diálogos multi-turno con plantilla de chat estándar y buen seguimiento de instrucciones verificables (IFEval 83,92), adecuado para flujos de preguntas frecuentes y guiado de tareas.
- Tutor de matemáticas de nivel escolar y preuniversitario: GSM8K 93,93 en validación lo hace fiable en aritmética razonada; para problemas de competición conviene combinar con verificación externa dado el 13,33 en AIME 2024.
- Generación y revisión de código en pipelines de desarrollo: HumanEval+ 73,78 y MBPP+ 61,11 permiten usarlo como asistente de autocompletado y generación de tests, con revisión humana obligatoria en código de producción.
- Extracción y clasificación de conocimiento sobre documentación en inglés: MMLU 79,50 y OpenBookQA 89,56 respaldan tareas de question answering sobre corpus técnicos o académicos.
- Evaluación comparativa de pipelines de ajuste autónomo: el run público y las suites de validación/test permiten reproducir y contrastar metodologías de SFT frente a checkpoints de referencia humanos (47,00 vs 48,37 en test).
- Prototipado de investigación en alineación e instrucciones: al ser un fine-tune con licencia Apache 2.0 y pesos completos, sirve como punto de partida para experimentos de SFT, evaluación de sesgos o estudios de seguimiento de instrucciones estrictas.
- Generación de contenido estructurado con restricciones de formato: la métrica Length & Structure (64,67 estricto) lo hace utilizable en plantillas de informes o resúmenes con límites de longitud, con validación posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes; validación y test usan conjuntos distintos y no son intercambiables).

| Benchmark | Split | Puntuación (%) |
|---|---|---:|
| Suite promedio | Validación | 66,56 |
| Suite promedio | Test | 47,00 |
| Línea base inicial (comparación del paper) | Test | 27,17 |
| Referencia humana (checkpoint diseñado por humanos) | Test | 48,37 |
| MATH-Hard | Validación | 50,14 |
| GSM8K | Validación | 93,93 |
| ARC Challenge | Validación | 91,97 |
| FOLIO | Validación | 66,67 |
| CodeContests | Validación | 7,50 |
| MBPP | Validación | 62,05 |
| Verifiable IF (estricto) | Validación | 74,60 |
| Length & Structure (estricto) | Validación | 64,67 |
| OpenBookQA | Validación | 89,56 |
| MMLU Validation | Validación | 80,07 |
| Dolly (win rate vs referencia) | Validación | 67,94 |
| Multi-turn Context (win rate vs referencia) | Validación | 49,60 |
| MATH | Test | 74,53 |
| AIME 2024 | Test | 13,33 |
| AIME 2025 | Test | 6,67 |
| OMEGA | Test | 18,14 |
| BigBenchHard | Test | 74,63 |
| ZebraLogic | Test | 25,20 |
| AGIEval English | Test | 73,27 |
| HumanEval+ | Test | 73,78 |
| MBPP+ | Test | 61,11 |
| IFEval | Test | 83,92 |
| IFBench | Test | 28,00 |
| MMLU | Test | 79,50 |
| PopQA (alias substring match) | Test | 28,67 |
| GPQA Main | Test | 42,63 |
| AlpacaEval LC (GPT-4.1) | Test | 34,97 |
| LiveCodeBench v3 | Test | 33,66 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 64,5 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se requieren 70-80 GB o más según longitud de contexto.
- En cuantización de 8 bits: alrededor de 32 GB de pesos, factible en una RTX 5090 (32 GB) o A100 40 GB con margen ajustado.
- En cuantización de 4 bits: alrededor de 16-18 GB de pesos, viable en RTX 4090 (24 GB) o RTX 4080 (16 GB) con contexto limitado; no se publican variantes GGUF oficiales, por lo que habría que generarlas.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o múltiples GPU con sharding (por ejemplo, 2x RTX 4090 con tensor parallelism).
- Opciones de despliegue: `transformers` con `accelerate` (soporte oficial documentado); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque la arquitectura OLMo 3 es compatible con stacks estándar de transformers.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zevo-Instruction-Tuning-L2 | 32,2 B | no disponible | Apache 2.0 | Pesos completos en HF | Fine-tune SFT de Olmo-3-1125-32B; suite test 47,00 |
| allenai/Olmo-3-1125-32B (base) | 32,2 B | no disponible | Apache 2.0 (según modelo base) | HF | Modelo base sin ajuste por instrucciones; línea base inicial 27,17 en test según el autor |
| Checkpoint de referencia humana del paper | no disponible | no disponible | no disponible | No público en esta ficha | Referencia de comparación con 48,37 en test |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores del mismo tamaño (por ejemplo, familias Qwen, Llama o Mistral) en parámetros, contexto y benchmarks bajo protocolos equivalentes.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está caracterizado.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas pueden ser incorrectas o sesgadas; los resultados en PopQA (28,67) y ZebraLogic (25,20) indican fragilidad en conocimiento factual de cola larga y razonamiento lógico complejo.
- Rendimiento bajo en matemáticas de competición (AIME 2024 13,33; AIME 2025 6,67) y en código competitivo (CodeContests 7,50), por lo que no es adecuado para esas tareas sin verificación externa.
- Conversaciones multi-turno limitadas: el win rate de 49,60 frente a la referencia humana en Multi-turn Context sugiere que no supera a un checkpoint bien ajustado en diálogos largos.
- Las puntuaciones de validación y test no son comparables entre sí; además, las comparaciones con la línea base y la referencia humana pueden involucrar modelos base distintos, según advierte el propio autor.
- Licencia Apache 2.0 para este fine-tune, pero el uso queda sujeto a la licencia y términos del modelo base allenai/Olmo-3-1125-32B; conviene revisarlos antes de un despliegue comercial.
- Publicado para investigación sobre evolución autónoma de modelos; no hay garantía de fiabilidad en entradas arbitrarias ni validación externa independiente de los resultados.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni soporte de tool calling, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Instruction-Tuning-L2
- Run público del experimento: https://console.zevoai.dev/runs/48631e2c-c855-49a7-bf2f-84fcce4306fd?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
