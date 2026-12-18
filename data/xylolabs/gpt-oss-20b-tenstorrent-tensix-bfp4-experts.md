# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts` es una cuantizacion empaquetada de `openai/gpt-oss-20b` en formatos block floating point (`bfloat4_b` y `bfloat8_b`) disenada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y su objetivo es reducir la huella de memoria del modelo base (un MoE de 21B parametros totales y 3,6B activos) para que quepa y se ejecute con buen rendimiento en hardware de inferencia no-GPU.

La relevancia actual radica en que demuestra una ruta practica para servir modelos MoE de razonamiento en ASICs Tensix: el paquete `bfp4-packed/` ocupa 13,246 GB y el `bfp8-packed/` 22,802 GB, frente a los 34,2 GB totales del repositorio. Se mantienen los formatos de respuesta harmony del modelo original, por lo que se heredan sus capacidades de razonamiento configurable, tool calling y ejecucion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 21B (segun model card del modelo base) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos, LM head), BF16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetable a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ sobre formatos block floating point) del `openai/gpt-oss-20b`, un MoE con 21B parametros totales y 3,6B activos por token. La cuantizacion se aplica de forma selectiva: en `bfp4-packed/` los expertos enrutados usan `bfloat4_b`, mientras que atencion y LM head usan `bfloat8_b` y el resto permanece en BF16; en `bfp8-packed/` atencion, expertos y LM head usan `bfloat8_b`. La perdida de calidad medida como KL medio sobre 8.188 posiciones de texto plano en ingles y coreano es de 0,0636 para `bfp4-packed/` y 0,0488 para `bfp8-packed/`.

El modelo base fue post-entrenado por OpenAI con cuantizacion MXFP4 de los pesos MoE y entrenado sobre el formato de respuesta harmony, que debe aplicarse obligatoriamente para un funcionamiento correcto. No se proporcionan detalles adicionales sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high), heredado del modelo base.
- Cadena de pensamiento completa accesible (etiquetas think), orientada a depuracion y no a mostrarse al usuario final.
- Tool calling y function calling nativos.
- Capacidades agenticas: navegacion web y ejecucion de codigo Python segun la documentacion del modelo base.
- Structured Outputs.
- Fine-tuning completo del modelo base (no verificado para la version cuantizada en Tensix).
- Multilingue: la evaluacion KL cubre ingles y coreano; no se detalla la lista completa de idiomas soportados.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el paquete `bfp4-packed/` permite ejecutar el modelo en 1 chip con 123,60 tok/s en tg128 d0 y 0,569 J/tok, adecuado para despliegues en borde con restricciones energeticas.
- Servicio de agentes con tool calling en entornos on-premise: el soporte nativo de function calling y el formato harmony permiten integrar el modelo en pipelines de automatizacion sin depender de APIs externas.
- Generacion de codigo asistida con ejecucion de Python: el modelo base documenta ejecucion de codigo Python y Structured Outputs, util para asistentes de programacion en entornos aislados.
- Razonamiento de bajo consumo energetico: con 0,569 J/tok en bfp4 y 1 chip, es adecuado para cargas de razonamiento continuo donde el coste energetico es critico.
- Escalado horizontal con tensor parallelism: las configuraciones TP2 y TP4 permiten aumentar el throughput (183,63 tok/s en tg128 d0 con TP2 en bfp4) para servir varios usuarios concurrentes.
- Evaluacion y desarrollo de kernels Tensix: el repositorio sirve como referencia para probar formatos block floating point en `tt-metal`/`ttnn` y validar paridad greedy (32/32 en la configuracion reportada).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP/chip, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de cuantizacion (KL medio sobre 8.188 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; la model card menciona tambien Wormhole como marca registrada, sin datos de rendimiento).
- VRAM/DRAM: no es GPU; el paquete `bfp4-packed/` ocupa 13,246 GB y el `bfp8-packed/` 22,802 GB en disco/carga.
- No cabe en GPU consumer: requiere el runtime `tensix-runner` y el stack `tt-metal`/`ttnn`.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- Despliegue: `tensix-runner` (>= ce67aea) con `--kernels`; descarga via `hf download`; desempaquetado a BF16 con `tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`.
- Throughput maximo reportado: 186,39 tok/s en steady con `bfp4-packed/` y TP2; 721,02 tok/s en pp512 con 1 chip.
- Consumo: 78,7 W con 1 chip en bfp4; 197,8 W con 4 chips en bfp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs gpt-oss-20b Tensix BFP4 | 21B (3,6B activos) | no disponible | BFP4/BFP8 Tensix | Apache 2.0 | Tenstorrent Blackhole |
| openai/gpt-oss-20b | 21B (3,6B activos) | no disponible | MXFP4 | Apache 2.0 | GPU (16 GB) |
| openai/gpt-oss-120b | 117B (5,1B activos) | no disponible | MXFP4 | Apache 2.0 | GPU 80 GB (H100, MI300X) |

La version de Xylolabs se diferencia del modelo base por el formato de cuantizacion especifico para Tensix (`bfloat4_b`/`bfloat8_b` en lugar de MXFP4) y por el stack de ejecucion (`ttnn`), manteniendo la misma licencia Apache 2.0 y el mismo formato harmony.

## Limitaciones y advertencias

- Requiere el formato harmony obligatoriamente; usarlo de otra forma produce resultados incorrectos.
- Dependencia estricta de hardware Tenstorrent Tensix y del runtime `tensix-runner` (>= ce67aea); no es ejecutable en GPU estandar sin desempaquetar a BF16.
- La cuantizacion `bfloat4_b` introduce una perdida de calidad medible (KL 0,0636 frente a 0,0488 en bfp8).
- La evaluacion de calidad KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- La etiqueta de parametros del repo es "sin verificar" y no debe usarse para inferir tamano de pesos o VRAM.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan mitigaciones especificas en la informacion disponible.
- El escalado a TP4 no mejora el throughput frente a TP2 en bfp4 (171,65 frente a 183,63 tok/s en tg128 d0) y aumenta el consumo a 187,9 W.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Demo: https://gpt-oss.com
