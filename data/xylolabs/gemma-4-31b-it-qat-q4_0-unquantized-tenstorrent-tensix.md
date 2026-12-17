# Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` es un paquete de pesos cuantizados y empaquetados en formato tile para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), derivado del modelo Google `gemma-4-31B-it-qat-q4_0-unquantized`. No es un modelo nuevo: es una adaptacion de despliegue que convierte los pesos del Gemma 4 de 31B instruido (con QAT q4_0) a formatos de punto flotante en bloque (`bfloat4_b` y `bfloat8_b`) compatibles con el stack `tt-metal`/`ttnn`/`tt-forge` mediante el runner `tensix-runner`.

Su relevancia es practica: permite ejecutar un modelo multimodal de 31B (pipeline `image-text-to-text`) sobre NPUs Tenstorrent con dos configuraciones de precision (BFP4-gateup y BFP8), ofreciendo metricas de fidelidad frente a BF16 (KL media y acuerdo top-1) y cifras de rendimiento reales en Blackhole p300c con TP2 y TP4. El repo ocupa 62,1 GB y se distribuye bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Gemma 4 31B; pesos en tiles BFP para Tensix |
| Parametros totales | 31B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el runner usa `max_seq=4224` en las pruebas) |
| Tipos de cuantizacion | `bfloat4_b` (MLP gate/up en variante BFP4-gateup), `bfloat8_b` (atencion y MLP down), `bf16` (head, embedding, norms, vision); block floating point |
| Idiomas soportados | no disponible en la model card (las metricas KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-gateup-packed/`, `bfp8-packed/`); desempaquetables a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it-qat-q4_0-unquantized`, un modelo instruido de 31B con capacidad de entrada imagen+texto y cuantizacion consciente del entrenamiento (QAT) en q4_0. Sobre esa base, Xylolabs aplica una conversion de pesos a block floating point (BFP) y los empaqueta en tiles especificos para el arreglo Tensix de Tenstorrent, con dos variantes:

- **BFP4-gateup**: MLP gate/up en `bfloat4_b`, atencion y MLP down en `bfloat8_b`, y head, embedding, norms y vision en `bf16`. Tamano empaquetado 31,005 GB. KL media a BF16 de 0,02360 y acuerdo top-1 del 94,97 % sobre 8.048 posiciones de chat en ingles y coreano (WikiText-2 test y Wikipedia en coreano).
- **BFP8**: atencion y MLP en `bfloat8_b`, resto en `bf16`. Tamano empaquetado 37,941 GB. KL media de 0,00174 y acuerdo top-1 del 98,67 %.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de arquitectura adicionales. La innovacion propia de este repo es el empaquetado en tiles y el soporte de ejecucion en Wormhole/Blackhole mediante `tt-metal`, `ttnn` y `tt-forge`, con un runner (`tensix-runner`) que ejecuta decodificacion trazada con kernels.

## Capacidades

- Generacion de texto y conversacion instruida (hereda las capacidades de Gemma 4 31B-it).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y matematicas: no disponible de forma explicita en la model card; se asume herencia del modelo base.
- Codigo: no disponible de forma explicita en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: las metricas de fidelidad cubren ingles y coreano; el conjunto completo de idiomas no esta documentado.
- Capacidad especial: ejecucion en NPUs Tenstorrent (Wormhole y Blackhole) con pesos en block floating point, y desempaquetado a BF16 para su uso en Transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole (TT-QuietBox 2): el paquete esta pensado para ejecutar Gemma 4 31B sobre 2 o 4 chips p300c con TP2/TP4, usando `tensix-runner` y decodificacion trazada con kernels, lo que permite servir el modelo en infraestructura no-GPU.
- Inferencia multimodal en edge/on-premise: al incluir vision en `bf16` y el resto en BFP, se puede usar para tareas de pregunta-respuesta sobre imagenes en entornos con NPUs Tenstorrent, sin depender de GPUs NVIDIA.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y acuerdo top-1 permiten comparar BFP4-gateup frente a BFP8 antes de elegir variante en produccion, con un compromiso claro entre tamano (31 GB vs 37,9 GB) y fidelidad (94,97 % vs 98,67 % top-1).
- Investigacion en block floating point: util para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en atencion y MLP sobre un modelo de 31B, con paridad de 32/32 tokens greedy frente a referencia float32 en CPU.
- Pipelines de Transformers tras desempaquetado: con `python -m tensix_bfp.packed unpack` se obtienen pesos BF16 para usar en Hugging Face Transformers, lo que permite integrar el modelo en flujos existentes de evaluacion o fine-tuning.
- Servicio de chat en ingles y coreano: las pruebas de fidelidad se hicieron sobre posiciones de chat en ambos idiomas, por lo que es adecuado para asistencia conversacional en esos idiomas en hardware Tensix.
- Prototipado de eficiencia energetica: las cifras de vatios y julios por token (5,693 J/tok en BFP4 TP2 frente a 6,513 J/tok en BFP8 TP2) permiten dimensionar coste energetico de despliegues.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (8.048 posiciones de chat en ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Acuerdo top-1 (%) |
|---|---:|---:|---:|
| BFP4-gateup | 31,005 | 0,02360 | 94,97 |
| BFP8 | 37,941 | 0,00174 | 98,67 |

Rendimiento en Tenstorrent Blackhole p300c (180 W por chip, `max_seq=4224`, batch 1, decodificacion simple, ruta de texto):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| BFP4-gateup | 2 (TP2) | 1.216,98 | 26,92 | 25,46 | 27,73 | 157,9 | 5,693 | 32/32 greedy (0,999986) |
| BFP8 | 2 (TP2) | 1.107,19 | 22,92 | 21,92 | 23,52 | 153,2 | 6,513 | 32/32 greedy (0,999988) |
| BFP4-gateup | 4 (TP4) | 977,50 | 34,10 | 35,08 | 40,03 | 274,3 | 6,853 | 32/32 greedy (0,999984) |
| BFP8 | 4 (TP4) | 598,22 | 28,90 | 28,18 | 34,59 | 273,9 | 7,920 | 32/32 greedy (0,999984) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips p300c en Blackhole), con TP2 o TP4 sobre `FABRIC_1D_RING`.
- VRAM/memoria: no aplica VRAM de GPU; el paquete requiere 31,0 GB (BFP4-gateup) o 37,9 GB (BFP8) de pesos empaquetados, distribuidos entre los chips segun TP.
- GPU recomendadas: no disponible; el modelo esta orientado a NPUs Tensix, no a GPUs.
- Compatibilidad con GPU consumer: no disponible; no esta disenado para RTX 4090 ni similares. Tras desempaquetar a BF16, el uso en GPU requeriria recursos muy superiores a 62 GB de repo.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`, commit `fd4b99b`) para ejecucion en Tensix; `python -m tensix_bfp.packed unpack` para convertir a BF16 y usar en Transformers; stack `tt-metal`, `ttnn`, `tt-forge`.
- Latencia y throughput: segun la tabla de benchmarks, entre 22,92 y 40,03 tok/s en generacion sostenida segun variante y numero de chips; pp512 entre 598,22 y 1.216,98 tok/s.
- Consumo: 153,2-274,3 W y 5,693-7,920 J/tok en las configuraciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs BFP4-gateup (este repo) | 31B | no disponible | 94,97 % top-1 vs BF16; 27,73 tok/s sostenido en TP2 | Apache 2.0 | Hugging Face, 0 descargas |
| Xylolabs BFP8 (este repo) | 31B | no disponible | 98,67 % top-1 vs BF16; 23,52 tok/s sostenido en TP2 | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B | no disponible | referencia BF16 del paquete | no disponible en la informacion | Hugging Face |
| Gemma 4 31B-it sin cuantizar | 31B | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete de pesos especifico para Tenstorrent Tensix; no es ejecutable directamente en GPU ni en CPU sin desempaquetar a BF16.
- La variante BFP4-gateup pierde fidelidad frente a BF16 (KL 0,02360, top-1 94,97 %), lo que puede afectar tareas sensibles a precision; BFP8 es mas fiel pero ocupa 37,9 GB.
- El contexto maximo documentado en las pruebas es `max_seq=4224`; la longitud de contexto oficial del modelo base no aparece en la model card.
- Los idiomas evaluados se limitan a ingles y coreano; el soporte multilingue completo no esta documentado.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 del paquete; deben revisarse los terminos del modelo base `google/gemma-4-31B-it-qat-q4_0-unquantized` para uso comercial, ya que no se detallan aqui.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni soporte de la comunidad.
- Los cambios respecto al modelo base se documentan en `NOTICE`, no en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` (Apache 2.0) y `NOTICE` dentro del repositorio de Hugging Face
