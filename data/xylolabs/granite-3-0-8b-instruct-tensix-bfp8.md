# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8` es una cuantización en formato block floating point (BFP) del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es un derivado cuantizado del Granite 3.0 8B Instruct, orientado a hardware NPU de Tenstorrent en lugar de GPU convencionales.

El repositorio ofrece dos variantes empaquetadas: `bfp8-packed/` (capas de atención y MLP en `bfloat8_b`, resto en BF16, 9,277 GB) y `bfp4-packed/` (atención y MLP en `bfloat4_b`, resto en BF16, 5,292 GB). La variante BFP8 reporta una divergencia KL media de 0,00120 frente al modelo base, mientras que BFP4 sube a 0,06716, lo que marca la diferencia de fidelidad entre ambas.

Su relevancia es acotada pero específica: permite desplegar un modelo instructivo de 8B parámetros con licencia Apache 2.0 sobre TT-QuietBox 2 y chips Blackhole `p300c`, con rendimiento medido de hasta 33,51 tok/s en decodificación y 5.310 tok/s en prefill con 2 chips. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 3.0 8B Instruct); cuantización block floating point sobre capas de atención y MLP |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del repo figura sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed) en atención y MLP; resto de capas en BF16 |
| Idiomas soportados | No disponibles (la evaluación KL cubre inglés y coreano, pero no se declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`), desempacables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.0-8b-instruct`, un transformer decoder-only de la familia Granite 3.0 de IBM. La contribución de Xylolabs no es el entrenamiento, sino la cuantización post-entrenamiento en block floating point con empaquetado específico para Tensix: las capas de atención y MLP se almacenan en `bfloat8_b` o `bfloat4_b`, mientras que el resto permanece en BF16. El pipeline asociado es `tensix-bfp-gptq`, y el empaquetado se deshace con `python -m tensix_bfp.packed unpack`.

La evaluación de fidelidad se hizo con divergencia KL sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. Los resultados son 0,00120 para BFP8 y 0,06716 para BFP4. En Blackhole `p300c` con TP4 se reporta coincidencia de 32/32 pasos greedy frente a FP32 con un PCC mínimo por capa de 0,999976; con 1 chip y TP2 la coincidencia es 32/32 frente a modo eager. No hay datos sobre datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto instructiva, heredada del Granite 3.0 8B Instruct (razonamiento, código, matemáticas y tareas generales de chat).
- Soporte de plantilla de chat (la evaluación KL se realizó también en formato de plantilla de chat).
- Capacidades multilingües no declaradas oficialmente; la evaluación cubre inglés y coreano.
- No se documentan tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Ejecución específica sobre Tenstorrent Tensix mediante `tensix-runner` (versión `2b70968` o posterior).

## Casos de uso

- Despliegue en TT-QuietBox 2: ejecutar el modelo en un sistema de 4 chips Blackhole `p300c` para servir chat instructivo con 33,51 tok/s de decodificación y 5.206,97 tok/s de prefill, aprovechando la eficiencia energética medida (182,5 W, 5,492 J/tok).
- Inferencia en un solo chip Tensix: la variante `bfp8-packed/` corre en 1 chip a 28,62 tok/s en decodificación y 4.314,45 tok/s en prefill con 68,0 W, adecuada para entornos embebidos o prototipos con un único acelerador.
- Evaluación de cuantización BFP: usar `bfp4-packed/` (5,292 GB, KL 0,06716) como referencia para estudiar el impacto de la cuantización de 4 bits en block floating point sobre tareas instructivas.
- Investigación en hardware Tenstorrent: servir como banco de pruebas para el stack `tt-metal`/`ttnn`/`tt-forge` y para medir escalado con tensor paralelo (TP2, TP4 con `FABRIC_1D_RING`).
- Asistentes de texto en inglés y coreano: el modelo base y la evaluación KL cubren ambos idiomas, por lo que es razonable para tareas de generación en esos dos idiomas.
- Integración en pipelines de generación con `transformers`: el repo declara la librería `transformers` y pesos safetensors, lo que permite cargar el modelo tras desempacar a BF16 para pruebas fuera de Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner 2b70968`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Fidelidad de cuantización:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 5,292 | 0,06716 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 9,277 | 0,00120 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencionales.
- Tamaño empaquetado: 5,292 GB (`bfp4-packed/`) y 9,277 GB (`bfp8-packed/`); el repo completo ocupa 13,8 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole `p300c` (TT-QuietBox 2); TP4 usa `FABRIC_1D_RING`.
- No se proporcionan requisitos de VRAM para GPU ni compatibilidad con CUDA, ROCm o Metal.
- Despliegue: `tensix-runner` (versión `2b70968` o posterior) con `ttnn 0.83.0`; desempacado a BF16 mediante `python -m tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (28,62 a 33,51 tok/s en decodificación según número de chips; 4.314 a 5.310 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8` | No disponible | No disponible | BFP8 / BFP4 sobre BF16 | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| `ibm-granite/granite-3.0-8b-instruct` | 8B (según nombre del modelo base) | No disponible | BF16 original | Apache 2.0 | GPU/CPU genéricas |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 8B | No disponible | 4-8 bits enteros | Apache 2.0 | GPU/CPU genéricas |

La comparativa con alternativas cuantizadas del mismo modelo base no está documentada en la información proporcionada; los datos de rendimiento solo existen para hardware Tensix.

## Limitaciones y advertencias

- El modelo está diseñado y medido exclusivamente para NPUs Tenstorrent Tensix; no hay evidencia de funcionamiento en GPU o CPU sin desempacar a BF16.
- La variante `bfp4-packed/` tiene una divergencia KL media de 0,06716, unas 56 veces mayor que BFP8 (0,00120), lo que implica pérdida de fidelidad apreciable.
- No se declara lista oficial de idiomas; la evaluación cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de sesgos o tasas de alucinación.
- El recuento de parámetros del repo figura sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requiere `tensix-runner` `2b70968` o posterior y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- El número de descargas (57) y likes (0) indica un proyecto con adopción muy limitada, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
