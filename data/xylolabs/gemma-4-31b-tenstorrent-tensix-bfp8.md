# Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8` es una cuantizacion de `google/gemma-4-31B` empaquetada en el formato de tiles de Tenstorrent Tensix, preparada por Xylolabs para ejecutarse en aceleradores NPU Wormhole y Blackhole mediante el runtime `tensix-runner`. El modelo conserva la modalidad image-text-to-text del modelo base, aunque la torre de vision todavia no se ejecuta en dispositivo segun la documentacion del autor.

La relevancia tecnica reside en el uso de block floating point (`bfloat8_b` y `bfloat4_b`) con empaquetado en tiles Tensix, una tecnica que permite reducir el peso del modelo a 37,941 GB (BFP8) o 27,537 GB (BFP4) frente a los 58,7 GB del repositorio completo, con una divergencia media de KL respecto a BF16 de 0,00154 (BFP8) y 0,02813 (BFP4) medida sobre 8.184 posiciones de texto en ingles y coreano.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., distribuida bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), cuantizado en block floating point (Tensix tiles) |
| Parametros totales | No disponible (el recuento de parametros del repo figura sin verificar; el nombre indica 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4); capas MLP y atencion cuantizadas, resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); desempaquetables a grid BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada de `google/gemma-4-31B`, cuyo informe tecnico es el arXiv 2607.02770 ("Gemma 4 Technical Report"). Xylolabs aplica cuantizacion en formato block floating point sobre las capas de atencion y MLP, manteniendo el resto en bf16, y reempaqueta los tensores en el layout de tiles Tensix que esperan los NPU Wormhole y Blackhole. La carpeta BFP8 cuantiza atencion y MLP a `bfloat8_b`; la BFP4 lleva el MLP a `bfloat4_b` y la atencion a `bfloat8_b`.

No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento exacto de calibracion de la cuantizacion. La calidad de la cuantizacion se evalua mediante divergencia KL respecto a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. El autor menciona que las mediciones de rendimiento se hicieron sin MTP (multi-token prediction) y con decodificacion trazada.

## Capacidades

- Generacion de texto autoregresiva en modo pretrained (continua texto; no incluye plantilla de chat).
- Modalidad image-text-to-text declarada en el pipeline, aunque la torre de vision no se ejecuta en dispositivo segun la model card.
- Razonamiento, codigo y matematicas heredados del modelo base Gemma 4 (no se detallan capacidades especificas en la informacion disponible).
- Soporte multilingue limitado a lo evaluado: ingles y coreano en la medicion de KL.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado a safetensors BF16 para su uso en Transformers.
- No se documenta soporte de tool calling, function calling ni modo agente.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: despliegue de generacion de texto sobre Blackhole (TT-QuietBox 2) usando `tensix-runner`, aprovechando el prefill de 1.232 tok/s (BFP8) o 1.079 tok/s (BFP4) para prompts de 512 tokens.
- Evaluacion de cuantizacion block floating point: uso del modelo como referencia para estudiar el impacto de BFP8 frente a BFP4 en calidad (KL 0,00154 vs 0,02813) y en consumo energetico (128,7 W vs 71,7 W en decodificacion).
- Prototipado de pipelines de inferencia en hardware no-GPU: integracion en entornos con NPU Wormhole o Blackhole donde no hay GPU disponible, con decodificacion de 12,2 tok/s (BFP8) o 9,8 tok/s (BFP4) a batch 1.
- Investigacion en formatos Tensix: uso de los pesos empaquetados para desarrollar o validar kernels `tt-metal`/`ttnn` y el runtime `tensix-runner`.
- Generacion de texto en continuacion (completion) para tareas de lenguaje en ingles y coreano, dado que el modelo es pretrained sin plantilla de chat.
- Benchmarking de hardware: comparacion de throughput y potencia entre BFP8 y BFP4 sobre Blackhole p300c con tensor parallelism de dos chips.
- Conversión y validacion de formatos: desempaquetado a grid BF16 con `python -m tensix_bfp.packed unpack` para inspeccionar o reutilizar los pesos en Transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, placa p300c, batch 1, decodificacion trazada, sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Cuantizacion | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 | 1.079 | 474,5 | 9,8 | 9,4 | 71,7 | 0,02813 |
| BFP8 | 1.232 | 415,5 | 12,2 | 11,6 | 128,7 | 0,00154 |

La KL se mide sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole. Las mediciones se realizaron en una placa p300c de Blackhole (TT-QuietBox 2).
- BFP8: dos chips en tensor parallel; tamano de la carpeta empaquetada 37,941 GB.
- BFP4: un chip de la placa p300c; tamano de la carpeta empaquetada 27,537 GB.
- Repositorio completo: 58,7 GB.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.) ni en A100/H100.
- Despliegue: `tensix-runner` (`e4361257` o posterior; mediciones con commits `5fd3503` y `70287df`), TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.
- Alternativa de uso en Transformers: desempaquetado a grid BF16 con `tensix_bfp.packed`.
- Latencia y throughput: primer token en 415,5 ms (BFP8) y 474,5 ms (BFP4) para prompt de 512 tokens; decode de 12,2 y 9,8 tok/s respectivamente a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8 | No disponible (nombre indica 31B) | No disponible | Tensix tiles, NPU Wormhole/Blackhole | Apache 2.0 | Hugging Face |
| google/gemma-4-31B (base) | No disponible | No disponible | Safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Xylolabs BFP4 (misma familia) | No disponible | No disponible | Tensix tiles, 27,537 GB | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo pretrained sin plantilla de chat: no esta disenado para instrucciones conversacionales directas.
- La torre de vision no se ejecuta en dispositivo; las mediciones son solo con prompts de texto.
- Idiomas evaluados limitados a ingles y coreano; el resto no esta documentado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02813 frente a BF16, notablemente mayor que BFP8 (0,00154); puede degradar la calidad en tareas sensibles.
- El modelo solo se ha validado en NPU Tenstorrent; no hay garantias de funcionamiento en GPU consumer ni en A100/H100.
- El recuento de parametros del repositorio figura sin verificar; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere versiones concretas del runtime (`tensix-runner` `e4361257` o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0), lo que limita la portabilidad.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio del modelo)
