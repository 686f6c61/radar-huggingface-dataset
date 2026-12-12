# shefowl/Nanbeige4.3-3B-Polish

## Resumen

Nanbeige4.3-3B Polish es una adaptación al polaco del modelo compacto Nanbeige4.3-3B, desarrollada por el usuario independiente shefowl. El modelo base, obra de Nanbeige, es un transformer con arquitectura "looped" (22 capas ejecutadas dos veces) orientado a tareas agénticas y tool calling. El problema que aborda esta adaptación es concreto: el modelo original escribe polaco con numerosos errores gramaticales y de elección léxica, lo que lo hace poco útil para generación de texto en ese idioma.

La adaptación se realizó en tres fases: preentrenamiento continuado (CPT) con 50 millones de tokens en polaco e inglés, ajuste supervisado (SFT) sobre respuestas propias del modelo corregidas por un modelo más capaz (Mistral Large), y una interpolación final al 75% con los pesos originales para contener el fenómeno de repetición en bucle. El resultado reduce los errores de escritura en polaco aproximadamente a la mitad (de 2,17 a 1,15 errores por cada 100 palabras) manteniendo las capacidades de tool calling y matemáticas en niveles cercanos al original.

Es relevante ahora porque demuestra que con un presupuesto reducido (unas 5 horas en una A100 para el CPT) se puede adaptar un modelo de 3B a un idioma de recursos medios sin degradar sus capacidades agénticas, y porque publica una metodología de evaluación reproducible junto con cuantizaciones GGUF listas para usar. No obstante, se trata de un trabajo no oficial, sin afiliación con Nanbeige, y con solo 25 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas "looped" (22 capas ejecutadas dos veces) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 a Q4_K_M (con importance matrix en polaco); pesos originales en safetensors (bf16) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nanbeige4.3-3B: un transformer de 22 capas que se ejecutan dos veces (looped transformer), lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Los pesos requieren el código remoto del modelo base (`trust_remote_code=True`) y, según la model card, el KV cache falla en `generate()` con transformers 4.47, 4.51, 4.57 y 5.23; con transformers 5 es necesario recalcular los buffers de RoPE tras la carga.

El entrenamiento consta de tres etapas. Primero, CPT con 50 millones de tokens (FineWeb-2 Polish, Polish Dynaword y FineWeb-Edu inglés en proporción 60/25/15) mediante LoRA r128 sobre todas las capas lineales de los bloques del transformer, con LR 1e-4 y schedule warmup-stable-decay, en 763 pasos de 65k tokens (unas 5 horas en una A100). Segundo, SFT con LoRA r64 y LR 1e-4 durante una época sobre 1.800 respuestas propias en polaco corregidas por Mistral Large, más 1.000 respuestas en inglés y 296 respuestas en inglés con modo thinking como replay. Tercero, interpolación de pesos: `final = original + 0.75 × (tuned − original)`, que conserva casi toda la reducción de errores y baja las repeticiones en bucle del 17% al 10%. Se probó también DPO sobre correcciones mínimas, que redujo los errores a 0,74/100 palabras pero duplicó los bucles, por lo que se descartó.

## Capacidades

- Generación de texto en polaco con calidad notablemente superior al modelo base (1,15 frente a 2,17 errores por 100 palabras en modo no-thinking).
- Generación de texto en inglés, con mejora también en la modelización de texto plano (FLORES-200 inglés: 315 frente a 403 nats por pasaje).
- Tool calling / function calling: BFCL del 87,2% en 500 tareas (llamada correcta o rechazo correcto) y 86,1% de argumentos correctos en 400 tareas de herramientas.
- Razonamiento matemático multilingüe en modo thinking: MGSM inglés 58/60 y alemán 54/60.
- Modo thinking disponible (heredado del modelo base), aunque la model card recomienda el modo no-thinking para escritura en polaco.
- Capacidades agénticas y de razonamiento multi-paso heredadas del modelo base.
- Traducción y modelización multilingüe: mejora en FLORES-200 para polaco, inglés, alemán y checo.

## Casos de uso

- Generación de contenido editorial en polaco: el modelo produce texto con la mitad de errores gramaticales y léxicos que el base, adecuado para borradores de artículos, descripciones de producto o correos, siempre con revisión humana.
- Asistencia de escritura y corrección: puede reescribir o completar textos en polaco en modo no-thinking, con una tasa de repetición del 10% que conviene monitorizar.
- Agentes con herramientas en entornos polacos: el 87,2% de BFCL permite integrarlo en asistentes que consulten APIs, reservas o bases de datos, manteniendo el soporte de function calling del original.
- Atención al cliente automatizada en polaco: conversaciones multi-turno con respuestas en el idioma del usuario, apoyadas en tool calling para consultas de estado o gestión de pedidos.
- Evaluación comparativa de adaptaciones lingüísticas: el dataset polish-writing-eval y la metodología publicada permiten reproducir la comparación con otros modelos polacos pequeños.
- Despliegue en hardware modesto: con cuantizaciones GGUF Q4_K_M a Q8_0 y llama.cpp, puede ejecutarse en GPU de consumo para prototipos y demos locales.
- Traducción y procesamiento de textos multilingües: la mejora en FLORES-200 en polaco, inglés, alemán y checo lo hace útil para tareas de traducción asistida de baja latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre polish-writing-eval (454 prompts de escritura cotidiana, modo no-thinking, decodificación greedy, juez Mistral Large, diciembre de 2026). Menos errores es mejor.

| Modelo | Errores/100 palabras (todas) | Errores/100 palabras (sin bucles) | Fluidez 1–5 | Tarea 1–5 | Bucles |
|:--|--:|--:|--:|--:|--:|
| Ministral 3B | 1,26 | 1,25 | 3,85 | 4,02 | 5% |
| Aion-1.0-Instruct-2.3B-Polish | 1,18 | 1,47 | 3,65 | 3,24 | 29% |
| Dory1.0-4B-Polish | 1,63 | 1,90 | 3,70 | 3,72 | 18% |
| K2-Horizon-0.9B-Polish | 1,18 | 1,98 | 3,16 | 2,83 | 31% |
| **Este modelo (3B)** | **1,15** | **1,17** | 3,54 | 3,82 | 10% |
| Nanbeige4.3-3B original | 2,17 | 2,21 | 2,67 | 3,41 | 5% |

Con el muestreo recomendado del modelo base (temperatura 0,6, top-p 0,95, top-k 20): 1,49 errores/100 palabras y 7% de bucles, frente a 2,74 y 5% del original.

Otras comprobaciones (original → este modelo):

| Prueba | Original | Este modelo |
|:--|--:|--:|
| BFCL, 500 tareas, no-thinking | 88,2% | 87,2% |
| BFCL, 400 tareas de herramientas, argumentos correctos | 82,4% | 86,1% |
| MGSM inglés, 60 problemas, thinking | 56/60 | 58/60 |
| MGSM alemán, 60 problemas, thinking | 52/60 | 54/60 |
| FLORES-200 polaco, nats por pasaje | 658 | 432 |
| FLORES-200 inglés, nats por pasaje | 403 | 315 |
| FLORES-200 alemán, nats por pasaje | 600 | 488 |
| FLORES-200 checo, nats por pasaje | 769 | 674 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB solo para pesos (tamaño del repo), más overhead de KV cache y activaciones; el KV cache falla en `generate()` con varias versiones de transformers, lo que obliga a generar sin caché (lento) o a usar llama.cpp.
- VRAM estimada en GGUF: alrededor de 4,5 GB para Q8_0 y unos 2,5–3 GB para Q4_K_M, según el tamaño típico de un modelo de 4,17B parámetros.
- GPU recomendadas: A100 (usada en el entrenamiento), H100 o RTX 4090 para inferencia en bf16; GPU de consumo con 8 GB o más para cuantizaciones Q4_K_M.
- Cabe en GPU de consumo: sí, con GGUF Q4_K_M o Q8_0 en tarjetas de 8–12 GB.
- Opciones de despliegue: llama.cpp (evaluación realizada con esta herramienta), Ollama a partir de los GGUF, y transformers con `trust_remote_code=True` (con las limitaciones de KV cache y RoPE indicadas). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento del CPT tardó unas 5 horas en una A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Errores/100 palabras (sin bucles) | Fluidez | Licencia | Disponibilidad |
|:--|--:|--:|--:|--:|:--|:--|
| Nanbeige4.3-3B Polish (este) | 4,17B | no disponible | 1,17 | 3,54 | Apache 2.0 | Hugging Face, GGUF |
| Ministral 3B | ~3B | no disponible | 1,25 | 3,85 | no disponible | no disponible |
| Aion-1.0-Instruct-2.3B-Polish | ~2,3B | no disponible | 1,47 | 3,65 | no disponible | Hugging Face |
| Dory1.0-4B-Polish | ~4B | no disponible | 1,90 | 3,70 | no disponible | Hugging Face |
| Nanbeige4.3-3B original | 4,17B | no disponible | 2,21 | 2,67 | Apache 2.0 | Hugging Face |

La comparación se limita al benchmark polish-writing-eval publicado por el propio autor; no hay datos de MMLU, HumanEval u otros benchmarks estándar para estos modelos en la información disponible.

## Limitaciones y advertencias

- Modelo no oficial: no está afiliado a Nanbeige y no ha pasado por una revisión formal de calidad.
- Tasa de bucles del 10% en modo no-thinking (17% antes de la interpolación); puede degradar respuestas largas.
- El KV cache falla en `generate()` con transformers 4.47, 4.51, 4.57 y 5.23; con transformers 5 hay que recalcular los buffers de RoPE manualmente.
- Los errores de elección léxica persisten como lagunas de conocimiento; los errores de flexión son "casi aciertos" (la forma correcta está en el top 5 en el 80% de los casos).
- Solo soporta polaco e inglés de forma declarada; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al requerir `trust_remote_code=True` se ejecuta código del autor del modelo base, lo que implica un riesgo de seguridad en producción.
- Solo 25 descargas y 0 likes en el momento de la ficha: ecosistema y validación comunitaria muy limitados.
- La evaluación usa un juez automático (Mistral Large) y un dataset propio del autor, lo que introduce posible sesgo de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish
- GGUF del modelo: https://huggingface.co/shefowl/Nanbeige4.3-3B-Polish-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de evaluación: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Aion-1.0-Instruct-2.3B-Polish: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Dory1.0-4B-Polish: https://huggingface.co/shefowl/Dory1.0-4B-Polish
- K2-Horizon-0.9B-Polish: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Polish Dynaword: https://huggingface.co/datasets/SlayerLab/polish-dynaword
