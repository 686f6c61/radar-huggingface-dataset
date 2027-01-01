# SLM-Records/LT-services__Tilia-Bractea-10M

## Resumen

Tilia Bractea-10M es un modelo de lenguaje base de 9,97 millones de parámetros (9.968.128 pesos contabilizados en el Hub) entrenado desde cero por LT Services, presentado como el modelo de tamano intermedio de la serie Bractea, la más pequena de la familia Tilia. Emplea una arquitectura decoder-only con el esquema de Qwen3 (GQA, QK-norm, RoPE y SwiGLU) y un tokenizador BPE a nivel de byte de 8.192 tokens entrenado también desde cero.

El modelo se ha preentrenado con 7.200 millones de tokens de texto en inglés procedentes de mezclas abiertas de alta calidad: ClimbMix, FineWeb-Edu, DCLM-Edu, FineWeb-HQ, SmolLM-corpus, Cosmopedia, SYNTH, StackExchange, FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2, DCLM-baseline y FinePhrase. Su relevancia radica en que es un ejercicio reproducible de preentrenamiento a escala muy reducida con licencia Apache 2.0, útil para investigar dinámicas de entrenamiento (optimizador Muon, schedule warmup-stable-decay) y para desplegar modelos de juguete en entornos con recursos mínimos.

No es un modelo de propósito general: con 10 millones de parámetros y 1.024 tokens de contexto, produce texto fluido en apariencia pero frecuentemente incorrecto, y no incluye ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, esquema Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parámetros totales | 9.968.128 (embeddings atados) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Capas / anchura / FFN | 10 / 256 / 768 |
| Cabezas de atención | 4 query, 2 key-value |
| Tokenizador | BPE a nivel de byte, 8.192 tokens, entrenado desde cero |
| Tokens de entrenamiento | 7.200 millones |
| Precisión | Precisión mixta en entrenamiento; pesos almacenados en fp32 |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only compacto con 10 capas, dimensión de modelo de 256 y dimensión de feed-forward de 768. Incorpora atención con query grouping (4 cabezas de query y 2 de key-value), normalización de query y key (QK-norm), codificación posicional rotatoria (RoPE) y activación SwiGLU, es decir, el mismo conjunto de bloques que la familia Qwen3 trasladado a una escala de ~10M de parámetros. Los embeddings de entrada y salida están atados, lo que reduce el recuento total de parámetros.

El entrenamiento se realizó desde cero sobre 7.200 millones de tokens con precisión mixta, usando una combinación de Muon para matrices y AdamW para el resto de parámetros, con un schedule warmup-stable-decay. El 20 % final de los pasos (1.440 millones de tokens) aplica un decaimiento lineal hasta el 5 % de la tasa pico sobre una mezcla con más peso en tutoriales, preguntas y respuestas y texto reescrito. El corpus combina ClimbMix (mezcla web inglesa agrupada por clusters), conjuntos educativos filtrados (FineWeb-Edu, DCLM-Edu, FineWeb-HQ), web cruda (DCLM-baseline), libros de texto y tutoriales (Cosmopedia v2, WikiHow, Stanford, OpenStax, Khan Academy), QA (SYNTH, StackExchange), matemáticas (FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2 y aritmética sintética generada localmente) y web reescrita (FinePhrase). Antes del entrenamiento se eliminaron los documentos con solapamiento con los conjuntos de test de HellaSwag, ARC y PIQA.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 1.024 tokens.
- Modelado de lenguaje base: continuación de prompts, no instrucciones; no hay ajuste por instrucciones (SFT) ni RLHF/DPO.
- Capacidad aritmética incipiente, evaluada con los conjuntos ArithMark-3 y ArithMark-2.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No incluye modo de razonamiento explícito ni capacidades de visión o audio.
- Compatible con `transformers` y con la inferencia estándar de `text-generation-inference` y endpoints compatibles, segun las etiquetas del Hub.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento a escala mínima: permite reproducir y analizar el efecto del optimizador Muon, el schedule warmup-stable-decay y la mezcla de datos en un modelo que se entrena en recursos muy reducidos.
- Experimentación con arquitecturas tipo Qwen3 a baja escala: útil como banco de pruebas para validar cambios de diseño (QK-norm, GQA, RoPE, SwiGLU) antes de escalarlos a modelos mayores de la misma familia.
- Enseñanza de pipelines de entrenamiento completos: el modelo y su tokenizador, ambos entrenados desde cero, sirven para ilustrar el flujo completo de tokenización, preprocesado de corpus mixtos y entrenamiento con `transformers`.
- Prototipado rápido de interfaces de generación de texto: al ocupar apenas unos kilobytes de pesos en fp32, puede cargarse en cualquier entorno, incluso sin GPU, para validar scripts de inferencia y decodificación (top-p, sampling, etc.).
- Evaluación de benchmarks con `lm-evaluation-harness`: el autor publica resultados con la versión 0.4.12 en `acc_norm`, por lo que el modelo es un caso de referencia para comparar configuraciones del harness.
- Estudio de mezclas de datos educativos y matemáticos: la composición del corpus (FineWeb-Edu, DCLM-Edu, Cosmopedia, FineMath, Orca-Math) permite analizar cómo afecta cada fuente a tareas de aritmética y sentido común en modelos diminutos.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor con `lm-evaluation-harness` 0.4.12 y métrica `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 27,56 |
| ARC-Easy | 35,10 |
| ARC-Challenge | 21,76 |
| PIQA | 57,83 |
| ArithMark-3 | 36,00 |
| ArithMark-2 | 38,20 |

ArithMark-3 y ArithMark-2 se evaluaron con los scripts oficiales de los conjuntos `AxiomicLabs/Arithmark-3.0` y `AxiomicLabs/Arithmark-2.0`. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, ni comparativas numéricas frente a otros modelos de la misma escala.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 40 MB (9.968.128 parámetros × 4 bytes), por lo que la inferencia cabe en cualquier GPU consumer y también en CPU.
- GPU recomendadas: cualquier GPU, incluidas RTX 4090, A100 o H100, aunque resulta sobredimensionada; el modelo funciona igualmente en GPU integradas, Raspberry Pi o entornos sin acelerador.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en la mayoría de sistemas embebidos.
- Opciones de despliegue: `transformers` (vía `AutoModelForCausalLM`), `text-generation-inference` y endpoints compatibles segun las etiquetas del Hub. No se han publicado recetas para llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 10 capas y anchura 256, el coste por token es mínimo en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tilia Bractea-10M | 9,97 M | 1.024 | Apache 2.0 | Hugging Face |
| Tilia Bractea-3M | ~3 M | no disponible | Apache 2.0 | Hugging Face (`LT-services/Tilia-Bractea-3M`) |
| Otros modelos de escala ~10M | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con Bractea-3M, el modelo hermano de la misma serie. No se han encontrado en la información proporcionada resultados de benchmarks de Bractea-3M ni de otros modelos de tamaño comparable para contrastar rendimiento.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni alineamiento de seguridad: no responde a instrucciones y puede generar contenido inapropiado.
- Con ~10M de parámetros, el texto generado es fluido en apariencia pero frecuentemente incorrecto; los resultados en HellaSwag (27,56) y ARC-Challenge (21,76) están cerca del azar.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo entrena y evalúa en inglés; no hay garantías de comportamiento en otros idiomas.
- Sesgos de los corpus web y educativos de origen (ClimbMix, FineWeb, DCLM) que el preentrenamiento no mitiga.
- Riesgo alto de alucinación factual y matemática, incluso con el refuerzo de datos aritméticos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia.
- No se han publicado resultados de benchmarks más allá de los seis incluidos en la model card, ni variantes cuantizadas, ni recetas de despliegue en motores alternativos.
- El repositorio figura con 0 descargas y 0 likes, y un tamano de repo de 0,0 GB en el momento de la consulta, lo que sugiere un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/LT-services__Tilia-Bractea-10M
- Modelo hermano Bractea-3M: https://huggingface.co/LT-services/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- Dataset ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset SmolLM-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
- Dataset StackExchange: https://huggingface.co/datasets/common-pile/stackexchange
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
