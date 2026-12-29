# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, empaquetada por Xylolabs como tiles Tensix con precisiones block-floating-point (BFP) para aceleradores Tenstorrent Wormhole y Blackhole. El objetivo no es un modelo nuevo, sino una distribucion de pesos ya cuantizados y en formato nativo de TT-Metal/TT-NN, de modo que un desarrollador con hardware Tenstorrent pueda ejecutar el modelo sin pasar por un proceso de conversion propio.

El repositorio ofrece dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`, 6,269 GB empaquetados) y `bfp8-packed/` (atencion y MLP en `bfloat8_b`, 9,121 GB). El modelo base Qwen2.5-7B es un transformer decoder-only de 7.000 millones de parametros, orientado a generacion de texto, codigo y razonamiento en ingles, con licencia Apache 2.0.

Su relevancia actual es de nicho pero clara: permite evaluar Qwen2.5-7B sobre NPUs Tensix con metricas de rendimiento y consumo energetico publicadas, algo poco habitual en el ecosistema abierto, donde la mayoria de cuantizaciones apuntan a GPU NVIDIA o a CPU via llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B), pesos cuantizados en tiles Tensix (BFP) |
| Parametros totales | 7B (modelo base Qwen2.5-7B; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` resto) |
| Idiomas soportados | en (segun etiqueta del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); opcion de desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer decoder-only de 7B parametros entrenado por Alibaba Qwen. La contribucion de este repositorio es exclusivamente de cuantizacion y empaquetado: los pesos se convierten a formatos block-floating-point (`bfloat4_b` y `bfloat8_b`) mediante el pipeline `tensix-bfp-gptq` de Xylolabs y se almacenan como tiles Tensix listos para TT-NN, con una precision distinta por carpeta.

No se detalla en la model card el proceso de calibracion, el dataset usado para la cuantizacion ni si hubo tecnicas de recuperacion de precision. Si se publica una metrica de fidelidad frente al modelo en BF16: la divergencia KL media sobre 8.184 posiciones (WikiText-2 test y Wikipedia en coreano) es de 0,05152 para BFP4 y de 0,00133 para BFP8. La verificacion greedy-32 frente a `transformers` reporta coincidencia de 32/32 tokens en 1 chip y TP4, y 31+1/32 en TP2, con PCC minimo por capa >= 0,999806.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-7B.
- Razonamiento, codigo y matematicas: capacidades del modelo base Qwen2.5-7B, no verificadas de forma independiente en esta cuantizacion.
- Ejecucion sobre NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels` (etiqueta `tt-forge` en el repo).
- Decodificacion trazada (traced decode) con soporte de tensor parallelism TP2 y TP4 sobre Blackhole (`FABRIC_1D_RING`).
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B no es multimodal).

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de Qwen2.5-7B en Wormhole o Blackhole usando `tensix-runner` con los pesos ya empaquetados, evitando el trabajo de conversion desde safetensors originales.
- Evaluacion de eficiencia energetica: comparar BFP4 y BFP8 con las cifras publicadas (1,206 J/tok en BFP4 a 1 chip frente a 1,686 J/tok en BFP8) para decidir la precision en un despliegue con limite de potencia (180 W por placa en Blackhole p300c).
- Escalado multi-chip: servir el modelo en configuracion TP4 para prefill a 9.194 tok/s y decode a 98,56 tok/s (tg128), adecuado para cargas de generacion con varios usuarios concurrentes.
- Prototipado de agentes de codigo: usar el modelo como backend de un agente local en ingles, aprovechando la coincidencia greedy-32 con `transformers` para validar que la cuantizacion no rompe el comportamiento.
- Generacion de texto en entornos edge con NPU dedicada: despliegue de bajo consumo (70,3 W a 1 chip en BFP4) para tareas de resumen o clasificacion en ingles.
- Investigacion en cuantizacion BFP: usar el par BFP4/BFP8 con su KL publicado como linea base para estudiar el impacto de `bfloat4_b` en capas MLP frente a atencion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Fidelidad frente a BF16 (KL media sobre 8.184 posiciones, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,05152 |
| `bfp8-packed/` | 9,121 | 0,00133 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c con limite de 180 W por placa).
- Un solo chip ejecuta `bfp4-packed/` (6,269 GB) y `bfp8-packed/` (9,121 GB); no se indica VRAM porque no es un modelo para GPU.
- Escalado horizontal: TP2 y TP4 sobre Blackhole con `FABRIC_1D_RING`; TP4 llega a 214,7 W en BFP4 y 229,8 W en BFP8.
- Despliegue: `tensix-runner` (v0.4.0) con `tensix-kernels`; la primera ejecucion compila kernels y es mas lenta.
- Descarga: `hf download Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Desempaquetado a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No disponible: requisitos para GPU consumer, vLLM, llama.cpp, Ollama o TGI. La cuantizacion BFP en tiles Tensix no es portable a esos runtimes sin conversion previa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | BFP4: 6,269 GB, KL 0,05152; BFP8: 9,121 GB, KL 0,00133 |
| Qwen/Qwen2.5-7B (base) | 7B | no disponible en esta ficha | Apache 2.0 | GPU/CPU via transformers, vLLM, llama.cpp | Pesos BF16 originales; sin empaquetado Tensix |
| Cuantizaciones GGUF de Qwen2.5-7B (p. ej. Q4_K_M) | 7B | no disponible | Apache 2.0 | CPU y GPU consumer | Orientadas a llama.cpp/Ollama; no ejecutan en NPU Tensix |
| Otros modelos 7B en NPU (p. ej. Llama 3.1 8B en Tenstorrent) | 8B | no disponible | Llama Community License | Tenstorrent | Licencia mas restrictiva que Apache 2.0 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de tareas (MMLU, HumanEval) entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de solo texto y etiquetado unicamente en ingles; el rendimiento en castellano no esta verificado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05152 frente a BF16, notablemente mayor que la de BFP8 (0,00133); puede degradar tareas sensibles a precision como matematicas o codigo.
- Riesgo de alucinacion heredado de Qwen2.5-7B; no se han publicado evaluaciones independientes de esta cuantizacion.
- Los pesos estan empaquetados como tiles Tensix y no son directamente cargables en transformers, vLLM o llama.cpp sin desempaquetado a BF16.
- Requiere `tensix-runner` v0.4.0 y `tensix-kernels`; la primera ejecucion compila kernels y anade latencia.
- Las cifras de rendimiento son de batch 1 con decode trazado y MTP desactivado; no representan cargas con batching alto.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; el uso comercial esta permitido, pero conviene revisar el `NOTICE` por obligaciones de atribucion.
- El recuento de parametros del repo figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
