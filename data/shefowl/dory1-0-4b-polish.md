# shefowl/Dory1.0-4B-Polish

## Resumen

Dory1.0-4B-Polish es una adaptacion al polaco del modelo NVIDIA Nemotron-Labs Dory1.0-4B, un transformer con arquitectura "looped" (bloques recurrentes compartidos) de 3.975 millones de parametros. El autor, shefowl, parte del checkpoint base en BF16, que fue entrenado principalmente en ingles y codigo: entiende polaco pero lo escribe con numerosos errores gramaticales. Esta adaptacion es un artefacto de investigacion no oficial, sin vinculo con NVIDIA, que busca corregir esa deficiencia mediante preentrenamiento continuado y ajuste supervisado.

La receta combina 30 millones de tokens de preentrenamiento continuado sobre FineWeb-2 polaco (85%) y FineWeb-Edu ingles (15%), seguido de SFT sobre datos sinteticos evaluados por un juez y una ronda adicional de SFT sobre las propias respuestas del modelo corregidas por Mistral Large. El resultado reduce los errores de idioma de 3,77 a 1,64 por cada 100 palabras en su evaluacion interna, aunque a costa de degradar la comprension lectora en polaco (Belebele pl de 41,1 a 38,0).

Es relevante ahora porque demuestra una receta replicable y barata de adaptacion linguistica sobre arquitecturas no convencionales (looped/nGPT) y porque documenta con honestidad los compromisos: mas fluidez de escritura, menos comprension y regresion en lenguas vecinas como el checo. Su licencia OpenMDW-1.1 y su naturaleza de investigacion lo hacen adecuado para experimentacion, no para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (Dory) con bloque recurrente compartido y normalizacion nGPT |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencia de 2048 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 a Q4_K_M (con importance matrix en polaco); BF16 en safetensors |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura "looped": un bloque recurrente compartido que se aplica varias veces (2 loops en entrenamiento y evaluacion), con normalizacion de pesos tipo nGPT (renormalizacion de pesos tras cada paso). De los 4B parametros, aproximadamente 1,47B corresponden a los bloques de entrada y salida, mientras que el bloque recurrente compartido permanece congelado durante la adaptacion. Requiere transformers 5.25 o superior para la arquitectura nativa `dory`.

El entrenamiento se divide en tres fases. Primero, preentrenamiento continuado (CPT) con 30 millones de tokens (FineWeb-2 polaco 85% + FineWeb-Edu ingles 15%), learning rate 2e-5 con decaimiento coseno, 65k tokens por paso, secuencia de 2048 y 2 loops, con renormalizacion de pesos tras cada paso. Despues, SFT sobre el dataset sintetico polish-sft-synthetic durante 2 epocas con LR 1e-5 y thinking desactivado. Finalmente, una ronda de SFT de correccion sobre 3.000 respuestas propias del modelo corregidas con ediciones minimas por Mistral Large (2.983 correcciones mas 1.500 filas de replay), 1 epoca y LR 5e-6. Esta ultima fase aporto una mejora de −0,47 errores por 100 palabras (intervalo pareado −0,71 a −0,23), concentrada casi toda en vocabulario.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con foco en escritura cotidiana (mensajes, correos, textos breves).
- Comprension del polaco heredada del modelo base, aunque debilitada por el CPT (ver limitaciones).
- Generacion de codigo y tareas tecnicas en ingles, heredadas del modelo base.
- Soporte de plantilla de chat con control explicito de thinking (`enable_thinking=False`); el modelo fue entrenado y evaluado con thinking desactivado.
- Capacidades multilingues limitadas a pl y en; el rendimiento en otras lenguas (p. ej. checo) empeora respecto al base.
- No se documenta soporte de tool calling ni de razonamiento agente multi-paso en la informacion disponible.
- No dispone de vision ni audio.

## Casos de uso

- Generacion de textos cotidianos en polaco: redaccion de mensajes, correos y notas breves donde la fluidez importa mas que la exactitud factual, aprovechando la reduccion de errores gramaticales de 3,77 a 1,64 por 100 palabras.
- Prototipado de asistentes conversacionales en polaco: el modelo mantiene conversaciones multi-turno con plantilla de chat y thinking desactivado, adecuado para demos y validacion de producto antes de invertir en modelos mayores.
- Investigacion en adaptacion linguistica: sirve como caso de estudio replicable de CPT + SFT + autocorreccion sobre arquitecturas looped, con receta y metricas publicadas.
- Evaluacion comparativa de arquitecturas no convencionales: permite medir como responde un modelo nGPT/looped a un dominio linguistico nuevo frente a transformers convencionales de tamano similar.
- Generacion asistida de borradores que un humano revisa: dado su indice de errores (~1 cada 60 palabras) y su tendencia a bucles, encaja en flujos con revision humana obligatoria.
- Experimentacion con cuantizacion GGUF: los ficheros Q8_0 a Q4_K_M con importance matrix en polaco permiten desplegar el modelo en hardware modesto para pruebas de calidad frente a BF16.
- Tareas de traduccion o parafrasis ingles-polaco en entornos controlados, siempre con verificacion posterior, dado que la comprension lectora en polaco se ha degradado respecto al base.

## Benchmarks y rendimiento

Evaluacion polish-writing-eval: 454 prompts de escritura cotidiana, decodificacion greedy, 2 loops, juez Mistral Large (diciembre de 2026). Menos errores es mejor; intervalo bootstrap del 95% sobre los prompts.

| Modelo | Errores de idioma / 100 palabras | Fluidez (1-5) | Tarea (1-5) | Bucles |
|---|---:|---:|---:|---:|
| Aion-1.0-Instruct-2.3B-Polish | 1,19 (1,05-1,33) | 3,65 | 3,24 | 29% |
| Ministral 3B | 1,26 (1,16-1,37) | 3,85 | 4,03 | 5% |
| **Dory1.0-4B-Polish (este modelo)** | **1,64** (1,46-1,82) | 3,70 | 3,72 | 18% |
| Dory1.0-4B, original | 3,77 (3,54-3,99) | 2,16 | 2,67 | 19% |

Progresion de la receta (errores / 100 palabras):

| Fase | Datos | Errores / 100 palabras |
|---|---|---:|
| Original | — | 3,77 |
| CPT 30M tokens + SFT | FineWeb-2 pl 85% + FineWeb-Edu en 15%; polish-sft-synthetic | 2,11 |
| + SFT sobre respuestas propias corregidas | 3.000 respuestas corregidas por Mistral Large | 1,64 |

FLORES-200 devtest (nats por pasaje relativos al ingles): original 1,97 → este modelo 1,60. Belebele: polaco 41,1 → 38,0; ingles 56,6 → 58,3. FLORES checo: 615 → 665 nats por pasaje (empeora).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia comoda.
- VRAM estimada en GGUF Q4_K_M: en torno a 2,5-3 GB de pesos, desplegable en GPUs de 4-6 GB.
- GPU recomendadas: RTX 4090 o A100/H100 para BF16; RTX 3060/4060 o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, tanto en BF16 (RTX 3090/4090, 24 GB) como en cuantizaciones Q4-Q8 en GPUs de 6-8 GB.
- Opciones de despliegue: transformers 5.25 o superior con la arquitectura nativa `dory`; llama.cpp mediante el fork indicado en la model card del modelo base para los GGUF; no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion greedy con 2 loops y `max_new_tokens` moderado es la configuracion recomendada para limitar bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Errores / 100 palabras (pl) | Fluidez | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dory1.0-4B-Polish | ~4B | No disponible | 1,64 | 3,70 | OpenMDW-1.1 | Hugging Face |
| Aion-1.0-Instruct-2.3B-Polish | 2,3B | No disponible | 1,19 | 3,65 | No disponible | Hugging Face |
| Ministral 3B | 3B | No disponible | 1,26 | 3,85 | No disponible | Hugging Face |
| Dory1.0-4B original | ~4B | No disponible | 3,77 | 2,16 | OpenMDW-1.1 | Hugging Face (NVIDIA) |

El modelo no lidera en calidad de escritura en polaco: Aion (2,3B) y Ministral 3B cometen menos errores, y Ministral obtiene mejor fluidez y tarea. Su ventaja relativa es haber partido de un base que escribia polaco muy deficientemente y haberlo llevado a un rendimiento competitivo con una receta documentada y de bajo coste.

## Limitaciones y advertencias

- Sigue cometiendo errores gramaticales: aproximadamente uno cada 60 palabras, mas que la adaptacion Aion pese a tener el triple de parametros, porque esta ultima recibio 6 veces mas preentrenamiento en polaco.
- La comprension lectora en polaco cae: Belebele pl de 41,1 a 38,0. El CPT compro fluidez de escritura, no comprension.
- Regresion en lenguas no objetivo: el checo empeora en FLORES (615 → 665 nats por pasaje).
- Bucles en aproximadamente una de cada seis respuestas con decodificacion greedy; se recomienda limitar `max_new_tokens`.
- Conocimiento factual debil, heredado del modelo base a esta escala; riesgo alto de alucinacion en datos concretos.
- No incluye ajuste de seguridad adicional al del modelo base; es un artefacto de investigacion, no un producto.
- Requiere transformers 5.25 o superior y, para GGUF, un fork especifico de llama.cpp; la integracion con otros servidores de inferencia no esta documentada.
- Licencia OpenMDW-1.1: conviene revisar sus terminos antes de uso comercial. Los datos de entrenamiento son FineWeb-2 y FineWeb-Edu (ODC-By) y datos sinteticos propios (CC BY 4.0).
- Modelo no oficial, sin afiliacion con NVIDIA; el soporte y las actualizaciones dependen de un unico autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/Dory1.0-4B-Polish
- Pesos GGUF: https://huggingface.co/shefowl/Dory1.0-4B-Polish-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Dataset de SFT sintetico: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset de evaluacion: https://huggingface.co/datasets/shefowl/polish-writing-eval
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Adaptacion hermana Aion-1.0-Instruct-2.3B-Polish: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
