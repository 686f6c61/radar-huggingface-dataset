# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.5-9B, publicada por Xylolabs y empaquetada especificamente para el acelerador Tensix de Tenstorrent (familia Blackhole). El modelo conserva la modalidad image-text-to-text del original y sustituye los pesos de atencion, DeltaNet y MLP por formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como tiles Tensix, mientras el resto de capas permanece en BF16 o FP32.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de 9B parametros sobre hardware Tenstorrent mediante el runtime `ttnn`/`tensix-runner`, con pesos empaquetados que reducen el espacio en disco a 9,374 GB (BFP4) o 12,833 GB (BFP8). La cuantizacion se ha validado con metricas de divergencia KL frente al modelo original sobre 16.312 posiciones en ingles y coreano, tanto en modo plano como con plantilla de chat.

La ficha se centra en la variante de inferencia sobre silicio Tensix, con datos de rendimiento medidos en TT-QuietBox 2 (chips Blackhole p300c) en configuraciones de 1, 2 y 4 chips con tensor parallelism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B con atencion, DeltaNet y MLP cuantizados en tiles Tensix block-float |
| Parametros totales | 9B (según el nombre del modelo base; no disponible detalle exacto) |
| Parametros activos | no disponible (no se especifica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4-packed) y `bfloat8_b` (BFP8-packed); resto de capas en BF16/FP32 |
| Idiomas soportados | no disponible (la comparacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles, safetensors empaquetados (`hf download`), desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: cuantiza Qwen/Qwen3.5-9B. La arquitectura sigue la del modelo base (atencion con DeltaNet y bloques MLP, mas un componente de vision dado que el pipeline declarado es `image-text-to-text`). El proceso de cuantizacion aplica block floating point (`bfloat4_b` y `bfloat8_b`) a las capas de atencion, DeltaNet y MLP, dejando el resto en precision BF16 o FP32 para limitar la perdida de fidelidad numerica. Los tensores se almacenan como tiles Tensix, de modo que el runtime `ttnn`/`tensix-runner` puede cargarlos sin reempaquetado adicional.

El proceso de cuantizacion esta implementado en el repositorio `XylolabsInc/tensix-bfp-gptq`. No se detalla en la model card el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO, ya que estos datos pertenecen al modelo base Qwen3.5-9B y no se reproducen aqui. La validacion reportada es de divergencia KL: 0,03473 en BFP4 y 0,00074 en BFP8 frente al modelo original.

## Capacidades

- Generacion de texto de longitud variable con modelo de 9B parametros.
- Modalidad `image-text-to-text`: entrada de imagen junto con texto (segun el `pipeline_tag` del modelo).
- Inferencia con plantilla de chat (se reporta evaluacion en modo plano y con chat template).
- Cobertura multilingue reportada al menos en ingles y coreano para la evaluacion KL.
- Ejecucion sobre aceleradores Tenstorrent Blackhole mediante `tensix-runner` v0.2.0 o superior.
- Compatibilidad con tensor parallelism TP2 y TP4 para escalar en 2 y 4 chips.
- Desempaquetado a BF16 mediante `tensix_bfp.packed unpack` para uso fuera del empaquetado nativo.
- No se documentan en la model card capacidades de tool calling, agentes, thinking mode, vision detallada ni audio.

## Casos de uso

- Inferencia multimodal sobre hardware Tenstorrent Blackhole: despliegue de Qwen3.5-9B en TT-QuietBox 2 aprovechando los tiles `bfloat4_b` para reducir el uso de memoria a 9,374 GB de pesos.
- Evaluacion comparativa de rentabilidad energetica: la model card reporta 1,214 J/tok con BFP4 en un chip y 1,625 J/tok con BFP8, util para estudios de eficiencia en servidores de borde.
- Prototipos de investigacion sobre cuantizacion en formatos no estandar: util para probar block floating point en silicio Tensix frente a formatos de proposito general como INT4/INT8.
- Servicio de chat con plantilla: la evaluacion KL incluye el modo chat template, por lo que el modelo esta validado para conversaciones estructuradas en ingles y coreano.
- Escalado con tensor parallelism: configuraciones TP2 y TP4 permiten repartir el modelo en varias tarjetas Blackhole, adecuado para entornos con varios chips y un solo nodo.
- Validacion de coherencia numerica en pipelines de cuantizacion: la metrica KL de 0,00074 en BFP8 sirve como referencia para comparar contra el modelo original en tareas de regresion.
- Desarrollo y depuracion de kernels `ttnn`: los tiles empaquetados permiten comprobar la paridad de salida (se reporta 32/32 greedy parity) en el runtime Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica datos de divergencia KL y rendimiento en TT-QuietBox 2 con Blackhole p300c (180 W TDP/chip, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`).

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Divergencia KL frente al modelo original sobre 16.312 posiciones en ingles y coreano:

| Carpeta | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole (TT-QuietBox 2), con 1, 2 o 4 chips en configuracion TP1, TP2 o TP4.
- Consumo observado: 74,3 W (BFP4, 1 chip) y 74,7 W (BFP8, 1 chip); hasta 248,1 W en BFP8 TP4.
- VRAM/VRAM equivalente: no se reporta VRAM por ser silicio Tensix; el repo pesa 16,7 GB y los pesos empaquetados ocupan 9,374 GB (BFP4) o 12,833 GB (BFP8) en disco.
- GPU convencionales (A100, H100, RTX 4090): no disponible en la model card. El empaquetado Tensix no es directamente ejecutable en GPU sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) sobre `ttnn` (`ttnn 0.83.0` en los benchmarks); desempaquetado a BF16 con `tensix_bfp.packed unpack` (repo `tensix-bfp-gptq`).
- Latencia y throughput: decodificacion de 60,48 tok/s (BFP4, 1 chip, tg128 d0) y 124,11 tok/s (BFP4, TP4); prefill pp512 de 3.038,46 tok/s (BFP4, 1 chip) y 5.667,33 tok/s (BFP4, TP4).
- La model card menciona 32/32 greedy parity y detalla las PCC completas en `BENCHMARKS.md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9B | no disponible | BFP4/BFP8 block float | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-9B | 9B | no disponible | BF16 (original) | Apache 2.0 | GPU/CPU convencionales |
| Qwen3.5-9B-Tenstorrent-Tensix (variante oficial) | 9B | no disponible | Empaquetado Tensix | Apache 2.0 | Tenstorrent Tensix |

La variante BFP4 es la mas compacta de las tres en disco (9,374 GB) y promete los mejores ratios de energia por token (1,214 J/tok) en un solo chip, a costa de una KL de 0,03473. La variante BFP8 casi iguala al modelo original en fidelidad (KL 0,00074) usando 12,833 GB. No se dispone de comparativas con otros modelos de tamano equivalente (por ejemplo, Llama o Mistral de 7B-9B) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto independiente: la model card declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Portabilidad: el formato de pesos Tensix no es directamente compatible con runtimes estandar como llama.cpp, vLLM u Ollama; para ello debe desempaquetarse a BF16.
- Perdida de fidelidad en BFP4: la KL media de 0,03473 implica una divergencia apreciable frente al modelo original; para tareas sensibles puede ser preferible BFP8 (KL 0,00074).
- Contexto y longitudes: no se documenta en la model card la longitud de contexto ni ventanas soportadas.
- Idiomas: no se enumeran los idiomas completos soportados; la evaluacion KL solo cubre ingles y coreano.
- ALUCINACIONES: no se reportan tasas de alucinacion ni evaluaciones cualitativas frente al modelo original.
- Restricciones de licencia: Apache 2.0 declarada por el modelo base; las modificaciones estan detalladas en `NOTICE`. Se requiere citar `Qwen/Qwen3.5-9B`.
- Despliegue: los benchmarks se han medido con `ttnn 0.83.0`, `tensix-runner` de fecha 2026-12-15, MTP desactivado y decodificacion trazada; versiones distintas pueden mostrar rendimiento inferior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime Tensix: https://github.com/XylolabsInc/tensix-runner
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- Benchmarks detallados: `BENCHMARKS.md` en la raiz del repositorio Hugging Face.
