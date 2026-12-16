# Zesearch/Zevo-Instruction-Tuning-L1

## Resumen

Zevo-Instruction-Tuning-L1 es un modelo de lenguaje de 32.233.522.176 parámetros (32,2 B) desarrollado por Zesearch mediante un proceso de "evolución autónoma de modelos" en nivel de autonomía L1. Se trata de un ajuste fino por SFT (supervised fine-tuning) del modelo base allenai/Olmo-3-1125-32B, orientado a generación de texto conversacional e instrucciones en inglés.

El modelo resuelve el problema de adaptar un modelo base de gran tamaño a tareas de seguimiento de instrucciones y diálogo multi-turno, y su interés radica en que documenta de forma pública el proceso de selección de checkpoint y entrenamiento dentro de un pipeline automatizado, con resultados de evaluación separados en validación y test. La arquitectura subyacente es la del modelo Olmo 3 de AI2 (transformer decoder-only), con pesos completos en formato safetensors y licencia Apache 2.0.

La longitud de contexto y los tipos de cuantización no están documentados en la información disponible; el repositorio ocupa 64,5 GB y el modelo se publica para investigación sobre evolución autónoma de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de allenai/Olmo-3-1125-32B) |
| Parámetros totales | 32.233.522.176 (32,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-1125-32B, un transformer decoder-only de 32,2 B de parámetros. Sobre esa base se aplica un ajuste fino supervisado (SFT) dentro de un proceso de "evolución autónoma" de Zesearch en nivel L1, donde el sistema elige los detalles de ejecución (iteración, método de entrenamiento) mientras el usuario especifica el modelo base y el tipo de tarea.

El checkpoint publicado corresponde a la iteración seleccionada número 3, elegida por validación y no necesariamente la última iteración entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de SFT ni si se aplicaron técnicas de RLHF/DPO. El run público (ID `0d6cc735-2c10-4900-a505-55736f2be583`) incluye el diario de experimentos y el historial de entrenamiento, aunque el release excluye el estado del optimizador y los logs internos de ejecución.

## Capacidades

- Generación de texto en inglés con formato conversacional (chat template incluido en el repositorio).
- Seguimiento de instrucciones, con resultados destacados en IFEval (86,14 %) y en evaluaciones de instrucciones verificables en validación (78,60 %).
- Razonamiento matemático: GSM8K 94,39 % en validación, MATH 74,41 % en test.
- Razonamiento general: ARC Challenge 91,97 %, MMLU 79,93 % en test.
- Generación de código: HumanEval+ 77,44 %, MBPP+ 63,49 %, aunque con rendimiento bajo en LiveCodeBench v3 (33,50 %) y CodeContests (10,00 %).
- Conversación multi-turno: evaluación específica de contexto multi-turno con win rate de 49,20 % frente a referencia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en inglés: el modelo está ajustado por SFT con chat template propio, por lo que puede gestionar diálogos multi-turno en aplicaciones de atención al cliente o asistentes internos, siempre que el contexto requerido no supere la ventana no documentada del modelo base.
- Resolución de problemas matemáticos de nivel escolar y competición moderada: con un 94,39 % en GSM8K y 74,41 % en MATH, es adecuado para tutores automáticos de matemáticas en inglés, aunque su rendimiento cae en AIME (10 %) y OMEGA (17,87 %).
- Generación y revisión de código en pipelines de desarrollo: con HumanEval+ de 77,44 % y MBPP+ de 63,49 %, puede emplearse para autocompletado, generación de tests unitarios o explicación de fragmentos, evitando tareas de programación competitiva compleja donde su rendimiento es bajo.
- Evaluación de metodologías de entrenamiento: al publicarse junto al run y al paper, sirve como referencia reproducible para investigar el impacto de la selección de checkpoint por validación frente a test.
- Sistemas de preguntas y respuestas sobre conocimiento general: MMLU de 79,93 % y OpenBookQA de 89,56 % lo hacen utilizable en bases de conocimiento cerradas o cuestionarios automatizados en inglés.
- Filtrado y clasificación con instrucciones estrictas: los buenos resultados en IFEval (86,14 %) permiten usarlo en tareas de extracción estructurada o reformateo de texto cuando las instrucciones son explícitas y verificables.
- Investigación en evolución autónoma de modelos: el modelo y su journal asociado permiten reproducir y auditar el proceso de selección de checkpoints y comparar contra la línea base inicial (27,17 % en test) y la referencia humana (48,37 %).

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; las suites de validación y test usan conjuntos distintos y no son intercambiables):

| Benchmark | Split | Score (%) |
|---|---|---:|
| Suite average | Validación | 66,97 |
| Suite average | Test | 48,18 |
| Baseline inicial (comparación paper) | Test | 27,17 |
| Human Ref. (comparación paper) | Test | 48,37 |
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
| Dolly (win rate) | Validación | 67,03 |
| Multi-turn Context (win rate) | Validación | 49,20 |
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
| PopQA (alias substring match) | Test | 28,77 |
| GPQA Main | Test | 44,42 |
| AlpacaEval LC (GPT-4.1) | Test | 52,65 |
| LiveCodeBench v3 | Test | 33,50 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 64 GB de pesos, por lo que se necesitan al menos 80 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas para fp16: NVIDIA A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090 24 GB con sharding mediante `device_map="auto"`).
- En consumer GPU: no cabe en una única RTX 4090 en fp16; requeriría cuantización (no documentada en la información disponible) o reparto entre varias GPUs.
- Opciones de despliegue: la model card muestra carga con `transformers` + `torch` + `accelerate` (`device_map="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Zevo-Instruction-Tuning-L1 | 32,2 B | no disponible | Apache 2.0 | SFT sobre Olmo-3-1125-32B; suite test 48,18 % |
| allenai/Olmo-3-1125-32B (base) | 32,2 B | no disponible | Apache 2.0 (según base) | Modelo base sin ajuste de instrucciones |
| Baseline inicial (paper) | no disponible | no disponible | no disponible | Suite test 27,17 % en la comparación del paper |
| Human Ref. (paper) | no disponible | no disponible | no disponible | Suite test 48,37 %; referencia entrenada por humanos |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, Llama o Qwen de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: la model card advierte explícitamente de que las salidas pueden ser incorrectas o sesgadas; no se detallan sesgos específicos.
- Riesgo de alucinación: no se cuantifica, pero el aviso de "outputs may be incorrect" aplica a cualquier uso en producción.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas sin verificar el modelo base.
- Licencia: Apache 2.0, pero sujeta a la licencia y términos del modelo base allenai/Olmo-3-1125-32B; conviene revisar ambos antes de uso comercial.
- Uso previsto: la model card indica que se publica para investigación sobre evolución autónoma de modelos; los scores describen la suite de evaluación reportada y no garantizan fiabilidad en entradas arbitrarias.
- Selección de checkpoint: el checkpoint publicado es el seleccionado por validación, no necesariamente el último entrenado, lo que puede afectar a la reproducibilidad respecto a otras iteraciones del run.
- Evaluación: los splits de validación y test usan conjuntos distintos y no deben compararse como intercambiables; la comparación con "Human Ref." no representa precisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Instruction-Tuning-L1
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/0d6cc735-2c10-4900-a505-55736f2be583?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
