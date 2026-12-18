# oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF

## Resumen

`gemma-4-E2B-it-MTP-v1-GGUF` es un drafter de decodificación especulativa por predicción multi-token (MTP) en formato GGUF, publicado por oneiron-dev bajo licencia Apache-2.0. No es un modelo generativo independiente: se acopla a `google/gemma-4-E2B-it` como modelo objetivo y a su modelo auxiliar (`google/gemma-4-E2B-it-assistant`) para acelerar la inferencia en `llama.cpp` upstream.

El problema que resuelve es el cuello de botella de ancho de banda de memoria que introduce la cabeza de salida de 262.144 tokens del asistente oficial de Gemma-4-E2B-it en un solo GPU. La propuesta es un cuerpo de 4 capas en F16 con una cabeza de salida `Q4_0` de covarianza completa centrada y equilibrada, congelada byte a byte durante el entrenamiento, y destilación on-policy sobre 13.304 prompts nuevos y disjuntos.

La relevancia es práctica: en una RTX 4090 y con `llama.cpp`, el drafter eleva la decodificación de usuario único de 287,38 tok/s (objetivo sin especulación) a 513,62 tok/s, un 1,787x, con una longitud de aceptación viva de 2,899 tokens por ronda y un tamaño de archivo de 73,7 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (cuerpo del drafter MTP) con cabeza de salida de 262.144 tokens; decodificación especulativa multi-token |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no se infiere el tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el benchmark se ejecutó con `-c 4096` sobre el modelo objetivo |
| Tipos de cuantizacion | Cuerpo en F16 y cabeza de salida `Q4_0` (congelada); KV cache `q8_0` en las pruebas |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El drafter sigue el esquema MTP de Gemma-4: un cuerpo de 4 capas en F16 que propone varios tokens por adelantado y una cabeza de salida de vocabulario completo (262.144 entradas) que el modelo objetivo verifica en un único forward pass. La innovación central de esta versión es mantener la cabeza `Q4_0` con covarianza completa centrada y equilibrada completamente congelada, byte a byte, mientras se escala el conjunto de datos de destilación on-policy fresca.

El entrenamiento se describe como el ganador de siete rondas iterativas sobre una RTX 4090, con destilación de prefijo recurrente, continuación de ruta dura (hard-path) y una fase final con 13.304 prompts nuevos y disjuntos. El resultado reportado es un aumento de la longitud de aceptación viva de 2,366 (asistente QAT `Q4_0` público más rápido) a 2,899 tokens por ronda, con un archivo de 73,7 MB. En las pruebas, la variante con continuación ordinaria y la de continuación de ruta dura rinden ligeramente por debajo (512,57 y 511,82 tok/s), por lo que la ganancia principal proviene de los datos frescos, no de las continuaciones.

## Capacidades

- Aceleración de la decodificación especulativa del modelo objetivo `google/gemma-4-E2B-it` en `llama.cpp` upstream.
- Propuesta de hasta 4 tokens por ronda (`n=4`, `p=0`) con verificación en un solo paso del objetivo.
- Compatibilidad con decodificación greedy y con muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64` en las pruebas).
- Funcionamiento en modo de usuario único con KV cache cuantizada `q8_0`.
- Integración mediante los tags `gguf`, `speculative-decoding`, `mtp` y `llama.cpp`.
- No dispone de capacidades generativas propias: no es un modelo de chat, razonamiento, código ni visión por sí mismo; hereda el comportamiento del objetivo al que acompaña.
- Soporte multilingüe: solo inglés declarado.

## Casos de uso

- Servicio de chat interactivo de baja latencia: el drafter eleva el throughput de usuario único de 287,38 a 513,62 tok/s en una RTX 4090, lo que reduce de forma directa el tiempo hasta el primer token percibido en conversaciones multi-turno con `-c 4096`.
- Generación de código asistida en IDE: en el conjunto HumanEval de 20 prompts alcanza 577,90 tok/s frente a 285,50 tok/s sin especulación (2,024x), con longitud de aceptación viva de 3,325, adecuado para autocompletado de código en edición continua.
- Resolución de problemas matemáticos paso a paso: en GSM8K (20 prompts) reporta 625,49 tok/s frente a 286,81 tok/s del objetivo plano (2,181x) y aceptación viva de 3,618, el mejor caso medido.
- Despliegue en GPU de consumo para prototipado: el archivo de 73,7 MB y un pico de VRAM de 2.110 MiB en las pruebas permiten ejecutar el par objetivo+drafter en una única RTX 4090 sin infraestructura adicional.
- Evaluación y benchmarking de técnicas de especulación: al publicar comparativas pareadas con `ngram-mod`, asistentes QAT de terceros y DSpark, sirve como referencia reproducible para medir aceptación y divergencias greedy.
- Pipelines de generación por lotes con presupuesto de latencia ajustado: el uso de `draft-mtp` con `n=4` y `p=0` permite configurar el equilibrio entre velocidad y coste de verificación según el hardware disponible.
- Integración en servidores compatibles con endpoints: el tag `endpoints_compatible` facilita exponer el par a través de servidores de inferencia que ya soportan GGUF.

## Benchmarks y rendimiento

Benchmark pareado en cuatro bloques simétricos sobre 80 prompts deterministas de `google/IFEval` (excluidos de todo entrenamiento), usuario único, decodificación greedy, `-c 4096`, KV cache `q8_0`, en una RTX 4090 con `llama.cpp` upstream. Dos ejecuciones en frío del objetivo plano muestran una dispersión A/A del 0,10 % y 0 diferencias en la traza.

| Modelo | Repositorio / tipo | tok/s ponderado | vs plano [IC 95%] | vs público más rápido [IC 95%] | Aceptación viva | ms/ronda | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones) | `unsloth/gemma-4-E2B-it-GGUF` | 287,38 | base | — | — | — | 2024 |
| `ngram-mod` | `ggml-org/llama.cpp` | 285,79 | 0,994x | — | 1,009 | 3,529 | 2046 |
| xbill9 QAT-Exact Q4_0 (n=3) | `xbill9/gemma-4-E2B-it-qat-assistant-q4_0-exact-gguf` | 458,43 | 1,595x | base | 2,366 | 5,162 | 2096 |
| xbill9 QAT-Exact Q4_0 (n=4) | `xbill9/gemma-4-E2B-it-qat-assistant-q4_0-exact-gguf` | 454,81 | 1,583x | — | 2,554 | 5,616 | 2096 |
| Unsloth MTP Q8_0 (n=3) | `unsloth/gemma-4-E2B-it-GGUF` | 446,63 | 1,554x | — | 2,376 | 5,321 | 2134 |
| AtomicChat MTP Q4_K_S (n=3) | `AtomicChat/gemma-4-E2B-it-assistant-GGUF` | 439,05 | 1,528x | — | 2,300 | 5,239 | 2112 |
| rasyosef DSpark Q8_0 (n=2) | `rasyosef/gemma-4-E2B-it-dspark-GGUF` | 310,39 | 1,080x | — | 1,473 | 4,746 | 3414 |
| Ronda previa F16 + cabeza Q4_0 congelada (n=4) | `draft-mtp` | 500,31 | 1,741x | 1,0914x | 2,820 | 5,637 | 2110 |
| **v1 Fresh-13K F16 + cabeza Q4_0 congelada (n=4)** | `draft-mtp` | **513,62** | **1,787x [1,752; 1,824]** | **1,1204x [1,1045; 1,1370]** | **2,899** | **5,645** | **2110** |
| Fresh-13K + continuación ordinaria | `draft-mtp` | 512,57 | 1,784x | 1,1181x | 2,893 | 5,645 | 2110 |
| Fresh-13K + continuación de ruta dura | `draft-mtp` | 511,82 | 1,781x | 1,1165x | 2,891 | 5,649 | 2110 |

Evaluaciones adicionales en la misma ejecución pareada (muestreo no greedy con `T=1.0`, `top_p=0.95`, `top_k=64` sobre 16 prompts):

| Conjunto | Plano (tok/s) | Público más rápido (tok/s) | Drafter v1 (tok/s) | vs plano | vs público más rápido [IC 95%] | Aceptación viva v1 |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval, código (20 prompts) | 285,50 | 520,57 | 577,90 | 2,024x | 1,1101x [1,0815; 1,1420] | 3,325 |
| GSM8K, matemáticas (20 prompts) | 286,81 | 548,80 | 625,49 | 2,181x | 1,1397x [1,1158; 1,1640] | 3,618 |
| Muestreo no greedy (16 prompts) | 285,93 | 450,14 | 480,16 | 1,679x | 1,0667x [1,0311; 1,1002] | 2,727 |

Divergencias greedy de gran margen específicas del draft: 0. Diferencias sin clasificar: 0.

## Requisitos de hardware

- VRAM pico medida en el benchmark: 2.110 MiB para el par objetivo Q4_K_M + drafter v1 con KV cache `q8_0` y `-c 4096`. El objetivo plano consume 2.024 MiB; el drafter añade unos 86 MiB.
- Tamaño del drafter: 73,7 MB en disco (repositorio de 0,1 GB).
- GPU recomendada según los datos publicados: NVIDIA RTX 4090, única plataforma medida. No hay mediciones publicadas para A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: sí, con las cifras reportadas para RTX 4090; no se han publicado mediciones en tarjetas de gama inferior.
- Opciones de despliegue: `llama.cpp` upstream con `draft-mtp` (`n=3` o `n=4`, `p=0`), KV cache `q8_0`. El tag `endpoints_compatible` indica compatibilidad con servidores de endpoints. No se mencionan vLLM, Ollama ni TGI.
- Throughput medido: 513,62 tok/s en IFEval (80 prompts, greedy), 577,90 tok/s en HumanEval y 625,49 tok/s en GSM8K, con 5,645 ms por ronda en el caso IFEval.
- Latencia: no se publican cifras de latencia por token ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Alternativa | Tipo | Tok/s (IFEval, 80 prompts) | Aceptación viva | VRAM pico (MiB) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF` | MTP GGUF, cuerpo F16 + cabeza Q4_0 congelada | 513,62 | 2,899 | 2110 | Apache-2.0 | Hugging Face, 97 descargas |
| `xbill9/gemma-4-E2B-it-qat-assistant-q4_0-exact-gguf` | Asistente QAT Q4_0 exacto | 458,43 (n=3) / 454,81 (n=4) | 2,366 / 2,554 | 2096 | no disponible | Hugging Face |
| `unsloth/gemma-4-E2B-it-GGUF` (MTP Q8_0) | Asistente MTP Q8_0 | 446,63 (n=3) / 438,96 (n=4) | 2,376 / 2,564 | 2134 | no disponible | Hugging Face |
| `AtomicChat/gemma-4-E2B-it-assistant-GGUF` | Asistente MTP Q4_K_S | 439,05 (n=3) | 2,300 | 2112 | no disponible | Hugging Face |
| `rasyosef/gemma-4-E2B-it-dspark-GGUF` | DSpark Q8_0 | 310,39 (n=2) | 1,473 | 3414 | no disponible | Hugging Face |
| `ngram-mod` (`ggml-org/llama.cpp`) | Especulación por n-gramas | 285,79 | 1,009 | 2046 | MIT (llama.cpp) | Integrado en llama.cpp |

La ventaja del drafter v1 sobre el público más rápido es de 1,1204x [1,1045; 1,1370] en IFEval, 1,1101x en HumanEval y 1,1397x en GSM8K. Frente a `ngram-mod` la mejora es de 1,797x en términos absolutos de tok/s.

## Limitaciones y advertencias

- Solo se ha evaluado en una RTX 4090 con `llama.cpp` upstream; el rendimiento en otras GPU, en CPU o en otros motores de inferencia no está medido.
- El modelo está declarado únicamente en inglés; no hay datos de comportamiento en castellano ni en otros idiomas.
- El repositorio tiene 97 descargas y 0 likes: es una publicación reciente (creada el 17 de diciembre de 2026) sin validación independiente de terceros.
- Las cifras de rendimiento proceden del propio autor; no se han reproducido de forma externa.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Al ser un drafter, no es utilizable de forma autónoma: requiere el modelo objetivo `google/gemma-4-E2B-it` y su asistente, con las licencias y condiciones de uso de esos modelos.
- La decodificación especulativa puede introducir divergencias greedy respecto al objetivo; el autor reporta 0 divergencias de gran margen específicas del draft, pero la verificación depende de la implementación de `llama.cpp`.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento con contextos superiores a 4096 tokens.
- La licencia Apache-2.0 del drafter no exime de cumplir los términos del modelo base de Google.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo asistente base: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Objetivo GGUF usado en el benchmark: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Competidor público más rápido: https://huggingface.co/xbill9/gemma-4-E2B-it-qat-assistant-q4_0-exact-gguf
- Asistente MTP Q4_K_S: https://huggingface.co/AtomicChat/gemma-4-E2B-it-assistant-GGUF
- Drafter DSpark: https://huggingface.co/rasyosef/gemma-4-E2B-it-dspark-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Conjunto de evaluación IFEval: https://huggingface.co/google/IFEval
