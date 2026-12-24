# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una cuantizacion empaquetada del modelo multimodal Qwen/Qwen3.5-9B (9B parametros, pipeline image-text-to-text) realizada por Xylolabs para ejecutarla sobre aceleradores Tenstorrent Tensix (Blackhole, tt-metal/ttnn). El problema que resuelve es la falta de pesos optimizados para el formato de bloque flotante nativo de Tensix (`bfloat4_b` y `bfloat8_b`): el autor publica los pesos ya almacenados como tiles Tensix, listos para cargar con `tensix-runner`.

El repositorio ofrece dos variantes: `bfp4-packed/` (9,374 GB empaquetados, atencion, DeltaNet y MLP en `bfloat4_b`, resto en BF16/FP32, con una divergencia media de KL de 0,03473 frente al modelo original) y `bfp8-packed/` (12,833 GB, KL de 0,00074), ambas medidas sobre 16.312 posiciones en ingles y coreano. Es relevante ahora porque permite ejecutar un modelo de 9B con vision en hardware Tenstorrent con un consumo de 74,3 W por chip en la variante bfp4 de 1 chip, un dato poco comun frente a las alternativas basadas en GPU NVIDIA.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto es una iniciativa comunitaria independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B) con modulos de atencion, DeltaNet y MLP; pesos almacenados como tiles Tensix en bloque flotante |
| Parametros totales | 9B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (atencion, DeltaNet y MLP), `bfloat8_b` (atencion, DeltaNet y MLP), BF16 y FP32 para el resto de tensor |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer de 9.000 millones de parametros con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). En esta version los tensores de atencion, DeltaNet y MLP se cuantizan en bloque flotante con formato `bfloat4_b` o `bfloat8_b`, mientras que el resto de capas se mantiene en BF16/FP32. La cuantizacion sigue la tecnica de GPTQ sobre bloques flotantes publicada en el repositorio `tensix-bfp-gptq`.

El autor reporta la fidelidad de la cuantizacion mediante divergencia KL media frente a la version original sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat: 0,03473 para `bfp4-packed` y 0,00074 para `bfp8-packed`. Tambien se verifica paridad codiciosa 32/32 en Blackhole p300c y se ofrecen coeficientes de correlacion de Pearson completos en `BENCHMARKS.md`. No se documentan en la informacion disponible los datos de entrenamiento originales del backbone (tokens, composicion del dataset) ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de conversaciones multi-turno, heredados de Qwen3.5-9B.
- Capacidad multimodal de entrada de imagen y texto (`image-text-to-text`).
- Ejecucion en aceleradores Tenstorrent Tensix con kernel trazado de decodificacion de texto (traced text decode).
- Decodificacion especulativa mediante MTP (multi-token prediction) disponible en la base, aunque desactivada en las mediciones publicadas (`MTP off`).
- Soporte de inferencia en paralelo de tensor en 1, 2 o 4 chips (TP2, TP4).
- Cuantizacion de bloque flotante seleccionable entre `bfloat4_b` (menor huella) y `bfloat8_b` (mayor fidelidad).

## Casos de uso

- Servicio de chat multimodal en hardware Tenstorrent: el modelo recibe imagenes y texto y se despliega en un TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c, usando `tensix-runner run Qwen3.5-9B-Tenstorrent-Tensix/bfp4-packed "..."` como comando de arranque.
- Punto de control de fidelidad de cuantizacion: comparar `bfp4-packed` y `bfp8-packed` mediante KL frente al modelo Qwen original para decidir que variante desplegar segun la tolerancia a la perdida de calidad.
- Evaluacion de bajo consumo: la variante `bfp4` en un chip mide 74,3 W y 1,214 J/token en decodificacion generativa, adecuada para escenarios con presupuesto energetico estricto.
- Escalado horizontal con tensor parallel: con TP4 en `bfp4` se obtienen 5.667,33 tok/s en prefill de 512 y 124,11 tok/s en generacion de 128, para cargas de alta concurrencia.
- Investigacion de formatos de bloque flotante: el repositorio permite estudiar el efecto de `bfloat4_b` frente a `bfloat8_b` en modulos de atencion, DeltaNet y MLP sin partir del modelo en BF16.
- Prototipado de pipelines de vision y lenguaje sobre tt-metal/ttnn: usar los pesos empaquetados como referencia para validar kernels de `ttnn 0.83.0` y `tt-forge`.

## Benchmarks y rendimiento

Resultados publicados en Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, trazado de decodificacion, MTP desactivado, ttnn 0.83.0, `--kernels`):

| Variante | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Fidelidad de cuantizacion (KL media sobre 16.312 posiciones en ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

Se reporta paridad 32/32 en generacion codiciosa frente al modelo original y PCC completos en `BENCHMARKS.md`. No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, probado en Blackhole p300c dentro de TT-QuietBox 2 (180 W TDP por chip, relojes de fabrica).
- Huella de pesos: 9,374 GB empaquetados para `bfp4-packed/` y 12,833 GB para `bfp8-packed/`.
- Configuraciones validadas: 1 chip, 2 chips en tensor parallel (TP2) y 4 chips (TP4).
- No cabe en GPU de consumo: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner`; para uso en GPU habria que desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior, con `ttnn 0.83.0` y `--kernels`; descarga selectiva mediante `hf download ... --include "bfp4-packed/*"`.
- Latencia y throughput medidos: prefill pp512 entre 2.711,90 y 5.667,33 tok/s, generacion tg128 d0 entre 41,37 y 124,11 tok/s segun variante y numero de chips, y estado estacionario entre 45,94 y 118,53 tok/s.
- Consumo: 74,3 W por chip en 1 chip `bfp4`, 131,5 W en TP2 y 202,3 W en TP4; entre 1,214 y 2,315 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | Contexto | Licencia | Calidad reportada |
|---|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (`bfp4`) | 9B | `bfloat4_b` + BF16/FP32 | Tenstorrent Blackhole (1-4 chips) | no disponible | Apache 2.0 | KL 0,03473 |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (`bfp8`) | 9B | `bfloat8_b` + BF16/FP32 | Tenstorrent Blackhole (1-4 chips) | no disponible | Apache 2.0 | KL 0,00074 |
| Qwen/Qwen3.5-9B (base) | 9B | BF16 (original) | GPU / aceleradores genericos | no disponible | Apache 2.0 | referencia |

No se dispone de datos de otros modelos comparables en la misma categoria de cuantizacion para Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan empaquetados como tiles Tensix y no se cargan directamente en GPUs convencionales; requieren `tensix-runner` v0.2.0 o posterior y la toolchain `tt-metal`/`ttnn` compatible.
- La cuantizacion `bfloat4_b` introduce una divergencia media de KL de 0,03473, aproximadamente 47 veces mayor que `bfloat8_b` (0,00074); conviene validar la fidelidad en el dominio de aplicacion antes de usarla en produccion.
- Las mediciones se han realizado con MTP desactivado, batch 1 y relojes de fabrica en Blackhole p300c; no son extrapolables a otros aceleradores ni a configuraciones con MTP activo.
- La evaluacion de fidelidad se limita a 16.312 posiciones en ingles y coreano; no hay datos para el resto de idiomas.
- No se han publicado datos de sesgos ni tasas de alucinacion.
- No se documentan datos del entrenamiento original del backbone (corpus, tokens, RLHF/DPO).
- Restricciones de licencia: Apache 2.0, heredada del modelo base; deben conservarse los avisos de `LICENSE` y los cambios descritos en `NOTICE`, y citarse Qwen/Qwen3.5-9B.
- Aviso de marcas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene un uso comunitario bajo (26 descargas, 0 likes) y una ultima actualizacion en diciembre de 2026; conviene revisar `BENCHMARKS.md` antes de fijar la variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion GPTQ en bloque flotante: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
