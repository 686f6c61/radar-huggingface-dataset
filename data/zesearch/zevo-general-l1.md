# Zesearch/Zevo-General-L1

## Resumen

Zevo-General-L1 es un modelo de lenguaje de 32.233 millones de parámetros publicado por Zesearch, resultado de un proceso de ajuste por instrucciones (SFT) sobre el modelo base allenai/Olmo-3-1125-32B de Allen Institute for AI. Forma parte de la familia Zevo, un proyecto que experimenta con lo que el autor denomina "evolución autónoma de modelos": el sistema elige de forma automática los detalles de ejecución del entrenamiento (iteraciones, checkpoints, método de ajuste), mientras que el usuario especifica el modelo base y la familia de datos. La versión publicada corresponde a la iteración 3 seleccionada por validación, no necesariamente la última entrenada.

El modelo se distribuye con pesos completos en formato safetensors (64,5 GB de repositorio), licencia Apache 2.0 y está pensado exclusivamente para inglés. Su relevancia radica en que documenta de forma pública el journal de entrenamiento y ofrece una comparación con un checkpoint de referencia humano, lo que lo convierte en un caso de estudio interesante para investigadores que trabajan en pipelines de ajuste automático y evaluación de modelos.

A nivel práctico, Zevo-General-L1 muestra un perfil desigual: destaca en matemáticas de primaria (GSM8K 94,39 %) e instrucciones verificables (IFEval 86,14 %), pero cae en razonamiento matemático de competición (AIME 2024/2025 10 %) y en generación de código competitivo (CodeContests 10 %). Es, por tanto, un modelo de investigación más que un caballo de batalla de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de allenai/Olmo-3-1125-32B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 64,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo allenai/Olmo-3-1125-32B, un transformer decoder-only de 32.233 millones de parámetros. La model card no detalla la composición interna (número de capas, cabezas, dimensión oculta, tipo de atención ni posición) ni la longitud de contexto nativa; esos datos deben consultarse en la ficha del modelo base. Tampoco se especifica si Olmo-3 incorpora innovaciones como atención lineal o decodificación especulativa.

El entrenamiento de Zevo-General-L1 consistió en un ajuste supervisado (SFT) sobre el checkpoint base, ejecutado dentro del marco de "evolución autónoma" de Zevo en nivel de autonomía L1. La iteración seleccionada es la 3, elegida por validación; el test se evaluó de forma independiente y no se usó para seleccionar el checkpoint. La model card no indica el volumen de tokens de entrenamiento, la composición del dataset de SFT, ni si hubo etapas de RLHF o DPO. El release incluye únicamente pesos de inferencia, tokenizer, configuración y metadatos de evaluación; excluye estado del optimizador y logs internos de ejecución.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia (system/user/assistant).
- Razonamiento matemático: alto rendimiento en problemas de tipo GSM8K (94,39 %) y MATH (74,41 % en test), con caída severa en competición (AIME 10 %).
- Razonamiento lógico y de sentido común: ARC Challenge 91,97 %, FOLIO 63,24 %, BigBenchHard 60,64 %.
- Generación de código: HumanEval+ 77,44 %, MBPP+ 63,49 %, pero LiveCodeBench v3 33,50 % y CodeContests 10 %.
- Seguimiento de instrucciones verificables: IFEval 86,14 %, aunque IFBench solo 31,33 %.
- Conocimiento factual: MMLU 79,93 %, GPQA Main 44,42 %, PopQA 28,77 %.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo se describe como instruction-tuned, sin mención a modos de agente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en ajuste automático: usar el modelo como referencia reproducible del pipeline Zevo, comparando la iteración 3 seleccionada por validación frente al checkpoint de referencia humano (48,37 % en test) para estudiar la eficacia del proceso de evolución autónoma.
- Evaluación de SFT sobre Olmo-3: servir de punto de partida para experimentos que aíslen el efecto del ajuste por instrucciones sobre el modelo base de Allen AI, dado que se publican ambos y el journal del run.
- Asistente conversacional en inglés para tareas de conocimiento general: adecuado para preguntas de cultura general y razonamiento de sentido común (MMLU ~80 %, ARC ~92 %), con la cautela de que el modelo está pensado para investigación y no para producción crítica.
- Resolución de problemas matemáticos de nivel escolar y preuniversitario: útil en pipelines de generación de ejercicios o verificación de soluciones en dominios tipo GSM8K/MATH, evitando problemas de competición donde el rendimiento cae al 10 %.
- Generación de código asistida en entornos controlados: aprovechable para autocompletado y generación de funciones simples (HumanEval+ 77 %), pero no para tareas de código competitivo o de razonamiento algorítmico complejo.
- Seguimiento de instrucciones estructuradas: útil para tareas de formateo, extracción y transformación de texto donde se exige cumplir restricciones verificables (IFEval 86 %), como generación de JSON o plantillas.
- Fine-tuning posterior como base de investigación: al ser Apache 2.0 y publicar pesos completos, puede servir de punto de partida para nuevos SFT o DPO en inglés dentro de proyectos académicos.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). Validación y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Split | Score (%) |
|---|---|---:|
| MATH-Hard | Validación | 51,37 |
| GSM8K | Validación | 94,39 |
| ARC Challenge | Validación | 91,97 |
| FOLIO | Validación | 63,24 |
| CodeContests | Validación | 10,00 |
| MBPP | Validación | 58,43 |
| Verifiable IF (strict) | Validación | 78,60 |
| Length & Structure (strict) | Validación | 70,67 |
| OpenBookQA | Validación | 89,56 |
| MMLU Validation | Validación | 79,14 |
| Dolly (win rate vs. referencia) | Validación | 67,03 |
| Multi-turn Context (win rate vs. referencia) | Validación | 49,20 |
| MATH | Test | 74,41 |
| AIME 2024 | Test | 10,00 |
| AIME 2025 | Test | 10,00 |
| OMEGA | Test | 17,87 |
| BigBenchHard | Test | 60,64 |
| ZebraLogic | Test | 26,80 |
| AGIEval English | Test | 73,49 |
| HumanEval+ | Test | 77,44 |
| MBPP+ | Test | 63,49 |
| IFEval | Test | 86,14 |
| IFBench | Test | 31,33 |
| MMLU | Test | 79,93 |
| PopQA (alias substring) | Test | 28,77 |
| GPQA Main | Test | 44,42 |
| AlpacaEval LC (GPT-4.1) | Test | 52,65 |
| LiveCodeBench v3 | Test | 33,50 |

Agregados: media de validación 66,97 %; media de test 48,18 %; baseline inicial en test 27,17 %; referencia humana en test 48,37 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 64 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica requiere 2×A100 80 GB, 2×H100 80 GB o una H200/L40S de 141 GB para contexto largo.
- Cuantización a 8 bits: ~32 GB, viable en una A100 40 GB o en 2×RTX 4090 24 GB con tensor parallelism.
- Cuantización a 4 bits: ~16-18 GB, potencialmente ejecutable en una RTX 4090 24 GB o RTX 5090, aunque no se publican pesos GGUF/AWQ/GPTQ oficiales y habría que generarlos.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, L40S; en consumer, RTX 4090/5090 solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (soporte oficial con `device_map="auto"` y `accelerate`), vLLM y TGI como servidores compatibles con arquitecturas tipo Olmo (verificar soporte de la arquitectura exacta en la versión instalada); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Zevo-General-L1 | 32,2 B | no disponible | Apache 2.0 | en | SFT sobre Olmo-3; test suite 48,18 % |
| allenai/Olmo-3-1125-32B (base) | 32,2 B | no disponible | según modelo base | en | Punto de partida sin ajuste por instrucciones |
| Modelos 30-34 B de referencia (p. ej. familias abiertas tipo Qwen/Llama) | 30-34 B | no disponible | varía | multi | No se dispone de comparación directa publicada en la información proporcionada |

La model card solo ofrece comparación interna contra el baseline inicial (27,17 % en test) y un checkpoint de referencia humano (48,37 % en test). No se han publicado comparaciones directas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo orientado a investigación sobre evolución autónoma de modelos; el autor advierte que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- Rendimiento muy desigual: 10 % en AIME 2024/2025 y CodeContests, 17,87 % en OMEGA, 26,80 % en ZebraLogic; no apto para matemáticas de competición ni razonamiento lógico complejo.
- IFBench 31,33 % y PopQA 28,77 % indican fragilidad en instrucciones novedosas y conocimiento factual de cola larga.
- Riesgo de alucinación y sesgos: la model card reconoce explícitamente que las salidas pueden ser incorrectas o sesgadas; no se documentan sesgos específicos.
- Solo inglés; sin soporte multilingüe declarado.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia Apache 2.0, pero sujeta además a la licencia y términos del modelo base allenai/Olmo-3-1125-32B; revisar ambas antes de uso comercial.
- El release excluye estado del optimizador y logs internos, por lo que no es reproducible el entrenamiento completo a partir de los pesos publicados.
- El checkpoint es una iteración seleccionada por validación, no la última entrenada; el comportamiento puede diferir del de la iteración final del run.
- No hay evidencia de soporte de tool calling ni de modo agente; no asumir capacidades de function calling en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L1
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Run público de Zevo: https://console.zevoai.dev/runs/0d6cc735-2c10-4900-a505-55736f2be583?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
