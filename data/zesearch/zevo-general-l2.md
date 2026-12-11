# Zesearch/Zevo-General-L2

## Resumen

Zevo-General-L2 es un modelo de lenguaje de 32.200 millones de parámetros desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L2. Se trata de un ajuste fino por supervisión (SFT) sobre el modelo base allenai/Olmo-3-1125-32B de AI2, en el que el sistema Zevo selecciona de forma autónoma los datos de entrenamiento y los detalles de ejecución, mientras que el método y el modelo base los especifica el usuario. El checkpoint publicado corresponde a la iteración 7, seleccionada por validación y no necesariamente la última entrenada.

El modelo se distribuye con pesos completos en formato safetensors, licencia Apache 2.0 y está orientado a generación de texto conversacional e instrucciones en inglés. Su relevancia actual radica en que documenta de forma pública todo el proceso de entrenamiento (journal de ejecución y historial) a través de la consola de Zevo, lo que permite auditar cómo un agente autónomo elige datos y configura el SFT sobre un modelo base abierto de 32B.

El rendimiento es desigual: destaca en matemáticas de primaria (GSM8K 93,93 %), razonamiento tipo ARC Challenge (91,97 %) y seguimiento de instrucciones verificable (IFEval 83,92 %), pero cae en tareas de competición y razonamiento complejo (CodeContests 7,50 %, AIME 2025 6,67 %, ZebraLogic 25,20 %). Esto sugiere un ajuste orientado a instrucciones generales y matemáticas básicas más que a razonamiento de alta dificultad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de OLMo 3 de AI2) |
| Parámetros totales | 32.233.522.176 (32,2 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de allenai/Olmo-3-1125-32B, un modelo denso de 32B parámetros de AI2. Sobre esa base, Zesearch aplica un ajuste fino supervisado (SFT) en el que un agente autónomo (Zevo, nivel L2) decide los datos de entrenamiento y los detalles de ejecución. El checkpoint publicado es la iteración 7, retenida por criterios de validación; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales. La model card indica que el release contiene pesos de inferencia, tokenizer, configuración y metadatos de evaluación, pero excluye el estado del optimizador y los logs internos de ejecución. El journal público del run está accesible en la consola de Zevo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida en el repositorio.
- Razonamiento matemático: buen rendimiento en problemas de primaria y nivel medio (GSM8K, MATH), con caída marcada en competición (AIME, OMEGA).
- Razonamiento lógico y de sentido común: ARC Challenge y FOLIO con resultados sólidos; ZebraLogic y BigBenchHard más limitados.
- Generación de código: HumanEval+ y MBPP+ en rango medio; LiveCodeBench y CodeContests muy por debajo.
- Seguimiento de instrucciones verificables (IFEval 83,92 %) y de formato/estructura.
- Conocimiento enciclopédico general (MMLU 79,50 %), con rendimiento bajo en preguntas de nicho (GPQA, PopQA).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modelo es un SFT conversacional, no un modelo de agente entrenado para ello.
- Multilingüe: limitado a inglés según la model card.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente conversacional general en inglés: el modelo gestiona diálogos multi-turno con una plantilla de chat estándar y rinde bien en seguimiento de instrucciones verificable (IFEval 83,92 %), lo que lo hace adecuado para atención al usuario con instrucciones de formato estrictas.
- Tutoría de matemáticas de primaria y secundaria: con GSM8K al 93,93 % y MATH al 74,53 %, puede resolver y explicar paso a paso problemas de nivel escolar y preuniversitario básico.
- Generación de código asistida en entornos de productividad: HumanEval+ 73,78 % y MBPP+ 61,11 % permiten autocompletar funciones y generar tests unitarios sencillos; no es adecuado para problemas algorítmicos de competición (CodeContests 7,50 %).
- Extracción y estructuración de información con formato fijo: el buen resultado en Length & Structure (64,67 % estricto) y en IFEval lo hace útil para pipelines que requieren salidas JSON o tablas con restricciones de longitud.
- Clasificación y respuesta a preguntas de conocimiento general: MMLU 79,50 % y OpenBookQA 89,56 % permiten usarlo como base para QA sobre dominios comunes, con verificación humana en dominios especializados.
- Investigación sobre evolución autónoma de modelos: el journal público del run y los metadatos de evaluación permiten reproducir y analizar cómo un agente L2 selecciona datos de SFT sobre un base de 32B.
- Evaluación comparativa de checkpoints SFT: sirve como referencia para estudiar el efecto del ajuste autónomo frente al baseline inicial (27,17 % en test) y a la referencia humana (48,37 % en test).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La validación y el test usan conjuntos distintos y no son intercambiables.

| Benchmark | Split | Puntuación (%) |
|---|---|---:|
| MATH-Hard | Validación | 50,14 |
| GSM8K | Validación | 93,93 |
| ARC Challenge | Validación | 91,97 |
| FOLIO | Validación | 66,67 |
| CodeContests | Validación | 7,50 |
| MBPP | Validación | 62,05 |
| Verifiable IF (strict) | Validación | 74,60 |
| Length & Structure (strict) | Validación | 64,67 |
| OpenBookQA | Validación | 89,56 |
| MMLU Validation | Validación | 80,07 |
| Dolly (win rate vs. referencia) | Validación | 67,94 |
| Multi-turn Context (win rate vs. referencia) | Validación | 49,60 |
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

Promedios de suite: validación 66,56 %; test 47,00 %. Baseline inicial en test (comparación de paper): 27,17 %. Referencia humana en test (checkpoint diseñado por humanos, no precisión humana): 48,37 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 64 GB solo para pesos (32,2 B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda 80 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 32-36 GB; en 4 bits: en torno a 18-22 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o múltiples GPU de 48 GB (L40S, A6000) con tensor parallelism.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; en 4 bits podría intentarse con offloading parcial, pero no hay cuantizaciones publicadas por el autor.
- Opciones de despliegue: transformers con accelerate y device_map="auto" (soporte oficial), vLLM y TGI para serving (compatibles con arquitectura OLMo 3, aunque no verificados en la información disponible), llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zevo-General-L2 | 32,2 B | No disponible | Apache 2.0 | SFT autónomo sobre Olmo-3-1125-32B; test suite 47,00 % |
| allenai/Olmo-3-1125-32B (base) | 32 B | No disponible | Apache 2.0 | Modelo base sin ajuste de instrucciones; baseline inicial 27,17 % en test |
| Qwen2.5-32B-Instruct | 32,5 B | 128 K (según su card) | Apache 2.0 | Referencia abierta de 32B con instrucciones; no evaluado en la misma suite |
| Gemma 2 27B IT | 27 B | 8 K | Gemma license | Alternativa de tamaño similar con licencia no Apache |

La comparación directa con Qwen2.5-32B-Instruct y Gemma 2 27B IT no puede hacerse con rigor porque las suites de evaluación son distintas y la model card no ofrece resultados cruzados. La única comparación interna publicada es frente al baseline inicial (27,17 %) y a la referencia humana (48,37 %), ambos en la suite de test del propio run.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al ser un SFT sobre datos seleccionados autónomamente, la composición del dataset no es transparente.
- Alucinación: la model card advierte explícitamente de que las salidas pueden ser incorrectas o sesgadas y que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Razonamiento de alta dificultad: resultados muy bajos en AIME 2025 (6,67 %), CodeContests (7,50 %) y ZebraLogic (25,20 %); no es adecuado para tareas de competición o razonamiento multi-paso complejo.
- Licencia: Apache 2.0, pero sujeta a la licencia y términos del modelo base allenai/Olmo-3-1125-32B; conviene revisar ambas antes de uso comercial.
- Madurez: 221 descargas y 0 likes en el momento de la consulta; es un release de investigación, no un modelo con validación comunitaria extensa.
- Selección de checkpoint: el checkpoint publicado es el seleccionado por validación (iteración 7), no necesariamente el último entrenado; los resultados de test no se usaron para elegirlo.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L2
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Run público en la consola de Zevo: https://console.zevoai.dev/runs/48631e2c-c855-49a7-bf2f-84fcce4306fd?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
