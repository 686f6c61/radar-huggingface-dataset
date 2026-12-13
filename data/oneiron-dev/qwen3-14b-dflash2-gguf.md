# oneiron-dev/Qwen3-14B-DFlash2-GGUF

## Resumen

Qwen3-14B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, publicado por oneiron-dev (Oneiron) y diseñado específicamente para acelerar la inferencia de Qwen/Qwen3-14B en llama.cpp upstream. No es un modelo de chat autónomo: es un componente auxiliar de 5 capas que propone tokens candidatos que el modelo objetivo verifica, reduciendo el coste por token generado sin alterar la distribución de salida. Se distribuye en formato GGUF y licencia Apache 2.0.

La relevancia práctica está en el rendimiento medido: sobre una RTX 4090 con llama.cpp upstream, el borrador Q4_K_M eleva el throughput de 89,69 tok/s (objetivo en solitario) a 143,20 tok/s, un 1,597x, con una longitud de aceptación en vivo de 2,62 tokens. El sobrecoste de VRAM es de 1.624 MiB (10.762 MiB totales frente a 9.138 MiB del objetivo solo), con caché KV en q8_0.

Técnicamente emplea el esquema DFlash2 con `block_size=16`, 5 capas y 5 taps objetivo en las posiciones `[1, 10, 19, 28, 37]`. El repositorio contiene cinco variantes cuantizadas (Q8_0, Q4_K_M, Q4_0_D2 y dos VocaTrim d2t), con tamaños entre 1,11 GB y 2,00 GB, pensadas para emparejarse con cualquier GGUF Q4/Q6/Q8 de Qwen3-14B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 speculative draft (5 capas, `block_size=16`, 5 target taps `[1, 10, 19, 28, 37]`) |
| Parámetros totales | 2.210.665.728 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del objetivo Qwen3-14B; benchmarks con contexto de 152K y `-c 4096` en el ejemplo) |
| Tipos de cuantización | Q8_0, Q4_K_M, Q4_0_D2 (selector y conv_proj en F16), VocaTrim d2t-65K Q4_0, VocaTrim d2t-98K Q4_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash2 de 5 capas con `block_size=16` y cinco taps sobre las capas del objetivo en `[1, 10, 19, 28, 37]`. Se inicializó por warm-start desde chutesai/Qwen3-32B-FP8-DFLASH y se adaptó sobre trayectorias on-policy en BF16 completo generadas por Qwen/Qwen3-14B, cubriendo tanto turnos con razonamiento (thinking) como sin él.

El entrenamiento emplea enmascaramiento puro `[MASK]`, alineación estricta de contexto causal, destilación KL dispersa top-64 y un selector de candidatos pairwise de bajo rango con pesos atados. El vocabulario completo es de 151.936 tokens; las variantes VocaTrim (`d2t`) recortan la cabeza del borrador a una tabla de vocabulario reducida, pero el objetivo sigue verificando cada paso sobre los 151.936 tokens, por lo que la salida permanece exacta y los tokens raros fuera de la tabla recaen en la verificación del objetivo.

## Capacidades

- Aceleración de decodificación especulativa sobre Qwen3-14B en llama.cpp upstream, sin parches del motor ni cambios en el cliente.
- Propuesta de tokens compatible con decodificación greedy y con muestreo no greedy (modo probabilístico).
- Funcionamiento tanto en turnos con etiquetas think como sin ellas, al haberse entrenado sobre ambas modalidades del objetivo.
- Integración mediante `-md` y `--spec-type draft-dflash2`, con control de anchura vía `--spec-draft-n-max`.
- No genera respuestas de forma autónoma: no es un modelo de chat, no soporta tool calling propio ni razonamiento independiente; hereda las capacidades del objetivo Qwen3-14B que verifica.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Servicio de chat de baja concurrencia: con `-np 1` y una RTX 4090, el borrador Q4_K_M lleva el objetivo de 89,69 a 143,20 tok/s, adecuado para asistentes interactivos donde la latencia por token es crítica.
- Generación de código en pipelines locales: la categoría coding alcanza 158,55 tok/s (1,774x) con longitud de aceptación de 2,73, útil para autocompletado y generación de parches en estaciones de trabajo con GPU consumer.
- Razonamiento matemático y STEM: las categorías math (198,39 tok/s, 2,225x) y stem (148,18 tok/s, 1,643x) son las que más se benefician, por lo que encaja en herramientas de resolución de problemas paso a paso.
- Extracción de información estructurada: la categoría extraction rinde 151,55 tok/s (1,706x) con aceptación de 3,00, apropiada para parseo de documentos y normalización de datos por lotes pequeños.
- Escritura y roleplay: aunque el beneficio es menor (119,68 tok/s en writing, 113,01 en roleplay), sigue aportando entre 1,26x y 1,35x, suficiente para generación de prosa interactiva en local.
- Despliegue con muestreo no greedy: con `T=0.6`, `top_p=0.95`, `top_k=20` y `--spec-draft-sampling probabilistic` se obtiene 126,72 tok/s (1,383x), útil en aplicaciones que requieren diversidad de salida.
- Ahorro en contextos muy largos: si la caché KV domina la VRAM, se puede omitir `-md` y recuperar los 1.624 MiB del borrador sin cambiar el resto del stack.

## Benchmarks y rendimiento

Medido en `question.jsonl` (80 prompts MT-Bench en 8 categorías balanceadas, decodificación greedy, un solo usuario, caché KV q8_0, RTX 4090, llama.cpp upstream). Anchura de borrador `--spec-draft-n-max 15`. Orden simétrico A/B/B/A con dos líneas base en frío (dispersión A/A del 1,03%).

| Brazo | tok/s ponderado | vs Plain (IC bootstrap) | vs `ngram-mod` | Long. aceptación en vivo | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 89,69 | baseline | — | — | 9138 |
| `ngram-mod` | 88,11 | 0,982x | baseline | — | — |
| DFlash2 Q8_0 (152K completo) | 129,28 | 1,442x [1,378; 1,514] | 1,467x | 2,63 | 11610 |
| DFlash2 Q4_K_M (152K completo) | 143,20 | 1,597x [1,527; 1,674] | 1,625x | 2,62 | 10762 |
| DFlash2 Q4_0_D2 (152K completo) | 137,43 | 1,532x [1,459; 1,615] | 1,560x | 2,60 | 10918 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 136,97 | 1,527x [1,462; 1,598] | 1,555x | 2,36 | 11236 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 133,97 | 1,494x [1,429; 1,564] | 1,520x | 2,39 | 11376 |

Desglose por categoría para DFlash2 Q4_K_M (152K completo):

| Categoría | tok/s ponderado | vs Plain | Long. aceptación en vivo |
|---|---:|---:|---:|
| coding | 158,55 | 1,774x | 2,73 |
| extraction | 151,55 | 1,706x | 3,00 |
| humanities | 128,76 | 1,421x | 2,21 |
| math | 198,39 | 2,225x | 3,79 |
| reasoning | 161,31 | 1,783x | 2,77 |
| roleplay | 113,01 | 1,258x | 2,17 |
| stem | 148,18 | 1,643x | 2,54 |
| writing | 119,68 | 1,345x | 2,37 |

Muestreo no greedy (`T=0.6`, `top_p=0.95`, `top_k=20`, 16 prompts): Plain 91,62 tok/s; borrador greedy 122,02 tok/s (1,332x, aceptación 2,46); borrador probabilístico 126,72 tok/s (1,383x, aceptación 2,54).

## Requisitos de hardware

- VRAM del borrador: 1.624 MiB adicionales sobre el objetivo; pico total de 10.762 MiB con Qwen3-14B-Q4_K_M, borrador Q4_K_M y caché KV q8_0.
- Objetivo en solitario: 9.138 MiB de pico con la misma configuración.
- GPU validadas: RTX 4090 (medición oficial). No se han publicado datos para A100, H100 ni otras consumer.
- Cabe en GPU consumer de 12-16 GB con el objetivo Q4_K_M; en tarjetas de 8-10 GB o con contextos muy largos conviene descartar el borrador.
- Despliegue: llama.cpp upstream con soporte de `--spec-type draft-dflash2`; requiere `llama-server` con `-md`, `-ngl 99`, `-ngld 99`, `-fa on` y `--cache-type-k/v q8_0`.
- Throughput: 143,20 tok/s en greedy con Q4_K_M; 126,72 tok/s con muestreo probabilístico. En batching multi-slot de alta concurrencia, la decodificación batched sin borrador es más rápida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-14B-DFlash2 (Q4_K_M) | Borrador especulativo DFlash2 | 2,21 B | depende del objetivo | 143,20 tok/s (1,597x) | apache-2.0 | GGUF en HF |
| `ngram-mod` (llama.cpp) | Borrador n-gramas | no disponible | no disponible | 88,11 tok/s (0,982x) | no disponible | integrado en llama.cpp |
| Plain target Qwen3-14B | Objetivo sin borrador | 14 B (objetivo) | no disponible | 89,69 tok/s | apache-2.0 | GGUF en HF |
| chutesai/Qwen3-32B-FP8-DFLASH | Borrador DFLASH para Qwen3-32B | no disponible | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- El borrador añade VRAM; en tarjetas pequeñas o con contextos donde la caché KV domina, conviene eliminar `-md` para recuperar los 1.624 MiB.
- Las variantes VocaTrim (`d2t`) solo proponen tokens dentro de su tabla recortada; los tokens raros recaen en verificación del objetivo, lo que reduce la longitud de aceptación (2,36-2,39 frente a 2,62).
- En batching multi-slot de alta concurrencia, la decodificación batched sin borrador es más rápida que con especulación.
- En empates cercanos al argmax, la verificación multi-fila puede alterar decisiones en matmuls cuantizados; el autor verificó los 80 prompts sin divergencias por encima de un margen de logit de 0,50.
- Idioma declarado únicamente inglés; no se garantiza comportamiento en otros idiomas más allá del que herede el objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de llama.cpp upstream con soporte de `--spec-type draft-dflash2`; versiones anteriores no lo cargarán.
- No es un modelo de propósito general: no debe evaluarse como generador autónomo ni compararse en benchmarks de conocimiento.
- Los datos de sesiones de investigación del agente pueden licenciarse por separado según indica el autor; no se especifican términos.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-14B
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Modelo de warm-start: https://huggingface.co/chutesai/Qwen3-32B-FP8-DFLASH
- Sitio del autor: https://oneiron.dev
- llama.cpp (requerido con `--spec-type draft-dflash2`): no disponible en la información proporcionada
