# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

tokspur DFlash2 para Qwen4-35B-A3B es un modelo borrador (drafter) de decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla San Digital y se ha entrenado especificamente contra el modelo objetivo Qwen4-35B-A3B en cuantizacion Q4_K. Su funcion es proponer varios tokens por ronda de decodificacion que el modelo objetivo verifica y acepta o rechaza, acelerando la inferencia sin alterar la distribucion de salida.

El borrador es una red causal de cinco capas con 395 millones de parametros totales, que propone hasta siete tokens por ronda. El modelo objetivo aporta el tokenizador, los embeddings y la cabeza de salida, con un vocabulario completo de 248.320 tokens. Se distribuye en dos formatos: un checkpoint BF16 en safetensors para el runtime tokspur y una conversion Q8_0 en GGUF para llama.cpp con soporte DFlash2.

Su relevancia practica esta en el rendimiento medido en Apple Silicon: sobre un M5 Max de 40 nucleos, tokspur 0.7.0 alcanzo 325,07 tokens/s en el conjunto de 11 trazas (381,79 tokens/s en las seis prompts cronometradas), frente a 40,15 tokens/s con decodificacion directa solo del objetivo. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador causal de 5 capas (decodificacion especulativa DFlash2) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un borrador causal de cinco capas entrenado por ajuste fino contra el objetivo Qwen4-35B-A3B en Q4_K. Propone hasta siete tokens por ronda; el objetivo verifica cada propuesta y aporta el tokenizador, los embeddings y la cabeza de salida. El checkpoint BF16 contiene 81 tensores y 790.326.320 bytes; la conversion Q8_0 ocupa 431.125.312 bytes.

El ajuste fino se realizo sobre los datasets `google-research-datasets/mbpp` y `openai/gsm8k`. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base declarado es Chris0105/Qwen4-35B-A3B-Loop-DFlash2.

## Capacidades

- Decodificacion especulativa: propone hasta siete tokens por ronda que el objetivo verifica.
- Aceleracion de inferencia sobre Qwen4-35B-A3B Q4_K sin cambiar la distribucion de salida del objetivo.
- Reproduccion de salidas greedy: en tokspur reprodujo los 484 tokens greedy de 11 trazas, incluidas llamadas a herramientas y ediciones de codigo.
- Integracion con dos runtimes: tokspur 0.7.0 o superior (BF16) y llama.cpp con soporte DFlash2 (Q8_0).
- Soporte de vocabulario completo de 248.320 tokens.
- No es un modelo autonomo: no genera texto por si mismo sin el modelo objetivo.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Aceleracion de servidores de inferencia locales: desplegar el borrador junto al objetivo Q4_K en tokspur o llama.cpp para multiplicar el throughput en Apple Silicon, pasando de 40,15 a 325,07 tokens/s en las pruebas del autor.
- Asistentes de codigo en estaciones de trabajo Mac: la reproduccion exacta de salidas greedy en tokspur (484 de 484 tokens en 11 trazas, incluidas ediciones de codigo) permite usar el modelo en pipelines que requieren determinismo.
- Automatizacion con llamadas a herramientas: las trazas de prueba incluyen tool calls; util para agentes que ejecutan funciones y necesitan baja latencia en local.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia para medir tasas de aceptacion (378 de 523 propuestas aceptadas en llama.cpp) y comparar runtimes.
- Despliegue en hardware de memoria unificada: tokspur selecciona presupuestos nativos de 25, 27, 36 o 48 GiB segun la memoria instalada, lo que facilita el ajuste en Macs de 32 a 64+ GiB.
- Investigacion sobre borradores especulativos: el par objetivo-borrador permite estudiar el impacto de la cuantizacion del borrador (Q8_0 frente a BF16) en la fidelidad de las salidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput tokspur en M5 Max de 40 nucleos (11 trazas) | 325,07 tokens/s |
| Throughput tokspur en M5 Max de 40 nucleos (6 prompts cronometradas) | 381,79 tokens/s |
| Throughput solo objetivo en tokspur (mismo Mac de 128 GiB) | 40,15 tokens/s |
| Reproduccion greedy en tokspur | 484 de 484 tokens en 11 trazas |
| Coincidencia en llama.cpp (Q8_0, 7 propuestas) | 8 de 11 trazas identicas al objetivo |
| Propuestas aceptadas en llama.cpp | 378 de 523 |
| Primera divergencia en llama.cpp (tool call parcel) | token 22 |
| Primera divergencia en llama.cpp (saludo de razonamiento) | token 19 |
| Primera divergencia en llama.cpp (historial de resultado de herramienta) | token 18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el borrador BF16 ocupa unos 0,79 GB y la conversion Q8_0 unos 0,43 GB; el objetivo Q4_K requiere aproximadamente 33,33 GB en total con el borrador incluido.
- GPU recomendadas: el rendimiento documentado corresponde a Apple Silicon (M5 Max de 40 nucleos, 128 GiB). No se detallan resultados en A100, H100 ni RTX 4090.
- Consumer GPU: no se documenta compatibilidad ni rendimiento en GPUs de consumo; las pruebas de llama.cpp se hicieron con compilacion CPU (`--device none`, `-ngl 0`).
- Despliegue: tokspur 0.7.0 o superior (BF16) y llama.cpp con soporte DFlash2 (Q8_0). Las revisiones de llama.cpp probadas son `8e86d543` y `b50ae14f`.
- Presupuestos de memoria en tokspur: 25, 27, 36 o 48 GiB nativos segun memoria unificada instalada; los cuatro se probaron en un M5 Max de 128 GiB, pendiente de validacion en Macs fisicas de 32, 36, 48 y 64 GiB.
- Latencia y throughput: ver la tabla de benchmarks; el servidor tokspur expone la API en `http://127.0.0.1:18081/v1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tokspur DFlash2 (este) | 395 M | no disponible | Borrador especulativo para Qwen4-35B-A3B | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (objetivo) | 35B (A3B) | no disponible | Modelo generativo objetivo | no disponible en esta ficha | ggml-org/Qwen4-35B-A3B-GGUF |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | no disponible | no disponible | Borrador base del que deriva este ajuste | no disponible | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere siempre el objetivo Qwen4-35B-A3B Q4_K y no genera texto por si mismo.
- Fidelidad dependiente del runtime: en tokspur reprodujo el 100% de los tokens greedy en las 11 trazas; en llama.cpp solo 8 de 11 coincidieron con la salida solo-objetivo, con divergencias desde el token 18 en tres prompts.
- La cuantizacion del borrador afecta a la fidelidad: usar una sola propuesta o el borrador BF16 sin cuantizar reprodujo las mismas primeras divergencias en los tres prompts problematicos.
- Idiomas: solo se declara ingles; no hay soporte multilingue documentado.
- Contexto: la longitud de contexto no se especifica en la model card.
- Validacion de hardware incompleta: los presupuestos de memoria de tokspur se probaron solo en un M5 Max de 128 GiB; la cualificacion en Macs de 32, 36, 48 y 64 GiB esta pendiente.
- Rendimiento no verificado en GPUs dedicadas (A100, H100, RTX 4090): las pruebas publicadas son de Apple Silicon y CPU.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del objetivo Qwen4-35B-A3B, cuyos terminos deben respetarse por separado.
- Riesgo de alucinacion: inherente al modelo objetivo, no al borrador, que solo propone tokens verificados por el objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Modelo base: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2
- Objetivo Q4_K GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/d41263c4956a3c8eaec6b6f3b7139b0f82fb7f2e
- Runtime tokspur: https://github.com/san-digital/tokspur
- Revision de llama.cpp probada: https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
- Segunda revision de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/b50ae14ff36d3ffaafd098a4782bda202a6d96a0
- Pull request DFlash2 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33695
