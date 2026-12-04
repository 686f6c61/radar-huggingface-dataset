# nkthebass/tinybrainbot-360m-a75m-v5.1-base

## Resumen

TinyBrainBot-360M-A75M-v5.1-Base es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 383,4 millones de parámetros totales y 75,7 millones activos por token, emplea 24 expertos SwiGLU por capa con enrutamiento top-4, y se carga como un `MixtralForCausalLM` estándar sin código personalizado. Está entrenado sobre 17,9B tokens y aspira a ofrecer un modelo pequeño de inglés con conocimientos de nivel escolar y aritmética básica.

El modelo sustituye a TinyBrainBot-360M-A75M-v4.1-MoE-Base y mejora sus resultados en HellaSwag, ARC y PIQA. Su relevancia radica en que es un experimento de entrenamiento desde cero completamente abierto (pesos safetensors y GGUF), con licencia Apache 2.0 y un tamaño que cabe en hardware de consumo. La ventana de contexto es de 2.048 tokens y el vocabulario de 32.000 tokens SentencePiece.

Se distribuye como modelo base: continúa texto y no mantiene conversación. Existe una versión Instruct separada dentro de la colección v5.1. El autor advierte que los pesos se reemplazaron el 27 de noviembre de 2026 tras no confirmarse una puntuación previa de 53,0 en ArithMark-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), estilo Mixtral; RMSNorm, RoPE, GQA |
| Parametros totales | 383.429.376 (383,4M) |
| Parametros activos | 75,7M no-embedding por token + 24,6M de embedding atado |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); safetensors en precisión original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 12 capas, dimensión oculta de 768, 12 cabezas de consulta de 64 dimensiones y 4 cabezas KV (GQA), RMSNorm y RoPE. Cada capa incorpora 24 expertos SwiGLU de anchura 512 con enrutamiento top-4. El vocabulario es de 32.000 tokens SentencePiece y, en esta versión, conserva los saltos de línea, algo que los modelos anteriores de la familia con este tokenizador no habían visto.

El entrenamiento consta de 17,9B tokens: 16,7B de preentrenamiento con tasa de aprendizaje constante y 1,2B en una fase de decaimiento. La mezcla de preentrenamiento incluye un 44% de web educativo (FineWeb-Edu, DCLM, finepdfs-edu), 13% Wikipedia, 11% libros e historias (Gutenberg, BookCorpus, TinyStories), 9% matemáticas (MegaMath, FineMath, Orca-Math), 9% código (the-stack-smol), 7% Cosmopedia y 7% conjuntos destilados de preguntas, hechos y razonamiento. La fase de decaimiento se centra en preguntas y hechos (26%) y libros de texto de nivel escolar. No se documenta el uso de RLHF o DPO, coherente con su naturaleza de modelo base.

## Capacidades

- Generación de texto en inglés con continuación coherente de pasajes.
- Razonamiento básico de nivel escolar y respuesta a preguntas de conocimiento general.
- Aritmética elemental: obtuvo 44,4 en 1.380 problemas aritméticos retenidos de temas y formulaciones no vistas.
- Capacidad de código limitada, derivada del 9% de datos de the-stack-smol.
- Soporte multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- No es un modelo conversacional; requiere la versión Instruct para diálogo.

## Casos de uso

- Prototipado de investigación sobre MoE de pequeño tamaño: sirve para estudiar enrutamiento de expertos, eficiencia de parámetros activos y dinámicas de entrenamiento desde cero en un modelo que cabe en una sola GPU.
- Generación de texto asistida en local: continuación de párrafos, resúmenes o borradores en inglés sobre hardware de consumo gracias a sus 239 MB en Q4_K_M.
- Clasificación y etiquetado de texto ligero: al ser un modelo base, puede adaptarse mediante fine-tuning para tareas de clasificación con presupuesto de cómputo mínimo.
- Educación y demostraciones: su entrenamiento centrado en conocimiento escolar y aritmética lo hace adecuado para experimentos docentes sobre capacidades emergentes en modelos pequeños.
- Evaluación comparativa de modelos pequeños: su integración en el Open SLM Leaderboard permite usarlo como referencia en estudios de escalado y mezcla de datos.
- Despliegue en dispositivos con recursos limitados: los GGUF de 239-768 MB permiten ejecutarlo en llama.cpp, Ollama, LM Studio o Jan en portátiles sin GPU dedicada.
- Fine-tuning de dominio específico: la licencia Apache 2.0 y el tamaño reducido facilitan adaptaciones a nichos concretos con datos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, conjuntos de test completos, acc_norm (raw acc entre paréntesis). Datos no verificados de forma independiente.

| Modelo | Params | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---|---|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v5.1-Base | 383M (75M activos) | 25,96 | 37,90 (32,46) | 58,12 (65,36) | 35,75 (33,02) | 67,57 (65,83) | 40,20 (40,00) |
| TinyBrainBot-360M-A75M-v4.1-MoE-Base | 383M (75M activos) | 24,40 | 37,27 | 55,64 | 32,34 | 66,32 | 42,00 |
| GPT-X3-150M | 149M | 33,05 | 46,2 | 59,6 | 31,3 | 71,3 | 50,9 |
| Boris-2-Preview-2 | 144M | 30,58 | 46,6 | 59,1 | 30,2 | 70,8 | 42,2 |
| KLM-1.5 | 99M | 30,26 | 43,7 | 59,7 | 32,7 | 68,5 | 48,2 |
| Sol Pro | 138M | 28,60 | 46,7 | 54,0 | 31,8 | 71,0 | 36,0 |

En 1.380 problemas aritméticos retenidos, con temas y formulaciones no vistas, el modelo obtiene 44,4. Los datos de los modelos comparados provienen del Open SLM Leaderboard.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB en F16, 0,4 GB en Q8_0 y 0,24 GB en Q4_K_M para los pesos; añadir memoria para el contexto de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 1-2 GB de VRAM, e incluso en CPU y dispositivos integrados.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama, Jan; también compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Int Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v5.1-Base | 383M (75M activos) | 2.048 | 25,96 | Apache 2.0 | Hugging Face |
| TinyBrainBot-360M-A75M-v4.1-MoE-Base | 383M (75M activos) | no disponible | 24,40 | Apache 2.0 (según familia) | Hugging Face |
| GPT-X3-150M | 149M | no disponible | 33,05 | no disponible | Open SLM Leaderboard |
| Boris-2-Preview-2 | 144M | no disponible | 30,58 | no disponible | Open SLM Leaderboard |
| KLM-1.5 | 99M | no disponible | 30,26 | no disponible | Open SLM Leaderboard |

Los modelos comparados superan a TinyBrainBot en el índice global pese a tener menos parámetros totales, aunque este último mantiene ventaja en PIQA y ARC-Challenge frente a algunos de ellos.

## Limitaciones y advertencias

- Modelo base: no está alineado para conversación ni sigue instrucciones; para diálogo se requiere la versión Instruct.
- Solo inglés: no soporta otros idiomas de forma fiable.
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación inherente a un modelo de este tamaño entrenado sobre todo con datos web y sintéticos.
- Sesgos potenciales derivados de FineWeb-Edu, DCLM, Wikipedia y corpus de libros, no documentados ni mitigados explícitamente.
- Los resultados de benchmarks son declarados por el autor y no verificados de forma independiente; el propio autor reconoce que una puntuación previa de ArithMark-3 no se confirmó en conjuntos ocultos.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte.
- El rendimiento en tareas de código y matemáticas avanzadas es limitado por el tamaño y la composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-base
- Versión posterior v6: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Modelo anterior v4.1: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v4.1-moe-base
- Colección TinyBrainBot v5.1: https://huggingface.co/collections/nkthebass/tinybrainbot-v51-6ae62c352c75b96d0106e2fd
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
