# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` es una cuantizacion especifica para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM. El proyecto lo mantiene Xylolabs, una iniciativa comunitaria independiente no afiliada a Tenstorrent, y su objetivo es permitir la ejecucion de un LLM de 8.000 millones de parametros sobre NPUs Tensix mediante formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) compatibles con `tt-metal` y `ttnn`.

El repositorio ofrece dos variantes empaquetadas: `bfp8-packed/`, con atencion y MLP en `bfloat8_b` y el resto en BF16 (9,277 GB), y `bfp4-packed/`, con atencion y MLP en `bfloat4_b` y el resto en BF16 (5,292 GB). La cuantizacion se aplica con una tecnica de GPTQ adaptada a formatos de bloque (proyecto `tensix-bfp-gptq`), y el modelo se ejecuta con el runtime `tensix-runner`.

Es relevante porque muestra una via practica para llevar modelos abiertos de 8B a hardware alternativo a GPU, con metricas medidas de rendimiento y consumo energetico sobre chips Blackhole `p300c`. La licencia es Apache 2.0, heredada del modelo base de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `ibm-granite/granite-3.0-8b-instruct`) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed) en atencion y MLP; resto en BF16 |
| Idiomas soportados | no disponibles (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es `granite-3.0-8b-instruct`, un transformer decoder-only de IBM. Esta ficha no documenta el proceso de entrenamiento del modelo base; la informacion disponible se centra en la cuantizacion posterior para Tensix. El autor aplica una tecnica de cuantizacion GPTQ con formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) sobre las capas de atencion y MLP, manteniendo el resto de pesos en BF16.

La cuantizacion se evalua con divergencia KL sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Los valores reportados son KL medio de 0,00120 para `bfp8-packed/` y 0,06716 para `bfp4-packed/`, lo que indica una perdida de fidelidad muy baja en la variante de 8 bits y apreciable pero contenida en la de 4 bits.

En cuanto a la ejecucion, se emplea el runtime `tensix-runner` sobre `ttnn 0.83.0`. En configuracion TP4 con `FABRIC_1D_RING` sobre Blackhole, el modelo coincide con FP32 en 32 de 32 pasos greedy, con un PCC minimo por capa de 0,999976; con 1 chip y TP2 coincide con ejecucion eager en 32 de 32 pasos.

## Capacidades

- Generacion de texto en ingles y coreano (idiomas verificados en la evaluacion de cuantizacion; el resto no esta documentado).
- Razonamiento, codigo y matematicas heredados del modelo base `granite-3.0-8b-instruct` (no se detallan en la informacion disponible).
- Soporte de plantilla de chat (chat template), evaluada explicitamente en la medicion de KL.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tt-metal`/`ttnn`.
- Ejecucion multi-chip con paralelismo de tensor (TP2 y TP4 documentados).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: despliegue del modelo en placas Wormhole o Blackhole (por ejemplo TT-QuietBox 2) usando `tensix-runner`, evitando depender de GPU NVIDIA.
- Servicio de chat en ingles y coreano: el modelo mantiene una divergencia KL de 0,00120 en `bfp8-packed/` sobre texto en ambos idiomas, adecuado para asistentes conversacionales con plantilla de chat.
- Despliegue con restricciones energeticas: en Blackhole `p300c` a 1 chip el consumo medido es de 68,0 W con 2,372 J/token, lo que permite estimar coste energetico por token en entornos con presupuesto de potencia.
- Escalado multi-chip para mayor throughput de generacion: con TP4 se alcanzan 33,51 tok/s en `tg128 d=0` y 31,05 tok/s con contexto de 4096 tokens, frente a 28,62 y 26,77 tok/s con un solo chip.
- Evaluacion de cuantizacion en produccion: las metricas de KL y de coincidencia greedy (32/32 frente a FP32) permiten validar si `bfp4-packed/` (5,292 GB) es aceptable para un caso de uso concreto o si se requiere `bfp8-packed/` (9,277 GB).
- Investigacion en formatos de bloque en coma flotante: el repositorio y `tensix-bfp-gptq` sirven como referencia reproducible para estudiar el impacto de `bfloat8_b` y `bfloat4_b` en modelos de 8B.
- Prototipado de pipelines de generacion de texto con `transformers` tras desempaquetar a BF16 mediante `python -m tensix_bfp.packed unpack`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada sin MTP, `ttnn 0.83.0`, `tensix-runner 2b70968`; TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

Metricas de fidelidad de la cuantizacion (KL medio sobre 16.248 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 5,292 | 0,06716 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 9,277 | 0,00120 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni cifras de rendimiento para `bfp4-packed/` ni para chips Wormhole.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. No se documenta ejecucion en GPU NVIDIA, AMD ni CPU.
- Memoria: el repositorio ocupa 13,8 GB en total; `bfp8-packed/` pesa 9,277 GB y `bfp4-packed/` 5,292 GB empaquetados. No se indica la huella de memoria en ejecucion por chip.
- Configuraciones documentadas: 1, 2 y 4 chips Blackhole `p300c` (TT-QuietBox 2). No hay datos para Wormhole.
- Consumo medido: 68,0 W (1 chip), 100,6 W (2 chips) y 182,5 W (4 chips) en `bfp8-packed/`.
- Rendimiento de generacion: entre 26,77 y 33,51 tok/s segun chips y longitud de contexto; prefill `pp512` entre 4.314,45 y 5.310,00 tok/s.
- Opciones de despliegue: `tensix-runner` (version `2b70968` o posterior) sobre `ttnn 0.83.0`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (`bfp8-packed/`) | 8B | no disponible | `bfloat8_b` + BF16, NPU Tensix | Apache 2.0 |
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (`bfp4-packed/`) | 8B | no disponible | `bfloat4_b` + BF16, NPU Tensix | Apache 2.0 |
| `ibm-granite/granite-3.0-8b-instruct` (modelo base) | 8B | no disponible | BF16, GPU/CPU | Apache 2.0 |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento con otras cuantizaciones del mismo modelo base (por ejemplo, variantes GGUF o AWQ), ni de modelos equivalentes de otros autores ejecutados sobre Tensix.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL medio de 0,06716 en `bfp4-packed/`, mas de 50 veces superior al de `bfp8-packed/` (0,00120). Para tareas sensibles conviene usar la variante de 8 bits.
- El modelo solo esta validado en ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- Requiere hardware Tenstorrent Tensix y el runtime `tensix-runner` (`2b70968` o posterior). No es ejecutable directamente en GPU o CPU sin desempaquetar a BF16 y usar otro runtime.
- Las mediciones de rendimiento y potencia corresponden unicamente a Blackhole `p300c` con `bfp8-packed/`; no hay datos de `bfp4-packed/` ni de Wormhole.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Los riesgos de sesgo y alucinacion del modelo base no se detallan en la informacion disponible; deben consultarse en la model card de `ibm-granite/granite-3.0-8b-instruct`.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en el fichero `NOTICE` del repositorio.
- El repositorio tiene un numero muy bajo de descargas (57) y ninguna valoracion, lo que reduce la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
