# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 es una cuantizacion de Qwen2.5-7B-Instruct-1M, el modelo instructivo de Qwen de 7.000 millones de parametros con ventana de contexto de 1M tokens, empaquetada especificamente para aceleradores Tenstorrent Tensix mediante el formato elaborado por Xylolabs. La cuantizacion emplea block floating point (BFP): los bloques MLP se almacenan en bfloat4_b y los bloques de atencion en bfloat8_b, mientras el resto de tensores mantiene precision bf16. La implementacion sigue la especificacion del hardware Tensix, con tiles de 32x32 y metadatos de empaquetado (tensix_pack.json, quant4.json).

El modelo resuelve el despliegue de inferencia de un LLM de 7B en NPU Tenstorrent (Blackhole, Wormhole) sin depender de GPUs NVIDIA. Segun la model card, la variante BFP4 ocupa 6,269 GB empaquetada frente a 9,121 GB de la variante BFP8, con una divergencia media KL respecto a BF16 de 0,03451 frente a 0,00154. En un chip Blackhole p300c y con tensix-runner v0.2.0 o posterior, la variante BFP4 alcanza 4.309 tok/s en prefill (pp512), 59,07 tok/s de decode (tg128, d0) y 59,61 tok/s (tg512), con 75,9 W de consumo y 1,273 J/tok. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (segun el modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | Block floating point: bfloat4_b en MLP y bfloat8_b en atencion (variante BFP4); bfloat8_b en MLP y atencion (variante BFP8); resto de tensores en bf16 |
| Idiomas soportados | Inglés (en) segun la model card; el modelo base soporta ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles 32x32 de Tensix (bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-7B-Instruct-1M: un transformer decoder-only con atencion estándar y ventana de 1M tokens. Xylolabs no ha publicado datos de entrenamiento propios: este repositorio es una cuantizacion post-entrenamiento (GPTQ, segun el nombre del repositorio asociado tensix-bfp-gptq) del checkpoint base, cuyo proceso de entrenamiento y ajuste RLHF/DPO corresponde a Qwen.

La innovacion reside en el formato de cuantizacion orientado a Tensix: los tensores se almacenan como tiles de 32x32 empaquetados, con bloques MLP en bfloat4_b y atencion en bfloat8_b, y el resto en bf16. La variante BFP4 presenta una KL media de 0,03451 frente a BF16 (medida sobre 16.184 posiciones de texto en inglés y coreano: WikiText-2 test y Wikipedia en coreano), mientras BFP8 baja hasta 0,00154. El runner que carga estos pesos (tensix-runner v0.2.0 o posterior) implementa Dual-Chunk Attention y soporta ejecucion trazada, con coincidencia exacta greedy 32/32 entre eager y trazado en las pruebas publicadas. Los pesos pueden desempaquetarse a BF16 con tensix-bfp-gptq.

## Capacidades
- Generacion de texto en ingles (idioma declarado en la model card) y, por herencia del base, chino.
- Razonamiento, generacion de codigo y matematicas propias del checkpoint instructivo Qwen2.5-7B-Instruct-1M.
- Ventana de contexto de 1M tokens, segun el modelo base, que permite tareas de contexto muy largo.
- Pipeline de text-generation en transformers (etiqueta del repositorio).
- Cuantizacion por bloques para NPU Tenstorrent (bfloat4_b / bfloat8_b).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta model card.

## Casos de uso
- Inferencia de LLM 7B en NPU Tenstorrent: despliegue en Blackhole p300c o Wormhole para entornos que ya disponen de hardware Tenstorrent y desean ejecutar un modelo instructivo sin GPU NVIDIA.
- Clasificacion y generacion a bajo consumo: con 75,9 W de vatios de placa y 1,273 J/tok medidos en Blackhole, el modelo encaja en quioscos, edge compute y enclaves con presupuesto energetico restringido.
- Procesamiento de documentos largos: la ventana de 1M tokens del base permite resumir, indexar y responder preguntas sobre libros, contratos o expedientes completos en una sola pasada.
- Asistentes en ingles para soporte técnico: el checkpoint instructivo Qwen2.5 ofrece generacion de respuestas multi-turno; la variante BFP4 reduce el espacio de weights a 6,269 GB empaquetados.
- Evaluacion experimental de cuantizacion BFP: investigadores pueden comparar BFP4 (KL 0,03451) frente a BFP8 (KL 0,00154) en la misma familia de pesos y validar el impacto de block floating point en clasificacion de textos en ingles y coreano.
- Prototipado en CI/CD: tensix-runner expone un comando de uso (`tensix-runner run ... --trace`) adecuado para pruebas de regresion trazadas en pipelines locales.

## Benchmarks y rendimiento
La model card no publica resultados de MMLU, HumanEval ni GSM8K. Si detalla metricas de fidelidad de cuantizacion y rendimiento de inferencia en Blackhole p300c (QuietBox 2, tensix-runner de 2026-12-21, mediana de 3 ejecuciones):

| Metrica | bfp4-packed (1 chip) | bfp4-packed (2 chips) |
| --- | ---: | ---: |
| Tamano empaquetado (GB) | 6,269 | 6,269 |
| KL media a BF16 | 0,03451 | 0,03451 |
| pp512 (tok/s) | 4.309,19 | 7.087,96 |
| tg128 d0 (tok/s) | 59,07 | 77,72 |
| tg128 d4096 (tok/s) | 54,72 | 70,91 |
| tg512 (tok/s) | 59,61 | No disponible |
| Consumo | 75,9 W | No disponible |
| Energia | 1,273 J/tok | No disponible |

Comparacion interna de fidelidad: BFP8 (9,121 GB empaquetados) obtiene KL media de 0,00154 frente a BF16.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole y Wormhole referenciados como marcas; el benchmark usa Blackhole p300c).
- Tamano de pesos: 6,269 GB empaquetados en BFP4; 9,121 GB en BFP8. No se ha medido VRAM de GPU en esta ficha.
- GPU NVIDIA no es el destino de estos pesos: el formato 32x32 empaquetado de Tensix no es el formato de CUDA, y la model card indica que la carga se realiza mediante tensix-runner o tras desempaquetar a BF16 con tensix-bfp-gptq.
- Despliegue: tensix-runner v0.2.0 o posterior (cmd `tensix-runner run`), o transformacion a BF16 para entornos estandar.
- Memoria recomendada: al menos 6,269 GB en la NPU para BFP4; la documentacion no detalla requisitos de sistema adicionales.
- Latencia y throughput publicados: pp512 4.309,19 tok/s; tg128 59,07 tok/s (d0) y 54,72 tok/s (d4096); tg512 59,61 tok/s en un chip. Con dos chips: pp512 7.087,96 tok/s y tg128 77,72 tok/s (d0).
- Eficiencia: 75,9 W y 1,273 J/tok en Blackhole p300c para BFP4 a un chip.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 | 7B | 1M | Tensix BFP4/BFP8 (safetensors) | Apache 2.0 | Cuantizacion especifica para Tensix; descargas 23, likes 0 |
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (BFP8) | 7B | 1M | Tensix BFP8 | Apache 2.0 | 9,121 GB empaquetados; KL 0,00154; mas fiel, mas pesado |
| Qwen/Qwen2.5-7B-Instruct-1M (base BF16) | 7B | 1M | safetensors BF16 | Apache 2.0 | Checkpoint original sin cuantizar |
| Otros formatos de cuantizacion (GPTQ, AWQ, GGUF) del mismo base | 7B | 1M | varios | Apache 2.0 | No evaluados en esta model card; no disponible |

## Limitaciones y advertencias
- Solo es compatible con hardware Tensix empaquetado (32x32 tiles) o con el flujo de desempaquetado que ofrece tensix-bfp-gptq; no es un checkpoint estandar de transformers.
- El idioma declarado es solo ingles, aunque el base soporta chino; otras lenguas pueden degradarse.
- Riesgo de alucinacion del checkpoint instructivo Qwen2.5-7B, sin mitigaciones documentadas en la model card.
- La cuantizacion BFP4 introduce una divergencia media KL de 0,03451 respecto a BF16, aproximadamente 22 veces mayor que BFP8 (0,00154); puede afectar a tareas sensibles a precision.
- Las metricas de rendimiento se han medido en un entorno concreto (QuietBox 2, tensix-runner 2026-12-21, universo de 3 ejecuciones); la variabilidad real en otras configuraciones no se documenta.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas pertenecen a su titular.
- Uso comercial permitido por Apache 2.0, respetando los terminos de atribucion del modelo base y los derechos de marca.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
