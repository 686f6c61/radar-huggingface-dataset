# SmallAICreator/MiDo-70M-v4

## Resumen

MiDo-70M-v4 es un modelo de lenguaje de 70,4 millones de parámetros (45,2M sin contar los embeddings) entrenado desde cero por UltraLabs (SmallAICreator). Su particularidad es que se ha entrenado principalmente mediante destilación de conocimiento: aprende de la distribución completa de salidas de SmolLM2-360M en lugar de solo de las etiquetas del siguiente token. La versión v4 añade 5,23B de tokens destilados adicionales sobre v3, alcanzando unos 16,2B de tokens en total, con un cambio de mezcla de datos orientado a ficción, relatos cortos, guías prácticas y libros de texto.

La arquitectura es un decoder estilo Qwen3 con 15 capas, tamaño oculto de 512, FFN de 1536, 8 cabezas de consulta y 2 de clave/valor (dimensión de cabeza 64), RoPE y embeddings atados. El contexto es de 2.048 tokens. El modelo se distribuye en cuatro subcarpetas: el modelo de chat recomendado tras SFT (raíz y `sft/`), el modelo tras SFT y DPO (`final/`), el modelo base solo con preentrenamiento (`pretrain-final/`) y los pesos base de v3 como punto de partida (`init-v3-base/`).

Es relevante ahora porque demuestra que un modelo de 70M entrenado con unos 16B de tokens y destilación puede superar a Pythia-70M en la media de seis tareas (42,78 frente a 36,57) y acercarse a Falcon-H1-Tiny-90M con dos órdenes de magnitud menos de tokens de entrenamiento. Está pensado para inferencia en dispositivo y despliegues con recursos muy limitados, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Qwen3: 15 capas, hidden size 512, FFN 1536, 8 cabezas de consulta / 2 de clave-valor (dim. de cabeza 64), RoPE, embeddings atados |
| Parametros totales | 70.403.456 (70,4M); 45,2M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Profesor de destilacion | SmolLM2-360M (destilacion de logits) |
| Tokens de entrenamiento | ~16,2B en total (v1 5,70B + v3 5,24B + v4 5,23B) |
| Ajuste de chat | SFT (420 pasos) y DPO (3.581 pasos: hh-rlhf, PKU-SafeRLHF) |
| Formato de chat | ChatML con etiquetas im_start/im_end |
| Computo de entrenamiento | Una sesion de Kaggle TPU v5e-8, 7,3 horas |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Qwen3 con 15 capas, tamaño oculto 512, FFN de 1536 y atención con 8 cabezas de consulta frente a 2 de clave-valor, lo que reduce el coste de atención. Usa RoPE para la codificación posicional y embeddings atados entre entrada y salida, lo que explica que 25,2M de los 70,4M de parámetros correspondan a la matriz de embeddings compartida.

El entrenamiento combina preentrenamiento desde cero con destilación de conocimiento: en lugar de entrenar solo con etiquetas de siguiente token, el modelo aprende de la distribución completa de probabilidades de SmolLM2-360M. La mezcla de datos de v4 incluye web, DCLM, Cosmopedia, Wikipedia, ficción de Project Gutenberg, relatos de Cosmopedia, WikiHow, libros de texto (OpenStax, Stanford, Khan Academy), algo de matemáticas, código y un banco de hechos. El ajuste de chat se hace en dos fases: SFT de 420 pasos y DPO de 3.581 pasos con hh-rlhf y PKU-SafeRLHF. El autor declara higiene de benchmarks: no se entrenó con preguntas de benchmark y se descartaron documentos de WikiHow con más de dos coincidencias de shingles de 8 palabras contra HellaSwag.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Razonamiento básico de sentido común y comprensión lectora de frases cortas (evaluado en ARC, HellaSwag, PIQA, LAMBADA, Winogrande).
- Conocimiento factual limitado, reforzado parcialmente con un banco de hechos en el dataset.
- Nociones elementales de matemáticas y código, aunque reducidas en v4 para dar espacio a ficción.
- Capacidad de seguir el formato de chat con roles user/assistant mediante plantilla de chat.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Multilingüe: solo inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Clasificación y etiquetado de texto en el dispositivo: con 70M de parámetros y pesos en fp32 de unos 0,6 GB, se puede ejecutar en CPU o en GPUs integradas para tareas de clasificación de frases cortas o extracción de intención en inglés, sin depender de la nube.
- Autocompletado y generación de texto embebida: su contexto de 2.048 tokens y su coste de inferencia mínimo permiten integrarlo en editores o formularios para sugerencias de texto corto en inglés.
- Prototipado educativo y experimentación: sirve como base para estudiar destilación de conocimiento y ajuste SFT/DPO en un modelo pequeño, con un coste de entrenamiento de una sola sesión de TPU v5e-8 de 7,3 horas.
- Respuestas conversacionales de dominio acotado: con el modelo de chat (raíz o `final/`) se pueden construir asistentes de FAQ o atención básica en inglés donde las respuestas sean cortas y el contexto no supere 2.048 tokens.
- Generación de texto creativo breve: la mezcla de v4 incluye ficción de Gutenberg y relatos, lo que lo hace adecuado para generar microrelatos o descripciones cortas en inglés.
- Evaluación comparativa de modelos pequeños: como baseline reproducible en pipelines de evaluación con lm-evaluation-harness para comparar arquitecturas y estrategias de destilación a escala de 70M.
- Filtrado y puntuación de candidatos: puede usarse para puntuar la probabilidad de frases o respuestas candidatas en sistemas de ranking ligero, gracias a su bajo coste por token.

## Benchmarks y rendimiento

Resultados con lm-evaluation-harness 0.4.13, zero-shot, fp32, longitud máxima 2.048, batch size 8 y conjuntos de test completos.

| Tarea (metrica) | Pythia-70M | MiDo v3 Base | MiDo v3 Chat | MiDo v4 Base | MiDo v4 Chat |
|---|---|---|---|---|---|
| ARC-Easy (acc_norm) | 35,23 | 42,21 | 46,34 | 43,27 | 44,53 |
| ARC-Challenge (acc_norm) | 21,93 | 27,82 | 26,45 | 27,22 | 27,13 |
| HellaSwag (acc_norm) | 27,38 | 31,58 | 32,14 | 33,32 | 34,41 |
| LAMBADA OpenAI (acc) | 22,71 | 29,01 | 26,68 | 35,20 | 34,85 |
| PIQA (acc_norm) | 59,19 | 59,96 | 63,22 | 60,66 | 64,09 |
| Winogrande (acc) | 52,96 | 50,51 | 49,72 | 51,14 | 51,70 |
| Media de seis tareas | 36,57 | 40,18 | 40,76 | 41,80 | 42,78 |
| SciQ (acc) | 64,00 | 76,30 | 74,60 | 74,50 | 73,10 |
| BLiMP (acc) | 74,16 | 77,43 | 77,08 | 79,65 | 77,28 |
| LAMBADA standard (acc) | – | – | – | 21,73 | 16,92 |
| WikiText (bits por byte, menor es mejor) | – | 0,957 | 1,056 | 0,979 | 1,104 |

Comparación con Falcon-H1-Tiny-90M (cifras reportadas por TII, ajustes no declarados; ARC-Challenge en precisión simple):

| Tarea | Falcon-H1-Tiny-90M Base | Falcon-H1-Tiny-90M Instruct | MiDo-70M v4 Chat |
|---|---|---|---|
| ARC-Challenge | 24,40 (acc) | 23,89 (acc) | 27,13 (acc_norm) |
| HellaSwag (acc_norm) | 37,52 | 36,53 | 34,41 |
| LAMBADA OpenAI (acc) | 35,08 | 34,46 | 34,85 |
| PIQA (acc_norm) | 65,13 | 63,32 | 64,09 |
| Winogrande (acc) | 51,30 | 50,59 | 51,70 |
| Media de cinco tareas | 42,69 | 41,76 | 42,44 |
| Parámetros | 90M | 90M | 70M |
| Tokens de entrenamiento | ~800B | ~800B | ~16B |

Como referencia adicional, el azar promedia 29,2 en las seis tareas y SmolLM2-135M (el doble de tamaño y ~2T tokens) promedia 49,3.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan unos 0,28 GB (70,4M × 4 bytes); el repositorio completo ocupa 0,6 GB por incluir varias carpetas de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre, incluidas GTX 1050, RTX 2060, RTX 4090, A100 y H100; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPUs integradas y en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (etiqueta endpoints_compatible) y cualquier runtime compatible con safetensors; no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponible; no se publican medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media de benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiDo-70M-v4 Chat | 70,4M | 2.048 | 42,78 (seis tareas) | Apache 2.0 | Hugging Face, transformers |
| Pythia-70M | 70M | 2.048 | 36,57 (seis tareas) | Apache 2.0 | Hugging Face, transformers |
| Falcon-H1-Tiny-90M Instruct | 90M | no disponible | 41,76 (cinco tareas) | no disponible en la informacion | Hugging Face, transformers |
| SmolLM2-135M | 135M | no disponible | 49,3 (seis tareas) | Apache 2.0 | Hugging Face, transformers |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo alto de alucinación en conocimiento factual: el modelo base tiene 70M de parámetros y el banco de hechos del dataset es limitado; v4 redujo matemáticas, código y hechos para dar espacio a ficción.
- El autor advierte que el modelo SFT (raíz y `sft/`) es el mejor para conversar; el modelo tras DPO (`final/`) obtiene mejor media de benchmarks pero puede no ser preferible en diálogo.
- El modelo base requiere prompts en formato pregunta-respuesta (`Q: ...\nA:`), no ChatML.
- No dispone de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en runtimes ligeros sin conversión manual.
- Los benchmarks de Falcon-H1-Tiny-90M no son directamente comparables: TII no declara el harness ni el número de shots y usa precisión simple en ARC-Challenge.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan evaluaciones de sesgo, toxicidad ni seguridad más allá del DPO con hh-rlhf y PKU-SafeRLHF.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que indica un modelo muy reciente y con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/MiDo-70M-v4
- Versión anterior v3: https://huggingface.co/SmallAICreator/MiDo-70M-v3
- Modelo profesor SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Falcon-H1-Tiny-90M Base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Base
- Blog técnico de Falcon-H1-Tiny: https://tiiuae-tiny-h1-blogpost.hf.space/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
