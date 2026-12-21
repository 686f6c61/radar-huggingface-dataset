# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, empaquetada por Xylolabs con pesos en formato block floating point (`bfloat4_b` y `bfloat8_b`) disenados especificamente para la arquitectura Tensix de Tenstorrent. El modelo original es un transformer causal denso de 8.200 millones de parametros (6.950 millones sin embeddings) con 36 capas y una ventana de contexto de 32.768 tokens.

La relevancia de esta ficha radica en que permite ejecutar un LLM de 8B en hardware acelerador no-GPU (Tenstorrent Blackhole, por ejemplo en configuraciones TT-QuietBox 2 de 1, 2 o 4 chips) mediante la libreria `tensix-runner`, con pesos empaquetados que reducen el tamano en disco a 6,4 GB (BFP4) o 9,9 GB (BFP8) frente a los ~16 GB en BF16. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El modelo base Qwen3-8B-Base fue preentrenado sobre 36 billones de tokens en 119 idiomas con un pipeline de tres etapas (lenguaje general, razonamiento STEM/codigo y extension de contexto hasta 32k). Esta variante cuantizada conserva la licencia Apache 2.0 y esta pensada para despliegue en inferencia en hardware Tensix, no para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); atencion y MLP cuantizados, resto en BF16 |
| Idiomas soportados | 119 idiomas en el modelo base (no se detalla lista en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`), descomprimibles a BF16 con `tensix_bfp.packed unpack` |
| Numero de capas | 36 |
| Tamano en disco | 6,404 GB (BFP4) / 9,877 GB (BFP8) empaquetados |
| Libreria de inferencia | `transformers` (formato base) y `tensix-runner` (formato Tensix) |
| Tamano del repo | 13,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer causal denso con 36 capas, 32 cabezas de atencion para queries y 8 para key/value (GQA), y normalizacion qk layernorm. El preentrenamiento se realizo en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera centrada en modelado de lenguaje y conocimiento general, la segunda en razonamiento STEM, codigo y logica, y la tercera en extension de contexto hasta 32k tokens. El ajuste de hiperparametros se guio por estudios de scaling law especificos para modelos densos y MoE.

La cuantizacion de Xylolabs aplica block floating point `bfloat4_b` o `bfloat8_b` a las matrices de atencion y MLP, manteniendo el resto de tensores en BF16. Segun la model card, la divergencia media en KL frente al modelo original es de 0,04163 para BFP4 y 0,00161 para BFP8, medida sobre 8.184 posiciones de texto plano en ingles y coreano. La decodificacion greedy reproduce exactamente la salida de Transformers en 32 de 32 casos, con un PCC minimo por capa de 0,999956. Los pesos empaquetados se descomprimen a BF16 mediante la herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto autoregresiva en modo causal, con contexto de hasta 32.768 tokens.
- Razonamiento, conocimiento general, matematicas y generacion de codigo (capacidades heredadas del modelo base Qwen3-8B-Base).
- Soporte multilingue en 119 idiomas segun la documentacion del modelo base.
- Inferencia en hardware Tenstorrent Tensix (Blackhole) mediante `tensix-runner`, con soporte de tensor paralelismo TP2 y TP4 y topologia `FABRIC_1D_RING`.
- Empaquetado y descomprimido de pesos BFP4/BFP8 a BF16 para interoperabilidad con `transformers`.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni agentes multi-paso en esta variante cuantizada; son capacidades del modelo base que no se detallan aqui.
- No se documenta decodificacion especulativa ni MTP (multi-token prediction) activado: la model card indica explicitamente "MTP off" en las mediciones.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo se ejecuta sobre chips Blackhole (TT-QuietBox 2 de 1, 2 o 4 chips) con `tensix-runner`, ofreciendo una alternativa a GPU para despliegue de LLMs de 8B en entornos con hardware Tensix disponible.
- Prototipado de pipelines de cuantizacion BFP: los dos directorios (`bfp4-packed/` y `bfp8-packed/`) permiten comparar el compromiso entre calidad (KL 0,04163 vs 0,00161) y tamano en disco (6,4 GB vs 9,9 GB) antes de fijar una configuracion de produccion.
- Evaluacion de hardware Tensix en laboratorio: las mediciones de throughput (pp512, tg128, steady) y energia (J/tok) permiten caracterizar el rendimiento del acelerador con un modelo de referencia reproducible.
- Generacion de texto en ingles y coreano: la validacion de KL se realizo sobre texto plano en estos dos idiomas, por lo que son los escenarios con calidad verificada.
- Fine-tuning posterior en BF16: tras descomprimir con `tensix_bfp.packed unpack`, los pesos pueden cargarse en `transformers` para ajuste o evaluacion con el ecosistema Hugging Face.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 (6,4 GB empaquetados) reduce la huella frente a BF16 (~16 GB), util en nodos con memoria limitada.
- Base para cuantizaciones adicionales: al ser un checkpoint Apache 2.0 con pesos descomprimibles, sirve como punto de partida para otras tecnicas de compresion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Calidad de cuantizacion (KL medio sobre 8.184 posiciones de texto plano en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 6,404 GB | 0,04163 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 9,877 GB | 0,00161 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite al blog y al informe tecnico de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual, ya que esta variante esta pensada para hardware Tenstorrent Tensix, no para GPU. Como referencia, los pesos empaquetados ocupan 6,404 GB (BFP4) o 9,877 GB (BFP8), y el repo completo 13,8 GB.
- GPU recomendadas: no disponible para esta variante; el modelo base Qwen3-8B-Base en BF16 requiere aproximadamente 16 GB de VRAM, por lo que cabria en RTX 4090 (24 GB), A100 y H100, pero esta ficha no documenta despliegue en GPU.
- Hardware objetivo: Tenstorrent Blackhole `p300c` en configuraciones de 1, 2 o 4 chips (TT-QuietBox 2), con `ttnn 0.83.0`.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) para inferencia en Tensix; `transformers` (>= 4.51.0) para el modelo base; `tensix-bfp-gptq` para descomprimir pesos a BF16.
- Latencia y throughput: segun la tabla de benchmarks, en 1 chip BFP4 se obtienen 3.960,52 tok/s en prefill (pp512) y 75,26 tok/s en generacion (tg128 d0), con 83,9 W y 1,034 J/tok. En 2 chips BFP4 se alcanzan 106,51 tok/s en tg128 d0. En BFP8, 1 chip da 50,73 tok/s en tg128 d0.
- Consumo: entre 83,9 W (1 chip BFP4) y 246,0 W (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 (esta ficha) | 8,2B | 32.768 | Apache 2.0 | Tenstorrent Tensix (Blackhole) | Hugging Face, repo 13,8 GB |
| Qwen/Qwen3-8B-Base (original) | 8,2B | 32.768 | Apache 2.0 | GPU (BF16) | Hugging Face |
| Qwen3-8B (instruct) | 8,2B | 32.768 | Apache 2.0 | GPU | Hugging Face |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8,2B | 32.768 | Apache 2.0 | GPU / CPU | Hugging Face (comunidad) |

La comparativa se limita al ecosistema Qwen3-8B porque la informacion disponible no incluye datos de modelos de otros fabricantes. La diferencia clave de esta variante es el formato BFP para Tensix y la disponibilidad de metricas de rendimiento en Blackhole; frente al original, sacrifica algo de calidad (KL 0,00161 en BFP8 y 0,04163 en BFP4) a cambio de menor tamano y ejecucion en hardware no-GPU.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente al modelo base (KL 0,04163), mayor que BFP8 (0,00161); para tareas sensibles a la precision conviene usar la variante BFP8.
- La evaluacion de calidad se limita a 8.184 posiciones de texto plano en ingles y coreano; no hay validacion publicada en otros idiomas ni en tareas de codigo o matematicas.
- El modelo es un checkpoint base (no instruct), por lo que no esta alineado para seguir instrucciones ni para uso conversacional directo sin ajuste posterior.
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes; estas capacidades del Qwen3 instruct no estan verificadas en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Requiere `tensix-runner` (>= ce67aea) y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- El modelo base puede presentar sesgos y alucinaciones propios de un LLM preentrenado de 8B; no hay evaluaciones de sesgo publicadas en la informacion disponible.
- El contexto maximo es de 32.768 tokens; no se documenta extension via RoPE scaling en esta variante.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico (arXiv): https://arxiv.org/abs/2505.09388
