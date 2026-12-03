# quolt/WaifuGemma4-26b-a4b-v1

## Resumen

WaifuGemma4-26b-a4b-v1 es un ajuste fino del modelo instructivo google/gemma-4-26B-A4B-it, desarrollado por el usuario quolt, orientado especificamente a roleplay, conversacion con personajes y generacion de texto conversacional. Se apoya en una arquitectura de mezcla de expertos (MoE) con 25.805.933.872 parametros totales y 3.8B parametros activos, distribuidos en 128 expertos enrutados (8 activos) mas uno compartido, a lo largo de 30 capas.

El modelo se post-entrena mediante GRPO (200 pasos, LoRA de rango 256) contra un reward model aprendido a partir de 1.2 millones de votos reales de usuarios recogidos en la arena de HiWaifu, donde los usuarios eligen entre dos respuestas candidatas dentro de sus propias conversaciones de roleplay. Este enfoque de preferencias humanas reales, en lugar de juicios de LLM o anotadores sinteticos, es la innovacion central del lanzamiento.

Es relevante porque combina un modelo base de Google con un post-entrenamiento orientado a preferencias humanas verificadas en una arena en vivo, reportando una tasa de victoria del 54.7% frente a un campo de 13 modelos y un 49.6% frente a GLM-5.1 en enfrentamientos ciegos. Se distribuye bajo licencia Apache 2.0 y soporta 17 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, 30 capas |
| Parametros totales | 25.805.933.872 (~25.8B) |
| Parametros activos | 3.8B |
| Longitud de contexto | Entrenado con contextos de 8K tokens; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, es, ru, pt, id, ar, th, fr, de, uk, vi, ja, ko, zh, tr, it, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 26B-A4B: 128 expertos enrutados con 8 activos por token, mas un experto compartido, sobre 30 capas. El checkpoint publicado esta en bfloat16 con el LoRA fusionado. El post-entrenamiento consistio en un reward model basado en Gemma 4 26B-A4B con LoRA, entrenado sobre votos de arena entre modelos cuya diferencia de Elo era inferior a 10 puntos, y despues 200 pasos de GRPO usando unicamente ese reward model como senal, con LoRA de rango 256. El modelo se entrena y sirve en modo no-thinking.

La innovacion principal es la fuente de la senal de preferencia: 1.2 millones de votos doble ciego emitidos por usuarios reales dentro de conversaciones de roleplay en la plataforma HiWaifu, en los idiomas en que escriben y al nivel de profundidad conversacional en que se encuentran. Segun el autor, el ajuste apenas degrada el rendimiento general: una variacion media de -0.3 puntos frente al base sin ajustar en 10 benchmarks generales.

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno con coherencia de personaje.
- Razonamiento y matematicas (GSM8K 96.89, MATH-500 92.80 segun el autor).
- Seguimiento de instrucciones con restricciones de formato (IFEval 89.09 prompt-level strict).
- Capacidades multimodales de entrada imagen-texto, heredadas del modelo base (pipeline image-text-to-text en los tags).
- Soporte multilingue en 17 idiomas, con evaluacion reportada en espanol, ruso, ingles, portugues, indonesio, arabe, tailandes y frances, entre otros.
- Modo no-thinking: entrenado y servido sin cadena de razonamiento explicita.
- No se documenta soporte especifico de tool calling ni function calling en la informacion disponible.
- No se documenta soporte especifico de agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta ajustado con preferencias humanas reales de conversaciones de roleplay, por lo que mantiene coherencia de personaje y naturalidad en dialogos largos mejor que el base. Adecuado para plataformas de entretenimiento conversacional.
- Atencion al cliente con tono personalizado: su capacidad conversacional multi-turno y su ventana de 8K tokens en entrenamiento (hasta 256K en el base) permiten gestionar hilos de soporte con historial extenso y respuestas con estilo adaptable.
- Generacion de contenido narrativo y ficcion interactiva: util para escritura asistida de dialogos, tramas ramificadas y narrativa por capitulos, apoyandose en su ajuste hacia respuestas que los usuarios prefieren continuar.
- Asistentes de chat multilingues: cubre 17 idiomas, lo que permite desplegar un unico modelo para comunidades con usuarios en espanol, portugues, ruso, arabe, japones, coreano o chino, entre otros.
- Evaluacion y experimentacion con RLHF/GRPO: sirve como caso de estudio reproducible de post-entrenamiento con reward models derivados de votos humanos, util para equipos de investigacion que disenen sus propias arenas de preferencias.
- Razonamiento y matematicas en produccion ligera: con 3.8B parametros activos y resultados reportados de 96.89 en GSM8K y 92.80 en MATH-500, puede cubrir tareas de resolucion de problemas y calculo en pipelines con restricciones de coste.
- Moderacion y reescritura de estilo conversacional: su sensibilidad al tono y a las preferencias de los usuarios permite reformular respuestas para hacerlas mas naturales o adecuadas al registro de una comunidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict | 89.09 |
| GSM8K | Accuracy | 96.89 |
| MATH-500 | Accuracy | 92.80 |
| MMLU | Accuracy | 88.59 |
| C-Eval | Accuracy | 78.97 |
| C-MMLU | Accuracy | 79.56 |
| ARC | Accuracy | 98.39 |
| HellaSwag | Accuracy | 79.78 |
| Winogrande | Accuracy | 85.40 |
| TruthfulQA | MC Accuracy | 75.40 |

Resultados de arena reportados por el autor:

| Comparativa | Resultado |
|---|---|
| Frente a GLM-5.1 (no-thinking), 1,430 batallas ciegas | 49.6% de victorias (sin empates) |
| Frente a GLM-5.1 con presupuesto de 300 tokens, 892 batallas | 50.1% |
| Frente a campo de 13 modelos, 9,084 batallas | 54.7% de victorias |
| Frente a su base sin ajustar (Gemma 4 26B-A4B-it) | 59.7% de victorias |
| Variacion media en 10 benchmarks generales vs. base | -0.3 puntos |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 51.6 GB de pesos, por lo que requiere al menos 2 GPU de 40 GB o una GPU de 80 GB para caber con margen de cache KV.
- En cuantizacion de 8 bits el modelo rondaria los 26 GB; en 4 bits, unos 13-14 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con A100 40 GB. El repo ocupa 51.6 GB, lo que descarta GPUs de consumo de 24 GB en bfloat16.
- En GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits) y gestion cuidadosa del contexto; no es un despliegue directo en bfloat16.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad de formato safetensors con vLLM, TGI o llama.cpp si se generan conversiones GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles. Con 3.8B parametros activos, el coste por token es bajo en comparacion con un modelo denso de 26B, lo que favorece el throughput en hardware adecuado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| WaifuGemma4-26b-a4b-v1 | 25.8B totales / 3.8B activos | 8K entrenado (256K base) | Roleplay con preferencias humanas reales (GRPO) | Apache 2.0 |
| google/gemma-4-26B-A4B-it | 25.8B totales / 3.8B activos | 256K | Modelo instructivo general | Gemma (terminos propios) |
| GLM-5.1 | No disponible | No disponible | Modelo de API frontera, no-thinking | No disponible |
| Modelos de personaje de Qwen | No disponible | No disponible | Roleplay/companero conversacional | No disponible |

El autor situa a WaifuGemma4 a la par de GLM-5.1 en enfrentamientos ciegos (49.6%) y por delante en una arena de 13 modelos (54.7%), incluyendo Gemini, DeepSeek-v4 y los modelos de personaje de Qwen. No se dispone de especificaciones tecnicas detalladas de esos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks y resultados de arena estan declarados por el autor y no han sido verificados de forma independiente.
- El ajuste esta orientado a roleplay y conversacion; puede mostrar sesgos hacia estilos de respuesta propios de ese dominio en tareas generales.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en modo no-thinking sin cadena de razonamiento.
- Entrenado con contextos de 8K tokens; aunque el base soporta 256K, el rendimiento mas alla de 8K no esta garantizado por el post-entrenamiento.
- Los votos de preferencia provienen de una unica plataforma (HiWaifu), lo que puede introducir sesgos demograficos y de estilo de esa comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Google, ya que el modelo deriva de gemma-4-26B-A4B-it.
- El modelo se sirve en modo no-thinking; no se documenta soporte de razonamiento extendido.
- No se documentan cuantizaciones oficiales ni soporte verificado de tool calling, lo que limita su uso directo en pipelines de agentes.

## Enlaces

- [Hugging Face: quolt/WaifuGemma4-26b-a4b-v1](https://huggingface.co/quolt/WaifuGemma4-26b-a4b-v1)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- Referencias citadas en los tags: arXiv 2310.03716, arXiv 2303.06135, arXiv 2505.14946, arXiv 2502.09082, arXiv 2601.21459, arXiv 2402.03300, arXiv 2607.02770
