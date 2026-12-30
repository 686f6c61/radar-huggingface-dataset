# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma-4-E2B-Tenstorrent-Tensix-BFP4 es una exportacion cuantizada en bloque (block floating point) del modelo google/gemma-4-E2B, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent. No es un modelo nuevo, sino una redistribucion optimizada del modelo base en formato de tiles `bfloat4_b` y `bfloat8_b`, pensada para ejecutarse con el runtime `tensix-runner` (v0.4.0 o superior) sobre chips Blackhole y Wormhole.

El paquete ofrece dos variantes: `bfp4-packed/`, con MLP en bfloat4_b y atencion en bfloat8_b (8,585 GB), y `bfp8-packed/`, con atencion y MLP en bfloat8_b (9,364 GB). La diferencia de fidelidad frente a BF16 es sustancial: KL media de 0,03708 para BFP4 y 0,00151 para BFP8, ambas medidas sobre 8.176 posiciones de texto plano en ingles y coreano (WikiText-2 test y Wikipedia coreana).

Su relevancia actual radica en que demuestra inferencia de un modelo any-to-any de Google sobre hardware no-GPU con consumo contenido: hasta 5.229 tok/s de prefill y 101,80 tok/s de decodificacion en configuracion TP4 sobre Blackhole p300c, con 55,6-186,0 W de potencia segun configuracion. El pipeline declarado es any-to-any y el repo pesa 10,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B; cuantizacion block floating point con tiles Tensix) |
| Parametros totales | no disponible |
| Longitud de contexto | no disponible (se evalua decodificacion hasta d4096) |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point para Tensix), BF16 sin cuantizar en capas restantes |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`), con herramienta de desempaquetado a BF16 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base google/gemma-4-E2B en la informacion disponible (numero de capas, atencion, MoE, datos de entrenamiento, fases de RLHF o DPO): todos esos datos figuran como no disponibles en la model card. Lo que si se documenta es el proceso de cuantizacion aplicado por Xylolabs: exportacion en block floating point con tiling nativo de Tensix, donde el bloque MLP y/o el bloque de atencion se almacenan en `bfloat4_b` o `bfloat8_b` y el resto de pesos permanece en BF16.

La variante BFP4 reduce 0,8 GB respecto a BFP8 y decodifica entre un 2 % y un 8 % mas rapido en un solo chip, a cambio de una divergencia KL 25 veces mayor (0,0371 frente a 0,00151). Ambas variantes se validaron contra `transformers` con coincidencia en 32 de 32 tokens greedy, y el benchmark se ejecuto con batch 1, decodificacion plana, modo traced y `ttnn 0.83.0`.

## Capacidades

- Generacion de texto autoregresiva en modo decodificacion plana, con coincidencia exacta frente a `transformers` en 32/32 tokens greedy en las pruebas publicadas.
- Pipeline declarado any-to-any, heredado del modelo base; las modalidades concretas no estan detalladas en la informacion disponible.
- Modo traced con kernels precompilados (`--kernels`), que reduce la sobrecarga de ejecucion en Tensix.
- Ejecucion multi-chip mediante paralelismo de tensor: TP2 y TP4 sobre `FABRIC_1D_RING`.
- Soporte de trazas (`--trace`) para analisis de rendimiento.
- Desempaquetado a BF16 para inspeccion o reutilizacion fuera del runtime Tensix (`python -m tensix_bfp.packed unpack`).
- Integracion con oTensix bajo el nombre `gemma4:e2b`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en servidores con NPU Tenstorrent: el paquete esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, por lo que es adecuado para despliegues en Blackhole o Wormhole sin GPU, con consumo de 55,6 W en un chip y 186,0 W en TP4.
- Prototipado de agentes de codigo sobre hardware no-NVIDIA: la model card incluye un prompt listo para que un agente de programacion descargue y ejecute el modelo, lo que facilita entornos de desarrollo con aceleradores Tenstorrent.
- Evaluacion de cuantizacion block floating point en produccion: disponer de BFP4 y BFP8 con metricas KL medidas permite comparar el compromiso entre tamano, velocidad y fidelidad antes de fijar una variante.
- Servicio de generacion de texto a baja latencia energetica: con 85-101,8 tok/s de decodificacion y 0,556-1,573 J/tok, encaja en escenarios donde el coste energetico por token es el criterio dominante.
- Despliegue multi-chip escalable: las configuraciones TP2 y TP4 con `FABRIC_1D_RING` permiten repartir el modelo entre 2 o 4 chips cuando se necesita mayor throughput de prefill (hasta 5.229 tok/s).
- Canalizacion de prefill masivo: 3.572-5.229 tok/s en pp512 lo hacen util para procesar prompts largos en lote antes de pasar a decodificacion, por ejemplo en tareas de resumen o extraccion.
- Reutilizacion como pesos BF16: el desempaquetado a BF16 permite emplear los pesos fuera de Tensix para validacion o comparacion con el modelo original.

## Benchmarks y rendimiento

Rendimiento en Blackhole p300c (batch 1, decodificacion plana, modo traced, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 8,585 | 0,03708 |
| `bfp8-packed/` | Atencion y MLP bfloat8_b; resto bf16 | 9,364 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de texto plano en ingles y coreano (WikiText-2 test y Wikipedia coreana). Todas las filas de rendimiento coinciden con `transformers` en 32/32 tokens greedy. No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, chips Blackhole (p300c) y Wormhole. No es un paquete para GPU convencional.
- Tamano en disco: 8,585 GB (`bfp4-packed/`) y 9,364 GB (`bfp8-packed/`); repo completo de 10,6 GB.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4 con `FABRIC_1D_RING`).
- Potencia medida: 55,6-60,8 W en 1 chip, 99,6-105,1 W en TP2, 174,1-186,0 W en TP4.
- Eficiencia energetica: 0,556-0,566 J/tok en 1 chip; 0,833-0,937 J/tok en TP2; 1,447-1,573 J/tok en TP4.
- Software necesario: `tensix-runner` v0.4.0 o superior, `ttnn 0.83.0`, kernels de `XylolabsInc/tensix-kernels` (rama v0.4.0); la primera ejecucion compila los kernels.
- VRAM en GPU: no aplica; no se proporcionan requisitos para GPU. El desempaquetado a BF16 puede ejecutarse en CPU segun la herramienta `tensix_bfp.packed unpack`.
- Opciones de despliegue: `tensix-runner` (linea de comandos con `--raw`, `--trace`, `--kernels`), oTensix (`gemma4:e2b`) y, para pesos sin empaquetar, `transformers`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B BFP4 | tiles Tensix bfloat4_b/bfloat8_b | 8,585 GB | NPU Tensix | Apache 2.0 | Hugging Face, 24 descargas |
| Xylolabs gemma-4-E2B BFP8 | tiles Tensix bfloat8_b | 9,364 GB | NPU Tensix | Apache 2.0 | Hugging Face (misma ficha) |
| google/gemma-4-E2B | BF16 original | no disponible | GPU/CPU | no disponible en la informacion | Hugging Face |

Frente a BFP8, la variante BFP4 reduce 0,8 GB y mejora la decodificacion entre un 2 % y un 8 % en un chip, pero multiplica por 25 la KL media (0,03708 frente a 0,00151). En TP2 y TP4 las diferencias de throughput se estrechan: 98,48 frente a 97,95 tok/s (d0) y 98,05 frente a 101,80 tok/s (d0). El modelo original en BF16, al ser la referencia de las metricas KL, no tiene benchmark propio publicado aqui. No se dispone de datos de otros modelos comparables de la misma categoria en NPU Tensix.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,03708 en BFP4, cien veces superior a los 0,00151 de BFP8; no se recomienda BFP4 en tareas sensibles a la fidelidad sin validacion propia.
- La validacion KL cubre solo 8.176 posiciones en ingles y coreano; no hay evidencia publicada sobre castellano ni sobre otras lenguas.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni especificaciones del modelo base: los parametros totales y la longitud de contexto figuran como no disponibles.
- Requiere hardware Tenstorrent Tensix y `tensix-runner` v0.4.0+; no es ejecutable directamente en GPU con los formatos empaquetados. La primera ejecucion compila kernels, con coste de arranque.
- El proyecto es una iniciativa comunitaria independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks se limitaron a batch 1 y decodificacion plana; no hay datos de throughput con batch mayor ni de modos no trazados.
- La licencia Apache 2.0 aplica a este paquete; las condiciones del modelo base google/gemma-4-E2B deben verificarse por separado antes de uso comercial. Los cambios respecto al original figuran en `NOTICE`.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Tabla completa de benchmarks (BENCHMARKS.md, referenciada en la model card): no disponible como URL directa en la informacion proporcionada
