# Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix

## Resumen

Hy-MT3-7B-Tenstorrent-Tensix es una distribucion de pesos cuantizados en formato block-floating-point (BFP) para aceleradores Tenstorrent Tensix, derivada del modelo base tencent/Hy-MT3-7B (revision `769b1a2c`). La publica el usuario Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc. Su proposito es permitir la carga directa de pesos empaquetados (tiles `ttnn.bfloat4_b` y `ttnn.bfloat8_b`) en dispositivos Blackhole mediante el runtime `tensix-runner` y los kernels `tensix-kernels`.

El repositorio ofrece dos carpetas: `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en `bf16`, 5,664 GB empaquetados) y `bfp8-packed/` (capas lineales del decodificador en `bfloat8_b`, normas y embeddings en `bf16`, 8,483 GB). La ficha se orienta a desarrolladores que evaluan si pueden desplegar un modelo de generacion de texto de 7B en hardware Tenstorrent con cuantizacion BFP verificada frente a una referencia BF16 en CPU.

Los datos de rendimiento publicados cubren Blackhole `p300c` (180 W TDP, batch 1, MTP desactivado, `max_seq=4224`) en configuraciones de 1, 2 y 4 chips. La ficha no dispone de informacion sobre arquitectura interna, datos de entrenamiento ni idiomas del modelo base; estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-7B) |
| Parametros totales | no disponible (el identificador indica 7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16` en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, tiles empaquetados `ttnn.bfloat4_b` / `ttnn.bfloat8_b` para Tensix |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base tencent/Hy-MT3-7B en la informacion disponible (tipo de transformer, numero de capas, dimensiones, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). El identificador sugiere un modelo de 7B orientado a generacion de texto, y el ejemplo de la model card ("Translate into Korean: Good morning.") apunta a capacidad multilingue, en particular traduccion.

La innovacion tecnica de esta distribucion reside en la cuantizacion block-floating-point (BFP) especifica para Tensix. En `bfp4-packed/` las capas MLP se almacenan en `bfloat4_b`, la atencion en `bfloat8_b` y las normas y embeddings en `bf16`; en `bfp8-packed/` las capas lineales del decodificador usan `bfloat8_b` con normas y embeddings en `bf16`. La model card reporta la fidelidad frente a la referencia BF16: KL medio de 0,079170 y Top-1 del 88,83% para BFP4, y KL medio de 0,002095 y Top-1 del 98,45% para BFP8. En ambos casos la paridad greedy es de 32/32 frente a la referencia en CPU, con PCC minimo por capa de 0,999994 (BFP4) y 0,999996 (BFP8).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Traduccion automatica entre idiomas: la model card incluye como ejemplo una peticion de traduccion al coreano, aunque no se listan los idiomas cubiertos.
- Ejecucion en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`, con carga directa de pesos empaquetados en dispositivo.
- Soporte multi-chip con paralelismo tensor (TP2 y TP4 con `FABRIC_1D_RING`) documentado en los benchmarks.
- Decodificacion con grafo trazado (plain traced decode) y MTP desactivado en las mediciones publicadas.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion por lotes en local con hardware Tenstorrent: el modelo se uso en el ejemplo de la model card para traducir texto al coreano; con la carpeta `bfp8-packed/` se obtiene una fidelidad frente a BF16 (Top-1 98,45%) adecuada para traduccion sensible a la calidad.
- Inferencia en el borde con bajo consumo: `bfp4-packed/` en un unico chip Blackhole p300c consume 59,8 W a 35,89 tok/s en tg128, lo que permite despliegues con restricciones termicas de 60 W.
- Servicio de generacion de texto de baja latencia en escala reducida: con 4 chips en TP4 y `bfp4-packed/` se alcanzan 42,55 tok/s sostenidos (tg512) y 6.098,67 tok/s de prefill (pp512), util para asistentes internos.
- Evaluacion y benchmarking de cuantizacion BFP: las dos carpetas permiten comparar fidelidad (KL, Top-1) y rendimiento en energia (1,594 J/tok frente a 1,868 J/tok en 1 chip) para elegir el compromiso exactitud/eficiencia.
- Integracion en pipelines de CI con agentes de codigo: la model card propone un prompt para que un agente de programacion ejecute el modelo con `tensix-runner`, lo que sirve para validar que los pesos cargan correctamente en cada actualizacion del runtime o de los kernels.
- Investigacion sobre formatos block-floating-point en acceleradores: los datos de PCC por capa (0,999994 minimo) son utiles para estudiar el impacto de BFP4 frente a BFP8 en un modelo de 7B.

## Benchmarks y rendimiento

Mediciones publicadas en Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, plain traced decode, MTP off, `max_seq=4224`; `tensix-runner` de diciembre de 2026; TP2/TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs ref CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 1.767,63 | 35,89 | 33,39 | 37,50 | 59,8 | 1,594 | 32/32 greedy (min layer PCC 0,999994) |
| `bfp4-packed/` | 2 | 5.530,44 | 39,61 | 36,59 | 39,84 | 100,5 | 2,523 | 32/32 greedy (min layer PCC 0,999994) |
| `bfp4-packed/` | 4 | 6.098,67 | 42,18 | 38,68 | 42,55 | 183,5 | 4,313 | 32/32 greedy (min layer PCC 0,999994) |
| `bfp8-packed/` | 1 | 1.622,61 | 28,07 | 25,88 | 28,47 | 53,2 | 1,868 | 32/32 greedy (min layer PCC 0,999996) |
| `bfp8-packed/` | 2 | 5.414,18 | 38,80 | 36,04 | 39,28 | 107,8 | 2,743 | 32/32 greedy (min layer PCC 0,999996) |
| `bfp8-packed/` | 4 | 6.046,76 | 41,55 | 38,19 | 41,86 | 190,5 | 4,551 | 32/32 greedy (min layer PCC 0,999996) |

| Carpeta | Tamano empaquetado (GB) | KL medio vs BF16 | Top-1 |
|---|---:|---:|---:|
| `bfp4-packed/` | 5,664 | 0,079170 | 88,83% |
| `bfp8-packed/` | 8,483 | 0,002095 | 98,45% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2). No se mencionan otros aceleradores compatibles.
- Memoria: los pesos empaquetados ocupan 5,664 GB (`bfp4-packed/`) o 8,483 GB (`bfp8-packed/`). La memoria total del chip no se detalla en la informacion disponible.
- Configuraciones: 1, 2 o 4 chips con TP (TP2 y TP4 con `FABRIC_1D_RING`).
- Consumo: 59,8 a 190,5 W segun carpeta y numero de chips.
- Software: `tensix-runner` (GitHub XylolabsInc/tensix-runner) y `tensix-kernels` (GitHub XylolabsInc/tensix-kernels); pesos en `ttnn.bfloat4_b` / `ttnn.bfloat8_b` compatibles con `tt-metal`/`ttnn`.
- Comando de arranque documentado: `tensix-runner run bfp4-packed --kernels --prompt "Translate into Korean: Good morning."`
- GPU consumer (RTX 4090, etc.) o backend vLLM/llama.cpp/Ollama: no soportados ni documentados en la informacion disponible.
- Rendimiento: ver tabla de benchmarks; el prefill escala de 1.767 tok/s (1 chip) a 6.099 tok/s (4 chips) en BFP4.

## Comparativa con modelos similares

| Aspecto | Hy-MT3-7B-Tenstorrent-Tensix (`bfp4-packed`) | Hy-MT3-7B-Tenstorrent-Tensix (`bfp8-packed`) | tencent/Hy-MT3-7B (base) |
|---|---|---|---|
| Parametros | no disponible (7B segun ID) | no disponible (7B segun ID) | no disponible (7B segun ID) |
| Formato | safetensors Tensix BFP4/BFP8 | safetensors Tensix BFP8/BF16 | formato del repo base, no disponible |
| Tamano empaquetado | 5,664 GB | 8,483 GB | no disponible |
| Fidelidad vs BF16 | KL 0,079170, Top-1 88,83% | KL 0,002095, Top-1 98,45% | referencia |
| Hardware | Tenstorrent Blackhole | Tenstorrent Blackhole | multiplataforma, no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (heredada) |
| Disponibilidad | 0 descargas, 0 likes en la fecha de consulta (creado 2026-12-03) | idem | modelo base |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (mismo tamano o misma tarea en hardware Tenstorrent); la comparativa se limita al modelo base y a sus dos variantes de cuantizacion.

## Limitaciones y advertencias

- Perdida de fidelidad en BFP4: KL medio de 0,079170 y Top-1 de 88,83% frente a BF16, con impacto perceptible en tareas sensibles a la exactitud; BFP8 es la opcion conservadora (KL 0,002095, Top-1 98,45%).
- Dependencia de hardware y software muy especificos: solo Tenstorrent Blackhole con `tensix-runner`/`tensix-kernels`; el proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Repositorio sin adopcion visible: 0 descargas y 0 likes en la fecha de consulta; el proyecto y sus mediciones son muy recientes (diciembre de 2026).
- Mediciones en configuracion concreta (batch 1, MTP off, `max_seq=4224`, relojes de stock); el rendimiento con lotes mayores o longitudes superiores no esta documentado.
- El consumo y la energia por token crecen con el paralelismo: 1,594 J/tok en 1 chip BFP4 frente a 4,313 J/tok en 4 chips.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados, contexto maximo efectivo ni datos de entrenamiento del modelo base; no es posible evaluarlos a partir de esta ficha.
- Licencia Apache 2.0 declarada en la model card, heredada del modelo base; se recomienda verificar los terminos del repositorio base tencent/Hy-MT3-7B antes de un uso comercial.
- La calidad de traduccion u otras tareas generativas no esta cuantificada con benchmarks en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
