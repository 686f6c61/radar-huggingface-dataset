# oneiron-dev/gemma-4-E2B-it-MTP-GGUF

## Resumen

`oneiron-dev/gemma-4-E2B-it-MTP-GGUF` es un modelo borrador (drafter) en formato GGUF diseñado para acelerar la inferencia de `google/gemma-4-E2B-it` mediante decodificación especulativa en llama.cpp. No es un modelo generalista: su única función es proponer los próximos tokens que el modelo objetivo verifica en un solo paso, reduciendo el coste por token generado. Lo publica el usuario `oneiron-dev` bajo licencia Apache 2.0 y está etiquetado con `speculative-decoding`, `mtp` (multi-token prediction), `gemma4` y `drafter`.

El borrador se describe como un cuerpo de 4 capas en F16 con una cabeza de salida congelada Q4_0 de centro equilibrado, y ocupa unos 86 MiB adicionales de memoria GPU. Según las mediciones del autor en una RTX 4090 con decodificación greedy y un solo usuario, acelera la decodificación de Gemma 4 E2B de 287,38 a 513,62 tok/s en IFEval (1,787x), con picos de 625,49 tok/s en GSM8K (2,181x). Es relevante porque permite mejorar el throughput de un modelo pequeño ya desplegado sin cambiar el modelo objetivo ni el pipeline, con un coste de memoria mínimo.

El repositorio ocupa 0,1 GB y el recuento de parámetros no está verificado por la plataforma; el autor no publica el número exacto de parámetros del borrador en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (cuerpo F16) con cabeza de salida congelada Q4_0 de centro equilibrado; predicción multi-token (MTP) como drafter |
| Parametros totales | no disponible (recuento sin verificar en Hugging Face) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (único archivo publicado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de predicción multi-token (MTP) pensado para funcionar junto a `google/gemma-4-E2B-it` en llama.cpp. Su cuerpo tiene 4 capas en F16 y una cabeza de salida congelada cuantizada en Q4_0 con centro equilibrado. En decodificación especulativa, el borrador genera varias propuestas de tokens y el modelo objetivo las verifica en paralelo en un único paso, aceptando las coincidentes. El autor indica que la build b13526 de llama.cpp reconoce automáticamente el modo `draft-mtp`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo base declarado es `google/gemma-4-E2B-it` con relación `drafter`, y el autor advierte explícitamente que este borrador solo funciona con Gemma 4 E2B y no con otros modelos.

## Capacidades

- Predicción multi-token (MTP) para decodificación especulativa en llama.cpp.
- Aceleración de la decodificación de `google/gemma-4-E2B-it` en escenarios de un solo usuario.
- Integración automática con llama.cpp (build b13526 reconoce `draft-mtp`).
- Compatible con `llama-server` mediante descarga directa desde Hugging Face (`-hf` / `-hfd`).
- No es un modelo de propósito general: no genera respuestas finales por sí solo, sino propuestas que el modelo objetivo valida.
- Soporte multilingüe: limitado al inglés según la model card.

## Casos de uso

- Aceleración de inferencia local de Gemma 4 E2B en estaciones de trabajo con una sola GPU: se carga el borrador junto al modelo objetivo en llama.cpp y se obtiene hasta 1,79x de velocidad en decodificación greedy, con solo 86 MiB extra de VRAM.
- Servicio interactivo de un solo usuario (chat, asistente personal, generación de texto en notebook): la decodificación especulativa reduce la latencia percibida por token en cargas donde el batch es 1.
- Evaluación y benchmarking de pipelines de IA: útil para comparar el rendimiento de llama.cpp con y sin decodificación especulativa sobre IFEval, HumanEval o GSM8K sin cambiar el modelo objetivo.
- Generación de código asistida en local: en HumanEval el borrador alcanza 577,9 tok/s (2,024x), lo que reduce el tiempo de espera en autocompletado o generación de fragmentos de código con Gemma 4 E2B.
- Razonamiento matemático de un solo turno: en GSM8K se midió 625,49 tok/s (2,181x), adecuado para prototipos de resolución de problemas paso a paso en local.
- Despliegue en GPUs de gama consumer: al añadir solo 86 MiB, cabe en tarjetas donde Gemma 4 E2B ya se ejecuta en Q4_K_M, sin necesidad de hardware adicional.
- Experimentación con decodificación especulativa en investigación: sirve como referencia reproducible para estudiar el impacto de distintos drafters en la calidad y velocidad de salida.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por la plataforma), en RTX 4090, un solo usuario, decodificación greedy, llama.cpp upstream:

| Dataset | Prompts | Decode speed (tok/s) | Speed-up vs decodificación simple | Speed-up vs mejor drafter público |
|---|---|---|---|---|
| IFEval | 80 | 513,62 | 1,787x | 1,1204x |
| HumanEval | 20 | 577,90 | 2,024x | 1,1101x |
| GSM8K | 20 | 625,49 | 2,181x | 1,1397x |

El autor indica que la línea base sin drafter en IFEval es de 287,38 tok/s y que el mejor drafter público comparado es `xbill9`.

## Requisitos de hardware

- VRAM adicional del borrador: aproximadamente 86 MiB en GPU, según el autor.
- VRAM total: la del modelo objetivo `gemma-4-E2B-it` en Q4_K_M más los 86 MiB del borrador; no se publica una cifra cerrada en la información disponible.
- GPU recomendadas: RTX 4090 (donde se midieron los benchmarks); por el tamaño reducido del borrador, cabe en prácticamente cualquier GPU que ya ejecute Gemma 4 E2B.
- GPU consumer: sí, siempre que el modelo objetivo quepa en la tarjeta; el borrador añade un coste marginal.
- Opciones de despliegue: llama.cpp (build b13526 o superior, con soporte `draft-mtp`) y `llama-server` con descarga directa desde Hugging Face.
- Latencia y throughput: 513,62 tok/s en IFEval, 577,90 tok/s en HumanEval y 625,49 tok/s en GSM8K (RTX 4090, un usuario, greedy).
- Comando de ejemplo del autor: `llama-server -hf unsloth/gemma-4-E2B-it-GGUF:Q4_K_M -hfd oneiron-dev/gemma-4-E2B-it-MTP-GGUF:F16 --no-mmproj`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E2B-it-MTP-GGUF | Drafter MTP para Gemma 4 E2B | no disponible | 1,787x–2,181x vs decodificación simple (RTX 4090, greedy) | Apache 2.0 | Hugging Face, GGUF |
| xbill9 (mejor drafter público comparado) | Drafter para Gemma 4 E2B | no disponible | 1,1204x–1,1397x más lento que este borrador según el autor | no disponible | no disponible |
| google/gemma-4-E2B-it (modelo objetivo) | Modelo generativo | no disponible | 287,38 tok/s en IFEval sin drafter | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo funciona con `google/gemma-4-E2B-it`; no es compatible con otros modelos.
- La decodificación especulativa puede alterar el texto generado: el autor reporta que, con el borrador, la redacción de Gemma cambió en 76 de 80 prompts de prueba incluso con decodificación greedy. No se midió si la calidad mejora o empeora.
- Si se necesita exactamente el texto que produce Gemma por sí sola, no debe usarse decodificación especulativa.
- La aceleración está pensada para un solo usuario; con varios usuarios concurrentes puede ser más rápido usar decodificación por lotes.
- Los benchmarks son declarados por el autor y no están verificados por la plataforma; las cifras dependen de la build de llama.cpp, la GPU y los ajustes de decodificación.
- El modelo está etiquetado solo en inglés; no se declara soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo objetivo `google/gemma-4-E2B-it`, que no se detallan en la información disponible.
- No se publican datos sobre sesgos, alucinación ni comportamiento fuera de los benchmarks reportados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF del modelo objetivo usado en el ejemplo: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Metadatos JSON de la release: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF/resolve/main/oneiron-release.json
