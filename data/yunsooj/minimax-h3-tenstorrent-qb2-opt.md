# yunsooJ/minimax-h3-tenstorrent-qb2-opt

## Resumen

MiniMax-H3 Tenstorrent QB2 Opt es un paquete de parches de optimizacion, configuraciones ajustadas y scripts de despliegue para ejecutar el modelo de generacion de video MiniMax-H3 sobre hardware Tenstorrent Blackhole. No redistribuye pesos: se construye sobre la imagen oficial de runtime `tt-model/minimax-h3` y descarga los pesos de `MiniMaxAI/MiniMax-H3` y `lightx2v/Minimax-h3-Turbo`. Lo desarrolla el usuario yunsooJ y esta pensado para el chasis Tenstorrent QuietBox 2, que integra 4 ASIC Blackhole P300c con 128 GB de GDDR6 en una malla 1x4 (TP=4 / SP=1).

El objetivo del repositorio es reducir la latencia de extremo a extremo y ampliar la duracion maxima de video sin agotar la memoria DRAM por chip. Segun la model card, en una generacion t2va de 5,2 s a 1344x768 el tiempo en caliente baja de 76,9-77,7 s a 48,89 s (un 37 % menos) y el arranque hasta estado listo pasa de 160 s a 101,3 s. Ademas anade la capacidad omni-reference (`ref2va`) con hasta 9 imagenes, 3 videos y 3 audios de referencia.

Es relevante ahora porque demuestra que un modelo de difusion de video de gran tamano puede servirse en aceleradores no-GPU con cotas de memoria ajustadas, encadenado de segmentos y audio estéreo, algo poco documentado en el ecosistema. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) MiniMax-H3 con text encoder Qwen3-VL-32B y VAE de video de 36 capas; runtime tt-metal / tt-dit |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (generacion de video; duracion maxima verificada de 30,79 s / 739 fotogramas en `ref2va` encadenado) |
| Tipos de cuantizacion | BFP8 (DiT y Qwen3-VL), `bf8mix` para VAE, `LoFi` en matmuls lineales del DiT, BF16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos oficiales descargados de los repos base (no se redistribuyen); cache convertida propia de 75,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente MiniMax-H3 es un generador de video texto-a-video e imagen-a-video basado en difusion (DiT) con un text encoder Qwen3-VL-32B y un VAE de video de 36 capas tipo ViT. Este repositorio no entrena nada: aplica parches de overlay sobre el runtime oficial de Tenstorrent (`tt-model/minimax-h3:4d497bde402a`) y ajusta precisiones y reparto de memoria. Las optimizaciones clave incluyen DiT en BFP8 con LoRA Turbo fusionado en host (312 tensores), co-residencia de los cuatro modelos (DiT, Qwen, VAE y audio) en la malla 1x4, eviccion inteligente del VAE, mux rapido en una pasada y limpieza del cache ping-pong CCL para evitar fugas de DRAM entre segmentos.

El paquete tambien incorpora un barrido de matmuls `11x10`, limites dinamicos y ajustados de arena DRAM (que reducen el preambulo de 7,9 s a 0,1 s) y un VAE `bf8mix` con `HiFi2 no-fp32acc`. La model card documenta resultados negativos: `activation_dtype=bfloat8_b` resulta 0,56 s mas lento en la malla 1x4 y `trace_denoise=True` provoca OOM de DRAM de unos 0,5 GB por chip. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque no se reentrena el modelo.

## Capacidades

- Generacion de video texto-a-video (`t2va`) a 1344x768 con audio.
- Generacion imagen-a-video (`fl2va`), incluida interpolacion entre primer y ultimo fotograma.
- Omni-reference (`ref2va`) con hasta 9 imagenes, 3 videos y 3 audios de referencia, con fallback de audio estéreo en la malla 1x4.
- Encadenado multi-segmento de video: hasta 370 fotogramas (15,4 s) en I2V encadenado y hasta 739 fotogramas (30,79 s) en `ref2va` encadenado sin OOM.
- Generacion single-shot extendida de hasta 243 fotogramas (10,14 s) a 768p.
- Relay de ultimo fotograma sin comprimir y crossfade de audio de igual potencia de 41,7 ms entre segmentos.
- Codificacion de texto en dispositivo con Qwen3-VL-32B en BFP8.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipado de video generativo en aceleradores Tenstorrent: el paquete permite levantar un pipeline completo de t2v con un solo `Dockerfile.opt` y scripts de systemd, adecuado para equipos que evaluan Blackhole frente a GPU.
- Generacion de clips publicitarios de 5 a 10 s: la configuracion Arm I produce un clip de 5,2 s en 48,89 s en caliente, un ratio viable para iteracion creativa interactiva.
- Interpolacion de keyframes en postproduccion: `fl2va` con primer y ultimo fotograma a 62,85 s en caliente y PSNR de 34,23 dB permite rellenar transiciones manteniendo fidelidad medible.
- Video con referencias multimodales: `ref2va` acepta imagenes, videos y audio de referencia, util para mantener identidad de personaje o estilo en series de clips.
- Clips largos encadenados: el encadenado de hasta 30,79 s sin OOM sirve para secuencias narrativas cortas o demos de producto.
- Servicio de generacion con arranque rapido: el boot a estado listo de 101,3 s con cache de pesos caliente facilita reinicios frecuentes en entornos de investigacion.
- Evaluacion de tecnicas de cuantizacion en difusion: los resultados comparativos entre BF16, BFP8, `bf8mix` y `LoFi` sirven como referencia para otros equipos que optimicen DiT en hardware no-GPU.

## Benchmarks y rendimiento

Datos de la model card en Tenstorrent QuietBox 2 (4x Blackhole P300c, 1344x768, 124 fotogramas, 4 pasos Turbo, seed=7):

| Metrica | Oficial `jashansinghTT/minimax-h3-blackhole` | Este repositorio (Arm I) | Mejora |
|---|---|---|---|
| E2E en caliente (`t2va`, 5,2 s) | 76,9-77,7 s | 48,89 s | -37 % (1,58x) |
| E2E en frio | 105,49 s | 48,98 s | -53,6 % (2,15x) |
| E2E en caliente (`fl2va` I2V) | 81,1 s | ~57,5 s por segmento | -29 % (1,41x) |
| Arranque a listo | 160 s | 101,3 s | -36,7 % |
| Cache de pesos convertida | 115 GB | 75,7 GB | -34,2 % |
| PSNR primer fotograma (`fl2va`) | 34,0 dB | 34,23 dB (VAE `bf8mix`: 41,24 dB) | Igual o mejor |
| Duracion maxima | 124 fotogramas (5,2 s) | 243 fotogramas single-shot; 739 encadenado | Hasta 5,9x |

Progresion de optimizacion (5,2 s, 1344x768, 124 fotogramas, 4 pasos):

| Arm | Configuracion | Arranque | Frio | Caliente | Denoise | VAE video |
|---|---|---:|---:|---:|---:|---:|
| A | Baseline BF16 | 578,0 s | 105,49 s | 74,57 s | 40,29 s | 10,88 s |
| B | BFP8 + LoRA Turbo fusionado | 289,1 s | 68,94 s | 66,67 s | 38,70 s | 10,89 s |
| C | + co-residencia + text encoder en host | 99,3 s | 52,05 s | 52,11 s | 38,68 s | 10,88 s |
| E | + VAE `bf8mix` | ~100 s | 52,10 s | 52,04 s | 38,68 s | 8,72 s |
| F | Single-shot 10,14 s (243 fotogramas) | ~100 s | 232,91 s | 138,39 s | 118,2 s | 17,8 s |
| I | + LoFi + barrido matmul + Qwen BFP8 + eviccion VAE + mux rapido | 101,3 s | 48,98 s | 48,89 s | 36,70 s | 8,72 s |

Flujos extendidos verificados: I2V encadenado de 15,4 s (370 fotogramas) en 172,62 s (antes 257,94 s, -33,1 %); interpolacion primer/ultimo keyframe en 62,85 s; `ref2va` con imagen y audio en 58,88 s; `ref2va` encadenado con video de referencia de 10,29 s en 359,0 s. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de generacion de video.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 2x Blackhole P300c (4 ASIC Blackhole en total), 128 GB de GDDR6, malla 1x4 con TP=4 / SP=1.
- Memoria por chip: la model card menciona 31,83 GiB por chip como limite practico; `trace_denoise=True` agota la DRAM por unos 0,5 GB.
- Cache de pesos convertida: 75,7 GB (DiT 46 GB, Qwen 26 GB, VAE 3,2 GB, audio 0,5 GB).
- No se documenta ejecucion en GPU consumer (RTX 4090) ni en A100/H100; el paquete es especifico de tt-metal y tt-dit.
- Despliegue: imagen Docker `Dockerfile.opt` de una sola orden sobre `tt-model/minimax-h3:4d497bde402a`, mas scripts de lanzamiento y systemd.
- Latencia observada: 48,89 s en caliente para 5,2 s de video a 1344x768 con 4 pasos; 138,39 s para 10,14 s single-shot; 359,0 s para 10,29 s en `ref2va` encadenado.
- Throughput: no disponible de forma agregada; se infiere de los tiempos E2E por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento (1344x768, 5,2 s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Arm I) | no disponible | Hasta 739 fotogramas encadenado | 48,89 s en caliente | Apache 2.0 | Paquete de parches para QuietBox 2 |
| `jashansinghTT/minimax-h3-blackhole` (oficial) | no disponible | 124 fotogramas single-shot | 76,9-77,7 s en caliente | no disponible en la informacion | Runtime oficial Tenstorrent |
| `MiniMaxAI/MiniMax-H3` (base) | no disponible | no disponible | no disponible | Apache 2.0 (segun metadatos) | Pesos oficiales en Hugging Face |
| `lightx2v/Minimax-h3-Turbo` | no disponible | no disponible | no disponible | no disponible en la informacion | Pesos Turbo en Hugging Face |

La comparativa se limita al ecosistema MiniMax-H3 y Tenstorrent; no se dispone de datos de modelos de video comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de descargar `MiniMaxAI/MiniMax-H3` y `lightx2v/Minimax-h3-Turbo` y de la imagen oficial de Tenstorrent, por lo que la reproducibilidad depende de esas fuentes.
- Requiere hardware Tenstorrent Blackhole P300c; no hay soporte documentado para GPU NVIDIA, AMD ni consumer.
- Las cifras de rendimiento provienen del autor y de una unica configuracion de seed y resolucion; no hay validacion independiente.
- La cuantizacion BFP8 y `LoFi` puede degradar la fidelidad en atencion (PCC 0,79-0,93 en SDPA `LoFi`), por lo que solo se aplica a matmuls lineales.
- `trace_denoise=True` provoca OOM de DRAM en la configuracion 1x4; no es una opcion estable.
- Riesgo de alucinacion visual y de artefactos propios de la difusion de video, no cuantificado en la model card.
- Sesgos e idiomas soportados no documentados.
- La licencia Apache 2.0 se declara en los metadatos, pero debe verificarse en los repos base antes de uso comercial.
- El modelo esta marcado como `base_model:finetune` sobre MiniMax-H3; conviene revisar los terminos del modelo original.
- La fecha de creacion (2026-12-03) y el estado del ecosistema tt-metal implican que las instrucciones pueden quedar obsoletas con rapidez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/minimax-h3-tenstorrent-qb2-opt
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Runtime oficial comparado: https://huggingface.co/jashansinghTT/minimax-h3-blackhole
- Imagen de runtime Tenstorrent: `tt-model/minimax-h3:4d497bde402a` (no se proporciona URL directa)
- No se han encontrado en la informacion proporcionada papers, blogs, repos de codigo ni demos adicionales.
