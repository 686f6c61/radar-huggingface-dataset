# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix (en concreto las tarjetas Blackhole). No es un modelo nuevo: es un reempaquetado especifico de hardware que traduce los pesos del modelo base a formatos de bloque bfloat8_b (bfp8) y bfloat4_b (bfp4) compatibles con los kernels de Tenstorrent, con el objetivo de permitir inferencia local sin depender de GPUs de NVIDIA.

El modelo base es un hibrido Mamba-2 y transformer de mezcla de expertos (MoE) de 30B parametros totales con 3B activos, con 52 capas: 23 bloques Mamba-2, 23 capas MoE de 128 expertos y 6 capas de atencion GQA. Esta ficha cubre exclusivamente el paquete Tensix, cuya relevancia ahora radica en que demuestra la viabilidad de servir un modelo MoE hibrido de 30B en un unico chip de 32 GB GDDR6 (bfp4) o en configuraciones de 2 a 4 chips (bfp8) con cuantizacion GPTQ.

El repositorio ocupa 51,3 GB e incluye dos carpetas de pesos empaquetados: `bfp8-packed/` (34,24 GB) y `bfp4-packed/` (19,55 GB). La ejecucion requiere las herramientas `tensix-runner` y `tensix-kernels`, ambas en version 0.2.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 + MoE (52 capas: 23 Mamba-2, 23 MoE de 128 expertos, 6 GQA) |
| Parametros totales | 30B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (segun nombre del modelo; no disponible en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ a bfloat8_b (bfp8) y bfloat4_b (bfp4); lm_head, embeddings y normas en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | OpenMDW-1.1 (pesos y arquitectura upstream); layout empaquetado Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc. |
| Formato de pesos | SAFETENSORS empaquetado para Tenstorrent Tensix (carpetas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base, segun la model card, es un hibrido `nemotron_h` que combina 23 bloques Mamba-2 (modelo de espacio de estados con atencion lineal), 23 capas MoE con 128 expertos enrutados y 6 capas de atencion con Grouped Query Attention (GQA), sumando 52 capas en total. El commit upstream referenciado es `69f8b672dd15`. No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica de esta publicacion es el empaquetado para Tensix: se aplica GPTQ sobre las proyecciones del modelo base para obtener pesos en formato de bloque bfloat8_b y bfloat4_b, que son los formatos nativos de los nucleos Tensix de Tenstorrent. La variante `bfp4-packed/` usa `bfloat4_b` en los expertos enrutados de la MoE (con busqueda de exponente adicional) y `bfloat8_b` en capas densas y expertos compartidos; `bfp8-packed/` usa `bfloat8_b` en todas las proyecciones. Se acompaña de los kernels `tensix-kernels` (v0.2.0+) y el runtime `tensix-runner` (v0.2.0+), con soporte de trazas y decodificacion trazada (sin MTP).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento en modo "normal" y modo "thinking" (la model card reporta verificacion de respuestas en ambos modos: 27/33 normal y 7/7 thinking para bfp8; 28/33 normal y 7/7 thinking para bfp4).
- Ejecucion sobre hardware Tenstorrent Blackhole con paralelismo tensorial (TP2 y TP4) y en un unico chip (1c).
- Cuantizacion GPTQ especifica para el formato de bloque de Tensix (bfp8/bfp4).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni multilingues explicitas mas alla de la evaluacion en ingles y coreano.

## Casos de uso

- Despliegue de inferencia en hardware no NVIDIA: usar Blackhole p300c (TT-QuietBox 2) con `bfp8-packed/` en TP2 o TP4 para servir un modelo de 30B sin GPUs NVIDIA, con 960-1.005 tok/s en prefill (pp512) y ~140-145 tok/s en generacion (tg128).
- Inferencia en un unico chip de 32 GB GDDR6: emplear `bfp4-packed/` en configuracion de 1 chip, que ocupa 19,55 GB y rinde 795,63 tok/s en pp512 y 107,76-109,15 tok/s en tg128.
- Evaluacion comparativa de calidad de cuantizacion: comparar `bfp8-packed/` (KL medio 0,01299) frente a `bfp4-packed/` (KL medio 0,05907) sobre WikiText-2 en ingles y Wikipedia en coreano, para decidir el compromiso fidelidad/memoria.
- Escenarios sensibles a la eficiencia energetica: `bfp8-packed/` en TP2 consume 128,9 W con 1,555 tok/s sostenidos (0,830 J/token), adecuado para despliegues con restricciones de consumo.
- Prototipado de agentes de codigo: la model card incluye un prompt para agentes de programacion que lanzan `tensix-runner` sobre estos pesos, orientado a flujos de generacion de codigo asistida.
- Servicio de generacion de texto con contexto moderado (d4096): las tasas de generacion se mantienen estables a 4096 tokens de contexto (141,47 tok/s en bfp8 TP2 frente a 139,90 tok/s a d0), lo que permite conversaciones multi-turno sin gran penalizacion.
- Investigacion sobre modelos hibridos Mamba-2/MoE: servir el modelo en Tensix para estudiar comportamiento de atencion lineal y enrutamiento de expertos bajo cuantizacion de bloque.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL frente a BF16; 8.188 tokens de WikiText-2 en ingles y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | EN KL | KO KL | Mean KL | Answer check |
|---|---|---:|---:|---:|---:|---|
| `bfp8-packed/` | Proyecciones `bfloat8_b` (GPTQ); lm_head, embed y normas `bf16` | 34,241 | 0,00975 | 0,01622 | 0,01299 | 27/33 normal, 7/7 thinking |
| `bfp4-packed/` | Expertos enrutados `bfloat4_b` (GPTQ + busqueda de exponente); densos y compartidos `bfloat8_b`; head `bf16` | 19,554 | 0,05596 | 0,06219 | 0,05907 | 28/33 normal, 7/7 thinking |

Rendimiento en Blackhole (p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificacion trazada sin MTP, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Sostenido tg (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 2 (TP2) | 960,39 | 139,90 | 141,47 | 155,35 | 128,9 | 0,830 |
| `bfp8-packed/` | 4 (TP4) | 1.004,92 | 145,18 | 142,17 | - | - | - |
| `bfp4-packed/` | 1 (1c) | 795,63 | 109,15 | 107,76 | - | - | - |
| `bfp4-packed/` | 2 (TP2) | 967,07 | 153,52 | 150,68 | - | - | - |
| `bfp4-packed/` | 4 (TP4) | 1.026,60 | 157,67 | 154,32 | - | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- `bfp8-packed/`: 34,241 GB de pesos; requiere configuracion de 2 o 4 chips Blackhole (TP2/TP4).
- `bfp4-packed/`: 19,554 GB de pesos; cabe en un unico chip Blackhole con 32 GB GDDR6, o escalar a TP2/TP4.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP). No se documenta ejecucion en GPU NVIDIA/AMD ni en CPU.
- Software: `tensix-runner` v0.2.0+, `tensix-kernels` v0.2.0+, `ttnn 0.83.0`; no se indica vLLM, llama.cpp, Ollama ni TGI.
- Descarga via `hf download Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix --include "bfp8-packed/*" --local-dir Cascade-3-Tensix`.
- Latencia y throughput: pp512 de 795,63 a 1.026,60 tok/s; tg128 de 107,76 a 157,67 tok/s segun chips y carpeta; energia de 0,830 J/tok en bfp8 TP2.
- Compatibilidad verificada: `32/32` eager==traced en las 5 configuraciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros / Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix (bfp8/bfp4) | 30B totales, 3B activos; Mamba-2 + MoE; cuantizacion GPTQ Tensix | No disponible | OpenMDW-1.1 (upstream) + copyright layout | Comunidad (Xylolabs), 0 descargas, 0 likes; requiere hardware Tenstorrent |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales, 3B activos; Mamba-2 + MoE en BF16 | No disponible | OpenMDW-1.1 | Modelo base oficial en Hugging Face |
| Alternativas comparables de 30B MoE en GPUs | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos de terceros comparables en la informacion suministrada; solo existe la comparacion interna entre `bfp8-packed/` y `bfp4-packed/` y la referencia al modelo base BF16.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware Tenstorrent Tensix/Blackhole: los pesos no son ejecutables en GPUs NVIDIA/AMD con los runtimes habituales (vLLM, llama.cpp), por lo que la portabilidad es minima.
- `bfp4-packed/` degrada notablemente la fidelidad: Mean KL 0,05907 frente a 0,01299 en bfp8; el answer check normal baja ligeramente (27/33 vs 28/33, este ultimo incluso mejor en bfp4).
- El answer check es de muestras pequenas (33 respuestas normales y 7 en modo thinking), por lo que no constituye una evaluacion robusta de capacidades.
- La evaluacion KL se limita a 8.188 tokens de WikiText-2 y Wikipedia en coreano: no cubre otros dominios ni idiomas.
- No se han publicado en la model card longitudes de contexto maximas, datos de sesgo ni tasas de alucinacion.
- Restricciones de licencia: OpenMDW-1.1 aplica a los pesos y arquitectura upstream; el layout empaquetado y sus metadatos tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc. Verificar terminos para uso comercial de la parte empaquetada.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Aviso de la propia model card: los valores de precision publicados antes del 2026-12-22 se midieron contra una referencia BF16 con un paso de tiempo Mamba minimo de 0,001 que el modelo oficial no usa; las cifras actuales de esta ficha son las corregidas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; tratar con cautela en produccion.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
