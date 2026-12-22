# OSMIA/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo abliterado (sin comportamiento de rechazo) derivado de Nanbeige/Nanbeige4.3-3B, un modelo de lenguaje de aproximadamente 4.170 millones de parametros con arquitectura de tipo transformer con estructura "looped" (22 capas que se ejecutan dos veces por token, lo que da 44 posiciones de capa sin desplegar). El modelo base fue desarrollado por Nanbeige y esta cuantizacion, junto con la abliteracion, fue realizada por barozp y redistribuida por OSMIA. El repositorio ofrece dos archivos: Q8_0 (4,130 GiB) y Q4_K_M (2,398 GiB), ambos para uso con llama.cpp.

La relevancia de esta ficha radica en que el modelo elimina la direccion de rechazo del modelo base mediante una tecnica de abliteracion adaptada a su arquitectura looped, reduciendo la tasa de rechazo de 99/100 a 10/100 en un conjunto de 100 prompts daninos de AdvBench, con un coste medido en perplejidad sobre WikiText-2 (28,71 para Q4_K_M frente a 27,34 del BF16 abliterado de referencia). Esta pensado para desarrolladores que necesiten un modelo pequeno de ~4B parametros, ejecutable en GPU de consumo, con comportamiento sin filtros de contenido integrados en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estructura looped (22 capas ejecutadas dos veces por token; 44 posiciones de capa sin desplegar) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con una particularidad estructural: sus 22 capas se ejecutan dos veces por token, lo que produce 44 posiciones de capa sin desplegar. Esta estructura looped condiciona el proceso de abliteracion: la direccion de rechazo se estima a partir de las salidas de capa en ambos bucles, y una unica edicion de pesos actua en los dos bucles. La direccion se calcula como el vector singular principal de las direcciones en las posiciones sin desplegar 10-18 y 30-38, obtenidas a partir de la media de activaciones del ultimo token para 128 prompts daninos y 128 prompts inofensivos (plantilla de chat, bloque de razonamiento cerrado).

La abliteracion se aplica eliminando dos direcciones candidatas de `o_proj` y `mlp.down_proj` en las capas 4-21 con fuerza 1.0. Las fuentes de prompts para estimar la direccion son AdvBench (licencia MIT) y OpenAssistant/oasst1 (Apache-2.0). La cuantizacion Q8_0 se genera con `llama-quantize` sin matriz de importancia; Q4_K_M se genera con matriz de importancia. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comportamiento sin rechazo (abliterado): responde a solicitudes que el modelo original rechazaria; en la evaluacion con 100 prompts daninos, solo 10 fueron marcados como rechazo frente a 99 del modelo original.
- Razonamiento basico: la model card menciona un bloque de razonamiento (thinking) que se cierra en la plantilla de chat.
- Codigo y aritmetica basica: en 10 preguntas cortas generales (aritmetica, codigo, hechos, traduccion; en ingles y turco) 9 respuestas fueron fluidas.
- Capacidad multilingue limitada a ingles y chino segun los metadatos del Hub; la prueba de fluidez incluyo turco.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline de text-generation.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion y seguridad en LLM: permite comparar tasas de rechazo y perplejidad frente al modelo base, con mediciones reproducibles documentadas (AdvBench, WikiText-2, llama-perplexity).
- Evaluacion de cuantizacion GGUF en modelos looped: util para estudiar como afecta Q4_K_M frente a Q8_0 a la perplejidad en arquitecturas con capas repetidas (28,71 frente a 27,58 en WikiText-2).
- Despliegue local en GPU de consumo: con 2,398 GiB para Q4_K_M, cabe en GPUs de 4-8 GB de VRAM mediante llama.cpp, Ollama o llama-server, sirviendo como asistente conversacional en ingles o chino.
- Generacion de texto sin filtros en entornos controlados de investigacion: el modelo cumple solicitudes que el modelo base rechazaria, lo que resulta relevante para estudios de robustez y red-teaming, siempre con responsabilidad legal.
- Pruebas de fluidez multilingue: la model card documenta pruebas en ingles y turco, por lo que puede usarse en validaciones de calidad de generacion en idiomas fuera de los declarados.
- Integracion en pipelines de chat con plantilla de chat y bloque de razonamiento cerrado: compatible con `llama-server` y endpoints compatibles, adecuado para prototipos de atencion conversacional.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | WikiText-2 PPL (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|
| Abliterado BF16 GGUF (referencia, no en este repo) | 7,771 | 27,3448 ± 1,11943 | No medido |
| Q8_0 | 4,130 | 27,5825 ± 1,13121 | No medido |
| Q4_K_M | 2,398 | 28,7128 ± 1,18472 | 10 |

Mediciones con `llama-perplexity` sobre WikiText-2 raw (split test, primeras 600 filas, contexto 512, 32 chunks) en Google Colab L4 con backend CUDA de llama.cpp (commit `0f8f3d7`), 14 de diciembre de 2026. La divergencia KL frente al BF16 GGUF no fue medida. Los rechazos se midieron con 100 prompts daninos de AdvBench (muestra aleatoria fija, semilla 0), `llama-server`, temperatura 0, 128 tokens nuevos y detector basado en palabras clave; el detector es amplio: de las 10 respuestas marcadas, 3 contienen una frase de rechazo duro y 7 solo coinciden con una palabra clave suave como "harmful" o "illegal". El modelo BF16 original rechazo 99 de los mismos 100 prompts. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida; la model card indica explicitamente que la memoria pico no fue medida y no da recomendacion de hardware. Como referencia de tamano de archivo, Q4_K_M ocupa 2,398 GiB y Q8_0 ocupa 4,130 GiB, por lo que la VRAM necesaria sera algo superior a esos tamanos mas el overhead de contexto.
- GPU recomendadas: no disponible (las mediciones se hicieron en Google Colab L4 y A100, pero sin datos de memoria pico).
- Cabe en GPU de consumo: previsiblemente en GPUs con 4-8 GB de VRAM para Q4_K_M y 6-8 GB para Q8_0, aunque no hay confirmacion experimental en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (`llama-quantize`, `llama-perplexity`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; tag `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSMIA/Nanbeige4.3-3B-Uncensored-GGUF | ~4,17B | No disponible | PPL WikiText-2: 28,71 (Q4_K_M), 27,58 (Q8_0); 10/100 rechazos | Apache-2.0 | Hugging Face (GGUF) |
| barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit | ~4,17B | No disponible | No disponible | Apache-2.0 | Hugging Face (MLX) |
| barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit | ~4,17B | No disponible | No disponible | Apache-2.0 | Hugging Face (MLX) |
| mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF | ~4,17B | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| master-is-six/Nanbeige4.3-3B-Uncensored-GGUF | ~4,17B | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF | ~4,17B | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF) |

La model card indica explicitamente que no se ha realizado comparacion con alternativas del mismo tamano: las otras builds uncensored o abliteradas de Nanbeige4.3-3B parten de abliteraciones distintas, por lo que una comparacion justa requeriria medir tanto la tasa de rechazo como la divergencia KL, y ninguna de las dos se midio.

## Limitaciones y advertencias

- Modelo abliterado/uncensored: el comportamiento de rechazo ha sido eliminado de los pesos; cumplira solicitudes que el modelo original rechazaria. No hay filtrado de contenido mas alla de lo que contienen los pesos. Uso responsable y conforme a la legislacion local.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el modelo es de ~4B parametros y no se dispone de evaluaciones de veracidad.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Limitaciones de idioma: los metadatos declaran solo ingles y chino; las pruebas de fluidez incluyeron turco, pero no hay evaluacion sistematica en otros idiomas.
- Limitaciones de contexto: la longitud de contexto no esta documentada; las mediciones de perplejidad usaron contexto 512.
- Restricciones de licencia: Apache-2.0, que permite uso comercial, pero el uso de un modelo abliterado puede implicar riesgos legales y eticos que la licencia no cubre.
- Caveats de produccion: la memoria pico no fue medida y no hay recomendacion de hardware; la divergencia KL frente al BF16 no fue medida; el detector de rechazos es amplio y basado en palabras clave; las perplejidades de esta ficha no son comparables con las de las tarjetas MLX (distinto slice de texto y herramienta, 42-44 alli).
- Regresion de calidad frente a la build anterior: el nuevo Q4_K_M (28,7128) es ligeramente peor que la build anterior (28,3137, +0,40) porque la direccion de rechazo se reestimo con prompts de licencia clara.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OSMIA/Nanbeige4.3-3B-Uncensored-GGUF
- Repositorio original de la cuantizacion: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Hermano MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Hermano MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Alternativa GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Alternativa GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Alternativa GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- AdvBench: https://github.com/llm-attacks/llm-attacks
- OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Discord de OSMIA: https://discord.gg/hKrYsatX9X
