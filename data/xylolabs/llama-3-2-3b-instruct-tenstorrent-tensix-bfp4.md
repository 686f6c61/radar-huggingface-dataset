# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una version cuantizada de meta-llama/Llama-3.2-3B-Instruct publicada por Xylolabs, empaquetada especificamente para el hardware Tensix de Tenstorrent (Blackhole, plataforma TT-QuietBox 2). Introduce pesos en formato block floating point `bfloat4_b` (y opcionalmente `bfloat8_b`) en las capas de atencion y MLP, manteniendo el resto en BF16, con el objetivo de ejecutar el modelo en aceleradores de Tenstorrent con `ttnn` (tt-metal) mediante el runner `tensix-runner`.

La relevancia practica de esta publicacion es doble: por un lado, demuestra que un modelo de 3B instruido puede correr con BFP4/BFP8 en Blackhole con perdidas de calidad medibles y muy pequenas (KL medio de 0.0442 para bfp4-packed frente al modelo original en Transformers, y 0.0008 para bfp8-packed); por otro, ofrece cifras reales de rendimiento y eficiencia energetica (hasta 11.668 tok/s en prefill y ~221 tok/s en decode estable con dos chips, con 0,58 J/token). Es, por tanto, una referencia para quienes quieran hacer inferencia de Llama 3.2 3B en silicio no NVIDIA con cuantizacion agresiva.

El repositorio contiene dos carpetas empaquetadas (`bfp4-packed/` y `bfp8-packed/`) con tamanos de 2,383 GB y 3,792 GB respectivamente, y la licencia es la Llama 3.2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con cuantizacion block floating point en hardware Tensix |
| Parametros totales | 3B (modelo base); los pesos empaquetados bfp4/bpf8 reducen el almacenamiento a 2,383 GB / 3,792 GB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B: no indicada en la ficha) |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed, atencion + MLP) y `bfloat8_b` (bfp8-packed, atencion + MLP); resto de capas en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) segun la metadata del modelo |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors empaquetados en formato block floating point (requiere `tensix_bfp.packed unpack` para descomprimir a BF16); carpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GTPQ, segun el repositorio `XylolabsInc/tensix-bfp-gptq`) de Llama-3.2-3B-Instruct, un transformer denso de 3B parametros con arquitectura Llama 3.2 (RoPE, GQA, activacion SwiGLU). No se ha reentrenado el modelo: se toman los pesos originales de Meta y se transforman las matrices de atencion y MLP a un formato block floating point propietario compatible con las unidades Tensix de Tenstorrent.

La innovacion clave es el formato `bfloat4_b` / `bfloat8_b` empaquetado para Tensix, que permite almacenar pesos en bloques con un exponente compartido y mantisas de 4 u 8 bits. Segun la model card, las capas 0, 14 y 27 alcanzan un PCC >= 0,999962, y la decodificacion greedy coincide con Transformers en 31/32 casos (mas un empate) para bfp4-packed con 1 y 2 chips, y en 32/32 para bfp4-packed con 4 chips y para bfp8-packed con 1, 2 y 4 chips. La perdida de calidad se mide como KL medio: 0,0442 para bfp4-packed y 0,0008 para bfp8-packed.

## Capacidades

- Generacion de texto en ingles y coreano, heredadas del modelo base Llama 3.2 3B Instruct.
- Instrucciones seguidas en formato chat (modelo Instruct).
- Razonamiento basico de nivel 3B, generacion de codigo y matematicas elementales, segun lo heredado de Llama 3.2 3B Instruct (no se documentan benchmarks especificos en la model card).
- No se menciona explicitly soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.
- Ejecucion exclusiva en hardware Tensix de Tenstorrent (Blackhole p300c / TT-QuietBox 2), bajo `ttnn` 0.83.0 y `tensix-runner` v0.2.0 o superior.
- Decodificacion greedy reproducible con Transformers (verificado).

## Casos de uso

- Inferencia en edge con silicio Tenstorrent: despliegue de un asistente de texto en TT-QuietBox 2 (1, 2 o 4 chips Blackhole p300c) usando el formato bfp4-packed de 2,383 GB, aprovechando su bajo consumo (77,5 W a 1 chip) y el rendimiento medido de ~157 tok/s en decode estable.
- Prototipos de cuantizacion BFP4/BFP8 en produccion: evaluar la perdida de calidad de un LLM de 3B en formato block floating point (KL 0,0442 / 0,0008) antes de decidir si migrar otras cargas a Tensix.
- Servicio de generacion de texto con presupuesto energetico ajustado: a 0,493 J/token (bfp4, 1 chip) el modelo es adecuado para entornos con limites estrictos de energia, siempre que el throughput de ~155 tok/s sea suficiente.
- Chat de dominio general en ingles/coreano: el modelo mantiene la capacidad Instruct de Llama 3.2 3B, util para asistentes conversacionales ligeros con cuantizacion controlada.
- Investigacion en tecnicas de compresion para hardware de IA: el modelo sirve como caso de estudio reproducible (con `tensix-bfp-gptq`) para medir PCC y KL de BFP frente a BF16 en capas especificas.
- Evaluacion comparativa de decodificacion especulativa / trazada: el repositorio reporta metricas con `traced decode` y MTP off sobre distintos numeros de chips, util como baseline para medir mejoras de kernel en `ttnn`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible. La model card si reporta metricas de calidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole p300c (180 W TDP, stock clocks, batch 1, traced decode, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Consumo (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| `bfp8-packed/` | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| `bfp8-packed/` | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

Calidad: KL medio de 0,0442 (bfp4-packed) y 0,0008 (bfp8-packed) respecto a Transformers; capas 0, 14 y 27 con PCC >= 0,999962; coincidencia greedy con Transformers en 31/32+1 empate (bfp4 1c/2c) y 32/32 (bfp4 4c; bfp8 1c/2c/4c).

## Requisitos de hardware

- VRAM/RAM: no aplica en el sentido convencional; el modelo se ejecuta sobre aceleradores Tenstorrent Tensix (Blackhole p300c), no sobre GPU NVIDIA/AMD. El almacenamiento empaquetado es de 2,383 GB (bfp4) o 3,792 GB (bfp8); se descomprime a BF16 con `tensix_bfp.packed unpack` antes de cargar.
- GPU recomendadas: ninguna GPU convencional es compatible; se requiere hardware Tenstorrent Tensix (Blackhole / TT-QuietBox 2, 1, 2 o 4 chips). No cabe en GPU de consumo (RTX 4090, etc.) porque el formato empaquetado es propietario y requiere `tensix-runner` + `ttnn`.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior sobre `ttnn` 0.83.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ver tabla de benchmarks (hasta 11.668 tok/s pp512 y 221,31 tok/s decode estable con 2 chips en bfp4-packed).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 | 3B (BFP4/BFP8) | No disponible en esta ficha | Hasta 11.668 tok/s pp512, 221 tok/s decode (2 chips Blackhole, bfp4) | Llama 3.2 Community | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3B | Referencia Llama 3.2 | Baseline usado para medir KL y coincidencia greedy | Llama 3.2 Community | Hugging Face (Meta) |
| Otras cuantizaciones de Llama 3.2 3B (GGUF, AWQ, etc.) | 3B | Depende de la cuantizacion | No comparable: orientadas a GPU/CPU, no a Tensix | Llama 3.2 Community (segun derivado) | Hugging Face, Ollama, etc. |

No se dispone de comparativas directas con otras implementaciones BFP4 en Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: bfp4-packed introduce una KL media de 0,0442 frente al modelo original, con algun caso de divergencia greedy (1/32 con 1 o 2 chips). No es equivalente a BF16 para tareas sensibles a precision.
- Requiere descomprimir los pesos empaquetados a BF16 (`tensix_bfp.packed unpack`) antes de ejecutar; no se puede cargar directamente con `transformers` sin herramientas del autor.
- Dependencia fuerte del ecosistema Tenstorrent: `ttnn` 0.83.0, `tensix-runner` v0.2.0+ y Blackhole p300c; no es portable a GPU sin recompilar.
- Idiomas: solo ingles y coreano declarados; el comportamiento en castellano u otros idiomas no esta verificado.
- Licencia Llama 3.2 Community: uso comercial sujeto a los terminos de la licencia y a la Acceptable Use Policy de Meta; derivaciones deben mantener avisos de licencia y NOTICE.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; no asumirlas sin validacion.
- Al ser una cuantizacion del modelo base, hereda los sesgos y riesgos de alucinacion de Llama 3.2 3B Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runner: https://github.com/XylolabsInc/tensix-runner
- Toolkit de cuantizacion BFP/GTPQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
