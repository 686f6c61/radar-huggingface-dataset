# nkthebass/tinybrainbot-10m-v2-base

## Resumen

TinyBrainBot-10M-v2-Base es un modelo de lenguaje base de tipo Llama (`LlamaForCausalLM`) entrenado desde cero por el autor independiente nkthebass. Con 9.902.336 parámetros totales, se posiciona como un modelo de escala ultrapequeña orientado a texto general en inglés: texto web, preguntas y respuestas, datos factuales y sentido común, con la aritmética como una parte menor de la mezcla. Es la segunda versión del linaje de 10M del autor y sustituye a TinyBrainBot-10M-Base.

La relevancia de este modelo no está en competir con modelos de gran escala, sino en servir como banco de pruebas reproducible de entrenamiento desde cero a bajo coste y como referencia dentro de la categoría de modelos de 10M de parámetros o menos. Usa una arquitectura transformer estándar sin código personalizado, con atención de grupos de consultas (GQA), SwiGLU, RMSNorm y RoPE, y un vocabulario de 4096 tokens.

El modelo se entrenó con 10.20B tokens y se publica en formato safetensors y GGUF (F16 y Q8_0), lo que facilita su ejecución en CPU y en hardware muy modesto. Es un modelo base: continúa texto, no mantiene conversación. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), GQA, SwiGLU, RMSNorm, RoPE |
| Parámetros totales | 9.902.336 (8.85M no-embedding + 1.05M embedding atado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | F16 (GGUF, 20 MB), Q8_0 (GGUF, 11 MB); pesos safetensors en precisión nativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Dimensión oculta | 256 |
| Capas | 12 |
| Cabezas de atención | 4 cabezas de consulta de 64 dimensiones, 2 cabezas KV (GQA) |
| Dimensión FFN (SwiGLU) | 704 |
| Vocabulario | 4096 tokens, BPE byte-level (dígitos separados uno por token, espacios preservados) |
| Tokens de entrenamiento | 10.20B (8.57B pretraining + 1.59B decay + 39M tune) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con la pila estándar de Llama: 12 capas, dimensión oculta de 256, 4 cabezas de consulta de 64 dimensiones con 2 cabezas KV (atención de grupos de consultas), FFN SwiGLU de 704, RMSNorm y RoPE. El embedding está atado a la cabeza de salida. No hay innovaciones arquitectónicas propias; el interés está en la receta de entrenamiento y en la tokenización: un vocabulario de 4096 tokens con dígitos separados uno por token y espacios preservados exactamente, decisión que busca facilitar el razonamiento aritmético a escala tan pequeña.

El entrenamiento consumió 10.20B tokens en tres fases: 8.57B de pretraining a tasa de aprendizaje constante, 1.59B de decay y un ajuste final de 39M tokens (300 pasos) sobre preguntas cortas de ciencia, Q&A de ciencia y procedimientos, y texto de actividades cotidianas. La mezcla de pretraining incluye DCLM-Ultra filtrado y deduplicado (25%), Cosmopedia (24.6%), conjuntos destilados de Q&A y hechos (15%), FineWeb-Edu (10%), aritmética con drills propios, Orca-Math y UltraData-Math (9%), TinyStories (8%), sentido común y escritura explicativa destilada (4.4%) y leads de Wikipedia (4%). En la fase de decay el peso se desplaza hacia Cosmopedia (27.9%), Q&A y hechos con GooAQ (21.6%) y sentido común y how-to. No se menciona RLHF ni DPO; es un modelo base sin alineamiento conversacional.

## Capacidades

- Generación de texto en inglés: continuación de texto corto y simple, acorde a su escala.
- Razonamiento básico de sentido común y respuesta a preguntas de ciencia elemental (ARC-Easy, ARC-Challenge).
- Aritmética elemental: sumas y operaciones simples, con formatos de número variados (números grandes, comas, dinero).
- Comprensión de frases y elección de continuaciones plausibles (PIQA, HellaSwag).
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Modo thinking, visión o audio: no disponible.
- Es un modelo base: no mantiene diálogo ni sigue instrucciones de chat de forma fiable.

## Casos de uso

- Experimentación educativa con entrenamiento desde cero: sirve para estudiar recetas de mezcla de datos, fases de decay y ajuste fino a escala de 10M de parámetros sin coste de cómputo relevante.
- Generación de texto de relleno o prototipado: continuación de frases cortas en inglés para maquetas de interfaz o pruebas de pipelines de generación antes de pasar a modelos mayores.
- Clasificación por perplejidad o scoring de continuaciones: útil para tareas de elección múltiple donde se puntúa cada opción, como en los benchmarks que reporta el autor.
- Aritmética simple en entornos embebidos: con GGUF Q8_0 de 11 MB puede ejecutarse en dispositivos con recursos mínimos para operaciones aritméticas básicas en texto.
- Investigación sobre tokenización: su vocabulario con dígitos separados permite estudiar el efecto de la tokenización numérica en tareas aritméticas a pequeña escala.
- Pruebas de despliegue de infraestructura: modelo ligero para validar pipelines de vLLM, llama.cpp, LM Studio o Jan antes de desplegar modelos de producción de mayor tamaño.
- Referencia en la categoría de modelos ultrapequeños: comparación de rendimiento frente a otros modelos de 10M en la Open SLM Leaderboard.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, conjuntos de test completos, acc_norm (no verificados de forma independiente):

| Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|--:|--:|--:|--:|--:|--:|
| TinyBrainBot-10M-v2-Base | 9.90M | 28.28 | 46.97 | 27.99 | 60.72 | 37.50 |
| min-spark-1.7 | 9.98M | 29.65 | 39.90 | 24.15 | 60.39 | 36.60 |
| Ethoric-10M | 9.97M | 28.75 | 37.58 | 24.66 | 59.85 | 41.60 |
| ForgePlex-M2.2-10M | 9.99M | 29.19 | 39.77 | 22.70 | 59.79 | 37.40 |
| heron1i-flash-lite-v2 | 9.92M | 28.86 | 38.89 | 23.38 | 58.54 | 36.70 |

Resultados aritméticos adicionales del autor (acc_norm):

| Conjunto | Puntuación |
|---|--:|
| ArithMark-3 (público) | 37.5 |
| Historias aritméticas escritas por Gemma (544) | 35.3 |
| Historias aritméticas escritas por Llama (1.093) | 36.3 |
| 23 temas aritméticos ausentes en ArithMark-3, redacciones nuevas (1.380) | 38.0 |
| Formatos de número no vistos: números grandes / comas / dinero | 46.7 / 52.9 / 53.0 |
| Ecuaciones desnudas de ArithMark-3 ("43 + 19 =") | 39.4 |
| ArithMark-2 | 29.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; el modelo completo en F16 ocupa unos 20 MB.
- GPU recomendadas: cualquier GPU consumer moderna o integrada; no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en todas las GPU actuales, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Jan, text-generation-inference (etiqueta compatible) y vLLM.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo, la latencia será de milisegundos en hardware moderno y el throughput estará limitado por el ancho de banda de memoria, no por la capacidad de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|--:|--:|---|---|---|
| TinyBrainBot-10M-v2-Base | 9.90M | 1024 | Apache 2.0 | HF, GGUF | Mejor ARC-E y ARC-C de la tabla; peor HellaSwag y ArithMark-3 que algunos rivales |
| min-spark-1.7 | 9.98M | No disponible | No disponible | HF | Mejor HellaSwag y PIQA de la tabla |
| Ethoric-10M | 9.97M | No disponible | No disponible | HF | Mejor ArithMark-3 de la tabla |
| ForgePlex-M2.2-10M | 9.99M | No disponible | No disponible | HF | Rendimiento intermedio en todas las tareas |

Los datos de los modelos comparables proceden de la Open SLM Leaderboard citada por el autor; contexto y licencia de los rivales no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida: la calidad del texto generado será corta y simple; no es apto para generación de contenido complejo o de largo alcance.
- Es un modelo base: no sigue instrucciones de chat ni mantiene conversaciones multi-turno; requiere prompting de continuación.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; no soporta castellano ni otros idiomas.
- Riesgo alto de alucinación en datos factuales, esperable a esta escala y con esta mezcla de datos.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con texto web filtrado, puede reproducir sesgos presentes en DCLM, FineWeb-Edu y Wikipedia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de calidad para producción.
- Benchmarks no verificados de forma independiente: los resultados son declarados por el autor y el índice de inteligencia de la Open SLM Leaderboard incluye un conjunto privado (ArithMark-4) que no se puede reproducir.
- Los pesos se reemplazaron el 2026-12-10 con un ajuste corto; conviene fijar la revisión concreta del repositorio para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Versión anterior: https://huggingface.co/nkthebass/tinybrainbot-10m-base
- Modelo hermano de 3M: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset DCLM-Ultra: https://huggingface.co/datasets/ArrowLabs/DCLM-Ultra
