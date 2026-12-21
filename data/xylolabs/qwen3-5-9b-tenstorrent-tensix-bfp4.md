# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen/Qwen3.5-9B empaquetada especificamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El autor, Xylolabs, aplica cuantizacion de punto flotante por bloques (block floating point) con formatos `bfloat4_b` y `bfloat8_b` sobre las capas de atencion, DeltaNet y MLP, manteniendo el resto de pesos en BF16/FP32, y almacena los tensores como tiles nativos de Tensix.

El modelo conserva la modalidad image-text-to-text del modelo base y se distribuye en dos carpetas empaquetadas: `bfp4-packed/` (9,374 GB) y `bfp8-packed/` (12,833 GB). La cuantizacion BFP4 introduce una divergencia media de KL de 0,03473 sobre 16.312 posiciones en ingles y coreano, mientras que BFP8 la reduce a 0,00074.

Su relevancia radica en que permite ejecutar un modelo de 9B con vision sobre hardware Tenstorrent Blackhole (TT-QuietBox 2) con un consumo de 74,3 W y hasta 124,11 tokens/s en decodificacion con 4 chips en tensor parallel, ofreciendo una alternativa de inferencia de bajo consumo energetico (1,214 J/token en BFP4 con un chip) frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, DeltaNet y MLP (arquitectura del modelo base Qwen3.5-9B) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre indica 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (resto de capas en BF16/FP32) |
| Idiomas soportados | No disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ con block floating point, segun el repositorio `tensix-bfp-gptq`) del Qwen/Qwen3.5-9B. Las capas de atencion, DeltaNet y MLP se cuantizan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de componentes permanecen en BF16/FP32. Los pesos se almacenan como tiles Tensix nativos, lo que permite su carga directa en el runtime `ttnn`/`tt-metal` de Tenstorrent.

La cuantizacion se evalua mediante divergencia KL sobre 16.312 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat: 0,03473 para BFP4 y 0,00074 para BFP8. En Blackhole `p300c` se reporta paridad greedy 32/32 con el modelo de referencia. No se dispone de informacion sobre el entrenamiento original del modelo base (datos, tokens, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen3.5-9B).
- Procesamiento image-text-to-text: entrada de imagenes y texto combinados.
- Soporte multilingue parcial: la evaluacion de cuantizacion cubre ingles y coreano; el resto de idiomas no esta documentado.
- Inferencia optimizada para hardware Tenstorrent Tensix via `tensix-runner` y `ttnn`.
- Decodificacion de texto trazada (traced text decode) con batch 1.
- Multi-chip con tensor parallel (TP2 y TP4) para escalar throughput.
- Modo MTP (multi-token prediction) disponible pero desactivado en las mediciones publicadas.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en edge: ejecutar un modelo 9B multimodal en un TT-QuietBox 2 con 74,3 W por chip y 1,214 J/token en BFP4, adecuado para despliegues donde la eficiencia energetica es critica.
- Servicio de vision-lenguaje en produccion: el pipeline image-text-to-text permite describir imagenes, responder preguntas sobre documentos escaneados o extraer informacion de capturas, con la ventaja de correr sobre aceleradores Tenstorrent.
- Escalado horizontal con tensor parallel: usar TP4 para alcanzar 124,11 tokens/s en decodificacion (BFP4) y 5.667,33 tokens/s en prefill (pp512), util en servidores de inferencia con varios chips Blackhole.
- Chat conversacional multilingue en ingles y coreano: la cuantizacion mantiene KL baja (0,03473 en BFP4, 0,00074 en BFP8) sobre posiciones en ambos idiomas con plantilla de chat.
- Evaluacion y prototipado en hardware alternativo: investigadores que comparan rendimiento de modelos Qwen3.5 en Tenstorrent frente a GPU pueden usar estas carpetas empaquetadas con `tensix-runner` sin reconvertir pesos.
- Despliegue con restricciones de memoria: la carpeta `bfp4-packed/` ocupa 9,374 GB frente a 12,833 GB de `bfp8-packed/`, lo que permite ajustar el modelo a configuraciones de memoria mas limitadas a costa de mayor divergencia KL.
- Recuperacion de pesos en BF16: mediante `tensix_bfp.packed unpack` se pueden desempaquetar los tiles a BF16 para inspeccion, fine-tuning o conversion a otros formatos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP/chip, reloj de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.038,46 | 60,48 | 58,23 | 61,19 | 74,3 | 1,214 |
| `bfp4-packed/` | 2 (TP2) | 2.917,20 | 83,41 | 81,93 | 91,82 | 131,5 | 1,433 |
| `bfp4-packed/` | 4 (TP4) | 5.667,33 | 124,11 | 120,57 | 118,53 | 202,3 | 1,707 |
| `bfp8-packed/` | 1 | 2.711,90 | 41,37 | 41,63 | 45,94 | 74,7 | 1,625 |
| `bfp8-packed/` | 2 (TP2) | 3.752,66 | 67,48 | 66,46 | 71,83 | 137,2 | 1,910 |
| `bfp8-packed/` | 4 (TP4) | 4.353,16 | 97,91 | 94,16 | 107,19 | 248,1 | 2,315 |

Metricas de calidad de cuantizacion (KL sobre 16.312 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 9,374 | 0,03473 |
| `bfp8-packed/` | 12,833 | 0,00074 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole, concretamente `p300c` en TT-QuietBox 2 (180 W TDP/chip). No se documenta soporte para Wormhole ni para GPU.
- Memoria: el repo ocupa 16,7 GB totales; `bfp4-packed/` empaquetado pesa 9,374 GB y `bfp8-packed/` 12,833 GB. La VRAM/DRAM necesaria en runtime no esta indicada.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Software: `tensix-runner` (>= ce67aea), `ttnn 0.83.0`, `tt-metal`, `tt-forge`; descarga con `hf download` y ejecucion con `tensix-runner run`.
- Consumo: 74,3 W (1 chip, BFP4) hasta 248,1 W (4 chips, BFP8).
- Throughput: 60,48-124,11 tokens/s en decodificacion (tg128) segun chips y formato; prefill pp512 de 2.711,90 a 5.667,33 tokens/s.
- No cabe en GPU consumer convencional: los pesos estan en formato de tiles Tensix y requieren el runtime de Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9B (segun nombre) | No disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Safetensors BF16 | Apache 2.0 | GPU/CPU |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix (BFP8) | 9B | No disponible | Tiles Tensix BFP8 | Apache 2.0 | Tenstorrent Blackhole |

La comparativa con modelos de terceros (por ejemplo, otros 9B multimodales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03473, notablemente mayor que BFP8 (0,00074); para tareas sensibles a precision conviene usar `bfp8-packed/`.
- Los pesos estan en formato de tiles Tensix y no son cargables directamente en frameworks estandar; requieren `tensix-runner` o desempaquetado previo a BF16.
- El modelo esta atado a hardware Tenstorrent Blackhole; no se documenta compatibilidad con GPU, CPU ni Wormhole.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados del modelo base en la informacion proporcionada.
- El recuento de parametros del repo no esta verificado; el tamano de 9B proviene unicamente del nombre del modelo.
- Las mediciones se realizaron con batch 1 y MTP desactivado; el rendimiento con batch mayor o MTP activo no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por los cambios introducidos respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
