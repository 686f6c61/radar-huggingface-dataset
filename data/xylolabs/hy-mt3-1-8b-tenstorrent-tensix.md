# Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix

## Resumen

Hy-MT3-1.8B-Tenstorrent-Tensix es una cuantizacion de pesos en formato block-floating-point del modelo base tencent/Hy-MT3-1.8B, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent de arquitectura Tensix (Blackhole). El paquete incluye dos variantes de precision: BFP4 (capas MLP en `bfloat4_b` y atencion en `bfloat8_b`) y BFP8 (capas lineales del decodificador en `bfloat8_b`), con normas y embeddings en BF16.

Su relevancia radica en que permite ejecutar un modelo de 1.8B parametros de forma nativa en hardware Tenstorrent mediante el stack `tt-metal`/`ttnn`, sin depender de GPUs NVIDIA, con tasas de generacion de hasta 131 tok/s con 2 chips en la variante BFP8. La variante BFP4 compacta los pesos a 1.531 GB empaquetados, lo que facilita el despliegue en dispositivos con memoria limitada.

La model card documenta metricas de fidelidad frente a la referencia BF16 (KL medio y top-1) y rendimiento medido en Blackhole p300c, con paridad greedy del 32/32 frente a la referencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (heredada de tencent/Hy-MT3-1.8B); pesos cuantizados en block-floating-point Tensix (`bfloat4_b` / `bfloat8_b`) |
| Parametros totales | 1.8B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | `max_seq=4224` en las pruebas documentadas en Blackhole |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); normas y embeddings en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 safetensors con matrices cuantizadas bit-exactas sobre la rejilla `ttnn.bfloat4_b` o `ttnn.bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `tencent/Hy-MT3-1.8B` (revision `3e6f986e`). No se ha reentrenado: los pesos lineales se han redondeado a la rejilla de coma flotante por bloques de Tensix, de forma que cada matriz cuantizada queda bit-exacta respecto a `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, mientras que normas y embeddings se mantienen en BF16.

La carpeta `bfp4/` aplica `bfloat4_b` a las capas MLP y `bfloat8_b` a la atencion; la carpeta `bfp8/` aplica `bfloat8_b` a las capas lineales del decodificador. La fidelidad frente a BF16 se documenta con KL medio y top-1: 0.090841 y 84.73% para BFP4; 0.001485 y 97.98% para BFP8. En las pruebas de paridad greedy se obtiene 32/32 con PCC minima por capa de 0.999983 (BFP4) y 0.999989 (BFP8). El pipeline de cuantizacion se asocia al repositorio `XylolabsInc/tensix-bfp-gptq`. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Traduccion: la model card incluye un ejemplo explicito de traduccion ("Translate into Korean: Good morning.").
- Ejecucion nativa en Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels` sobre `tt-metal`/`ttnn`.
- Dos perfiles de precision intercambiables (BFP4 para menor huella, BFP8 para mayor fidelidad).
- Decodificacion trazada (traced decode) con batch 1 documentada; MTP desactivado en las mediciones.
- Soporte multi-chip con `FABRIC_1D_RING` (TP2 y TP4) en Blackhole.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion automatica en produccion: el modelo base esta orientado a tareas de traduccion (el propio ejemplo de la model card es una traduccion), y la variante BFP8 mantiene un top-1 del 97.98% frente a BF16, adecuado para servir traduccion en un dispositivo Tenstorrent sin GPU.
- Inferencia en el borde con hardware Tenstorrent: la variante BFP4 ocupa 1.531 GB empaquetados y consume 50.9 W en un solo chip Blackhole p300c, lo que permite desplegar generacion de texto en entornos con restricciones de potencia y memoria.
- Servicio de generacion de texto de baja latencia: con `bfp8/` y 2 chips se alcanzan 121.03 tok/s en tg128 d0 y 131.37 tok/s sostenidos en tg512, cifras adecuadas para un asistente conversacional con `max_seq=4224`.
- Procesamiento por lotes de traduccion documental: el prefill de 8,434.19 tok/s (pp512, `bfp8/` 1 chip) reduce el coste de prompts largos en trabajos offline de traduccion masiva.
- Evaluacion y desarrollo en hardware alternativo: sirve como banco de pruebas para validar kernels `ttnn` y comparar fidelidad BFP4 frente a BFP8 antes de portar modelos mayores.
- Despliegue con replica multi-chip: la configuracion TP4 con `FABRIC_1D_RING` permite escalar el prefill a 12,132.78 tok/s (`bfp8/`), util en entornos donde prima el tiempo hasta el primer token.
- Integracion en pipelines de agentes de codigo: la model card sugiere un prompt de arranque para que un agente de programacion ejecute el modelo con `tensix-runner`; el modelo puede usarse como endpoint local para tareas generativas auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento documentados son mediciones de inferencia en Tenstorrent Blackhole `p300c` (180 W TDP, reloj de stock, batch 1, decodificacion trazada, MTP desactivado, `max_seq=4224`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs referencia CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 4,187.06 | 87.65 | 77.18 | 93.98 | 50.9 | 0.542 | 32/32 greedy (PCC min. 0.999983) |
| `bfp4/` | 2 | 12,862.91 | 74.90 | 66.39 | 76.66 | 86.3 | 1.126 | 32/32 greedy (PCC min. 0.999983) |
| `bfp4/` | 4 | 12,116.52 | 75.66 | 68.18 | 77.32 | 168.6 | 2.180 | 32/32 greedy (PCC min. 0.999983) |
| `bfp8/` | 1 | 8,434.19 | 100.13 | 89.48 | 110.12 | 52.7 | 0.478 | 32/32 greedy exacto (PCC min. 0.999989) |
| `bfp8/` | 2 | 10,076.41 | 121.03 | 105.80 | 131.37 | 105.1 | 0.800 | 32/32 greedy (eager=traced, PCC min. 0.999989) |
| `bfp8/` | 4 | 12,132.78 | 75.08 | 67.06 | 77.27 | 170.4 | 2.205 | 32/32 greedy (PCC min. 0.999989) |

Metricas de fidelidad frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---:|---:|---:|
| `bfp4/` | 1.531 | 0.090841 | 84.73% |
| `bfp8/` | 2.135 | 0.001485 | 97.98% |

## Requisitos de hardware

- VRAM equivalente en Tenstorrent: BFP4 requiere 1.531 GB empaquetados; BFP8 requiere 2.135 GB empaquetados. El repositorio completo ocupa 7.2 GB.
- Aceleradores soportados: Tenstorrent Blackhole `p300c` (TT-QuietBox 2) con 1, 2 o 4 chips; no se documenta soporte para Wormhole ni para GPUs CUDA.
- Consumo medido en Blackhole: 50.9 W (`bfp4/` 1 chip), 52.7 W (`bfp8/` 1 chip), 105.1 W (`bfp8/` 2 chips), hasta 170.4 W (`bfp8/` 4 chips).
- Opciones de despliegue: `tensix-runner` y `tensix-kernels` sobre `tt-metal`/`ttnn` (ejemplo: `tensix-runner run bfp4 --kernels --prompt "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (entre 66.39 y 131.37 tok/s en decodificacion segun carpeta y numero de chips).
- Eficiencia energetica: 0.478 J/tok en `bfp8/` con 1 chip, el mejor valor documentado; 0.542 J/tok en `bfp4/` con 1 chip.
- Cabe en GPU de consumo: no procede; el formato esta disenado para Tensix y no se indica compatibilidad con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-Tenstorrent-Tensix (`bfp8/`) | 1.8B | 4224 en pruebas | 97.98% top-1, 131.37 tok/s (2 chips) | apache-2.0 | Hugging Face (este repo) |
| Hy-MT3-1.8B-Tenstorrent-Tensix (`bfp4/`) | 1.8B | 4224 en pruebas | 84.73% top-1, 93.98 tok/s (1 chip) | apache-2.0 | Hugging Face (este repo) |
| tencent/Hy-MT3-1.8B (BF16) | 1.8B | no disponible | referencia de fidelidad | no disponible en la informacion | Hugging Face |
| Otros modelos de traduccion en hardware Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante BFP4 degrada notablemente la fidelidad: top-1 del 84.73% y KL medio de 0.090841 frente a BF16, frente al 97.98% y 0.001485 de BFP8. Para tareas sensibles a la calidad de salida conviene BFP8.
- El formato de pesos es especifico de Tenstorrent (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`); no es portable a GPUs convencionales ni a runtimes como llama.cpp, vLLM u Ollama.
- Las mediciones se limitaron a batch 1, MTP desactivado y `max_seq=4224`; no hay datos sobre lotes mayores, decodificacion especulativa ni contextos superiores.
- Los datos de idiomas soportados no se han declarado en la model card, aunque uno de los ejemplos muestre traduccion al coreano desde ingles.
- No se han publicado benchmarks academicos que permitan evaluar razonamiento, codigo o matematicas.
- Al ser una cuantizacion post-entrenamiento, se heredan los sesgos, el riesgo de alucinacion y las limitaciones del modelo base `tencent/Hy-MT3-1.8B`.
- La licencia apache-2.0 se aplica a este repositorio de cuantizacion; conviene verificar las condiciones del modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
