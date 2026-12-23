# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs, especificamente empaquetada para ejecutarse en aceleradores NPU Tensix de Tenstorrent (arquitectura Blackhole). Se trata de un modelo de generacion de texto de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, lo que permite un coste de inferencia propio de un modelo de 3B manteniendo la capacidad de uno de 35B.

La ficha tecnica relevante es que estos pesos no estan en formato convencional (safetensors con cuantizacion estandar) sino en tiles de Tensix con formatos block-floating-point (`bfloat4_b` y `bfloat8_b`), pensados para el runtime `tt-metal`/`ttnn` y el runner `tensix-runner` de Xylolabs. El modelo base hereda componentes de Qwen3.5 (licencia Apache 2.0 de Alibaba Cloud), mientras que el paquete completo se distribuye bajo licencia MIT.

Su relevancia radica en que demuestra inferencia de un MoE de 35B en hardware NPU de bajo consumo (180 W TDP por chip) con decodificacion trazada y soporte multi-chip (TP2/TP4), ofreciendo una alternativa de despliegue en hardware no-GPU con throughput medido de hasta 107,85 tok/s en decodificacion sostenida con 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), basada en componentes Qwen3.5 |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos compartidos, LM head), BF16 (tensores restantes); almacenado como tiles de Tensix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0) |
| Formato de pesos | Tiles de Tensix empaquetados (`text-bfp4-packed/`), 21,242 GB empaquetados |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, lo que reduce drasticamente el coste computacional por token frente a un modelo denso de 35B. La version publicada por Xylolabs es una cuantizacion post-entrenamiento (GPTQ sobre formatos block-floating-point de Tensix) que mantiene los expertos enrutados en `bfloat4_b` y la atencion, expertos compartidos y LM head en `bfloat8_b`, con el resto de tensores en BF16. La perdida de calidad medida como KL medio frente a BF16 es de 0,058006 sobre 8.188 posiciones de texto crudo en ingles y coreano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La cuantizacion se realizo con la herramienta `tensix-bfp-gptq` y el modelo se ejecuta con `tensix-runner` (v0.2.0 o superior) sobre `ttnn 0.83.0`. El paquete es solo el decodificador de texto (text decoder only), sin componentes multimodales.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no documentadas en detalle en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y ko segun los tags del modelo.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el paquete es solo decodificador de texto).

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el modelo esta empaquetado especificamente para chips Tensix `p300c`, permitiendo ejecutar un MoE de 35B en NPUs de 180 W TDP con `tensix-runner`, util en entornos donde no hay GPUs disponibles o se busca eficiencia energetica.
- Inferencia multi-chip con tensor parallelism: con 4 chips se alcanzan 2.837,61 tok/s en prefill (pp512) y 107,85 tok/s en decodificacion sostenida, adecuado para servicios de generacion de texto de baja latencia en infraestructura Tenstorrent.
- Procesamiento de texto en ingles y coreano: el modelo esta evaluado en ambos idiomas (KL calculado sobre texto crudo en en y ko), por lo que es apto para aplicaciones bilingues en esos idiomas.
- Evaluacion de cuantizacion block-floating-point: investigadores pueden usar estos pesos para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en calidad (KL 0,058 frente a BF16) y rendimiento en NPUs.
- Integracion en pipelines de generacion de texto con `ttnn`: al cargar directamente con `tensix-runner` o desempaquetar tiles a BF16 con `tensix_bfp.packed unpack`, se puede integrar en flujos de inferencia existentes sobre `tt-metal`.
- Prototipado de modelos MoE en entornos de bajo consumo: la combinacion de 3B parametros activos y 180 W por chip permite experimentar con modelos de 35B en laboratorios con restricciones de potencia.
- Benchmarking de decodificacion trazada: el modelo sirve como referencia para medir throughput (pp512, tg128 con distintas profundidades de contexto) en configuraciones 1c/TP2/TP4.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`, `--kernels`):

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 1.441,02 | 76,14 | 75,35 | - | - | - |
| `text-bfp4-packed/` | 2 | 2.219,78 | 105,12 | 104,16 | - | - | - |
| `text-bfp4-packed/` | 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 185,7 | 1,722 |

Calidad de cuantizacion: KL medio frente a BF16 de 0,058006 sobre 8.188 posiciones de texto crudo en ingles y coreano. La decodificacion trazada coincide con la decodificacion eager en 32/32 tokens greedy.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio empaquetado ocupa 21,2 GB (`text-bfp4-packed/`), lo que determina el espacio necesario en el dispositivo o en disco.
- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente chips Blackhole `p300c` (180 W TDP). No esta pensado para GPUs convencionales.
- Configuraciones soportadas: 1 chip, TP2 (2 chips) y TP4 (4 chips) mediante `tensix-runner`.
- Cabe en GPU consumer: no, el formato de pesos son tiles de Tensix, no safetensors/GGUF estandar, por lo que no se carga directamente en CUDA.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) sobre `tt-metal`/`ttnn`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (hasta 107,85 tok/s sostenidos con 4 chips; 76,14 tok/s con 1 chip en tg128 d=0).
- Consumo: 185,7 W y 1,722 J/tok en configuracion de 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | MIT | Tenstorrent Blackhole (Tensix) | Hugging Face (45 descargas) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | GPU/NPU genericos | Hugging Face |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | Apache 2.0 | GPU/NPU genericos | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es solo decodificador de texto: no incluye vision, audio ni otras modalidades.
- Idiomas limitados a ingles y coreano; no hay soporte documentado para castellano ni otros idiomas.
- La cuantizacion `bfloat4_b`/`bfloat8_b` introduce una perdida medible de calidad (KL 0,058006 frente a BF16), que puede afectar a tareas sensibles a precision.
- Los pesos son tiles de Tensix empaquetados: no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI; requieren `tensix-runner` o desempaquetado previo.
- Dependencia de hardware especifico (Tenstorrent Blackhole `p300c`); no hay soporte documentado para Wormhole ni para GPUs.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de aplicaciones con ventanas largas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos habituales de modelos de lenguaje.
- Licencia MIT para el paquete, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Bajo numero de descargas (45) y 0 likes: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
