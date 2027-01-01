# SLM-Records/nkthebass__tinybrainbot-10m-v2-base

## Resumen

TinyBrainBot-10M-v2-Base es un modelo de lenguaje base de 9,9 millones de parámetros entrenado desde cero por el usuario nkthebass y publicado en el Hub bajo el perfil SLM-Records. Se implementa como un `LlamaForCausalLM` estándar (sin código personalizado) y se distribuye en `transformers`, `safetensors` y GGUF, con licencia Apache 2.0 y capacidad únicamente en inglés.

El modelo se entrenó sobre 10.200 millones de tokens procedentes de una mezcla de corpus web, Q&A, conocimiento factual, sentido común, texto educativo y matemáticas (DCLM-Ultra, FineWeb-Edu, Cosmopedia, TinyStories, Wikipedia, gooaq, YouTube filtrado de Common Pile y dos datasets de problemas matemáticos). Sucedió a TinyBrainBot-10M-Base y hereda el enfoque de TinyBrainBot-3M-v2-Base: priorizar texto web, preguntas y respuestas y sentido común, con la aritmética como componente menor.

Su relevancia es experimental y de investigación: sirve como referencia reproducible de un modelo extremadamente pequeño (10M) entrenado desde cero, útil para estudiar curvas de escalado, ajuste fino en hardware muy limitado y comparativas dentro de la categoría de modelos de 10M o menos. Los pesos se reemplazaron el 11 de diciembre de 2026 con un ajuste breve de 300 pasos (39M tokens) orientado a preguntas y respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only |
| Parámetros totales | 9.902.336 (8,85M no-embedding + 1,05M de embedding atado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 y Q8_0 (GGUF); safetensors en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Modelo transformer decoder-only con la implementación estándar de Llama (sin código propio), embeddings atados entre entrada y salida y 9,9 millones de parámetros totales, de los que 8,85M son no-embedding y 1,05M corresponden al embedding compartido. No se emplea arquitectura MoE, SSM ni mecanismos de atención lineal.

El entrenamiento se realizó desde cero sobre 10.200 millones de tokens (10,16B en la versión anterior de los pesos) con una mezcla que incluye DCLM-Ultra, DCLM-Ultra-1.1, smollm-corpus, gooaq, común-pile/youtube_filtered, FineWeb-Edu, Cosmopedia, TinyStories, Wikipedia, orca-math-word-problems-200k y UltraData-Math. Posteriormente se aplicó una sintonización de 300 pasos con 39 millones de tokens centrada en preguntas y respuestas, problemas de palabras y ciencia breve. La model card menciona que el modelo puede mostrar su razonamiento dentro de etiquetas think en los ejemplos; el tokenizador incorpora una plantilla de chat, aunque los archivos GGUF no la incluyen.

## Capacidades

- Generación de texto en inglés como modelo base (continuación de texto).
- Respuesta a preguntas simples mediante plantilla de chat definida en el tokenizador.
- Aritmética básica y problemas de palabras, con baja fiabilidad a este tamaño.
- Conocimiento general y sentido común de nivel elemental.
- Producción ocasional de bloques de razonamiento con etiquetas think.
- Finalización controlada mediante el token especial `<|end|>` como `eos_token_id`.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.

## Casos de uso

- Investigación sobre escalado de modelos: permite entrenar o reproducir experimentos con un presupuesto de cómputo mínimo y comparar curvas frente a modelos de 3M y 10M.
- Laboratorio de dentro-a-las-fronteras: útil para validar pipelines de tokenización, formato de dataset y métricas de evaluación con un punto de referencia pequeño antes de escalar a modelos mayores.
- Prototipado educativo de generación de texto en `transformers`, `llama.cpp` o LM Studio con archivos GGUF de 11 MB (Q8_0) o 20 MB (F16), asequibles en cualquier portátil.
- Pruebas unitarias de infraestructura de inferencia: sirve para comprobar servidores vLLM, TGI o endpoints compatibles con un modelo de carga instantánea y requisitos ínfimos.
- Demo interactiva en web o entornos con recursos muy limitados: por su tamaño puede ejecutarse en CPU, aunque la calidad de respuesta sea baja.
- Serie de evaluación aritmética: sus resultados en ArithMark y en conjuntos aritméticos generados por Gemma y Llama ilustran metodologías de evaluación de razonamiento numérico en modelos pequeños.
- Generación de texto breve y continuaciones cortas (por ejemplo, frases de ejemplo) cuando se necesita un modelo sin coste de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index de la model card (0-shot, acc_norm, conjuntos de test completos, puntuados como texto plano sin plantilla de chat):

| Benchmark | Valor |
|---|---|
| ARC-Easy | 44,49 |
| ARC-Challenge | 26,54 |
| HellaSwag (validation) | 28,61 |
| PIQA (validation) | 58,71 |
| ArithMark-3.0 | 39,00 |

Comparativa facilitada por el autor (según el Open SLM Leaderboard; 10M parámetros o menos):

| Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|
| **TinyBrainBot-10M-v2-Base** | 9,90M | 28,61 | 44,49 | 26,54 | 58,71 | 39,00 |
| min-spark-1.7 | 9,98M | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 |
| Ethoric-10M | 9,97M | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |
| heron1i-flash-lite-v2 | 9,92M | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |

Resultados aritméticos adicionales (acc_norm; conjuntos nunca vistos en entrenamiento, escritos por Gemma y Llama):

| Conjunto | Puntuación |
|---|---:|
| ArithMark-3 (público) | 39,0 |
| Historias aritméticas de Gemma (544) | 33,8 |
| Historias aritméticas de Llama (1.093) | 39,1 |
| 23 temas aritméticos fuera de ArithMark-3 (1.380) | 39,9 |
| Formatos numéricos no vistos: grandes / comas / dinero | 46,0 / 56,5 / 54,5 |
| Ecuaciones desnudas de ArithMark-3 ("43 + 19 =") | 37,8 |
| ArithMark-2 | 30,8 |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en F16 (9,9M parámetros) y unos 11-20 MB en los GGUF publicados (Q8_0 y F16).
- GPU recomendadas: no necesita GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090), así como en iGPU.
- Cabe en cualquier GPU consumer y también en Raspberry Pi o móvil.
- Opciones de despliegue: `transformers`, `llama.cpp` (con los GGUF F16 y Q8_0), LM Studio, Jan, y servidores TGI o vLLM por compatibilidad con endpoints; la model card no documenta cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | ARC-E | PIQA | ArithMark-3 |
|---|---:|---|---|---|---:|---:|---:|
| TinyBrainBot-10M-v2-Base | 9,90M | No disponible | Apache 2.0 | Hub de HF (safetensors y GGUF) | 44,49 | 58,71 | 39,00 |
| min-spark-1.7 | 9,98M | No disponible | No disponible | Referenciado en el Open SLM Leaderboard | 39,90 | 60,39 | 36,60 |
| Ethoric-10M | 9,97M | No disponible | No disponible | Referenciado en el Open SLM Leaderboard | 37,58 | 59,85 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | No disponible | No disponible | Referenciado en el Open SLM Leaderboard | 39,77 | 59,79 | 37,40 |

## Limitaciones y advertencias

- A este tamaño el modelo comete muchos errores: el autor indica que acierta 9 de 20 preguntas de prueba en `samples.md`.
- Dominio exclusivamente en inglés; no hay evidencia de capacidades multilingües.
- Poca coherencia en generaciones largas; tras la plantilla de chat, las respuestas pueden contener bloques con etiquetas think y razonamiento incorrecto.
- En continuación de texto libre tiende a cortar tras una frase con `<|end|>` y a iniciar una pregunta no relacionada, por lo que conviene pasar ese token como `eos_token_id`.
- Riesgo de alucinación alto por volumen de parámetros y datos; no debe usarse en producción para tareas sensibles (salud, legal, finanzas).
- Los archivos GGUF no incluyen la plantilla de chat; para usar la modalidad Q&A hay que aplicar `tokenizer.apply_chat_template` con la versión de `transformers`.
- Los pesos se reemplazaron el 11 de diciembre de 2026; resultados previos en publicaciones externas pueden no corresponder a la versión actual.
- La licencia Apache 2.0 permite uso comercial, pero el bajo rendimiento desaconseja su empleo en aplicaciones reales.
- No se documenta longitud de contexto, zona horaria de entrenamiento ni datos de sesgos; asumir sesgos presentes en los corpus web, TinyStories y dígitos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-10m-v2-base
- TinyBrainBot-10M-Base (predecesor): https://huggingface.co/nkthebass/tinybrainbot-10m-base
- TinyBrainBot-3M-v2-Base (referencia arquitectónica): https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
