# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix es una version cuantizada en formato block floating point (BFP) del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la naturaleza de base preentrenada del original: no es un modelo de chat, sino un modelo de continuacion de texto con 4.000 millones de parametros y soporte para ingles y chino.

La relevancia de esta publicacion radica en que traslada un modelo de 4B a hardware de aceleracion no-GPU mediante cuantizacion en bloque (bfloat4_b y bfloat8_b) compatible con las pilas tt-metal y ttnn. El repositorio ofrece dos variantes empaquetadas (BFP4 y BFP8) con metricas de divergencia KL frente a BF16, ademas de una comparativa con una cuantizacion GGUF Q4_K_M para llama.cpp, lo que permite evaluar el coste de precision frente al rendimiento en silicio Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base; detalles especificos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (BFP4), bfloat8_b (BFP8); el resto de capas en bf16. Tambien disponible Q4_K_M en GGUF (repo separado) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`), mas GGUF en repo hermano |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base XHToken/Spark-X2.6-4B-Base, un transformer decoder-only de 4.000 millones de parametros preentrenado para continuacion de texto. Esta publicacion no entrena un modelo nuevo: aplica cuantizacion block floating point sobre las capas de MLP y atencion, dejando el resto en bf16, y empaqueta los pesos para su ejecucion en NPU Tensix mediante tt-metal y ttnn.

La cuantizacion se evalua con divergencia KL frente a la referencia BF16 sobre 8.188 posiciones de texto en ingles y coreano. Los valores publicados son 0,03158 para BFP4, 0,00029 para BFP8 y 0,02702 para la variante Q4_K_M de llama.cpp. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, no instruct).
- Razonamiento y generacion de codigo limitados a lo aprendido en el preentrenamiento del modelo base.
- Capacidades multilingues en ingles y chino.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de tool calling, function calling, agentes o vision.
- Ejecucion optimizada en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en Wormhole y Blackhole con `tensix-runner`, lo que permite desplegar un LLM de 4B en aceleradores no-GPU con bajo consumo (58,2 W medidos en Blackhole p300c).
- Evaluacion de cuantizacion en silicio: las metricas KL frente a BF16 y las cifras de throughput permiten comparar BFP4, BFP8 y Q4_K_M en condiciones reales de produccion.
- Prototipado de pipelines de continuacion de texto en ingles o chino en entornos con NPU Tenstorrent, aprovechando la licencia Apache 2.0.
- Investigacion en cuantizacion block floating point: el repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) y datos de KL que sirven de referencia para estudiar el impacto de bfloat4_b y bfloat8_b.
- Benchmarking de rendimiento en Blackhole p300c: las cifras de pp512 (3.963,73 tok/s) y tg128 (45,42 tok/s) permiten dimensionar despliegues de un solo chip.
- Base para fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste en tareas especificas antes de volver a cuantizar.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` del 2026-12-21, `tensix-kernels` del 2026-12-20, decodificacion trazada de un solo usuario, mediana de 3 ejecuciones, coincidencia exacta 32/32 entre eager y trazado en modo greedy):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 3.963,73 | 45,42 | 43,73 | 48,27 | 58,2 W | 1,206 J/tok |

Metricas de fidelidad frente a BF16 (KL sobre 8.188 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---:|---:|
| BFP4 (`bfp4/`) | 2,798 | 0,03158 |
| BFP8 (`bfp8/`) | 4,685 | 0,00029 |
| Q4_K_M (llama.cpp) | 2,600 | 0,02702 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano de pesos: BFP4 ocupa 2,798 GB empaquetados; BFP8, 4,685 GB; Q4_K_M, 2,600 GB. El repositorio completo ocupa 16,4 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (medido en Blackhole p300c, QuietBox 2).
- No esta pensado para GPU consumer: es una cuantizacion especifica para Tensix, no para CUDA.
- Despliegue: `tensix-runner` (v0.2.0 o superior) con tt-metal y ttnn. La variante Q4_K_M se ejecuta con llama.cpp.
- Rendimiento medido en un chip Blackhole p300c: 3.963,73 tok/s en prefill (pp512) y 45,42 tok/s en generacion (tg128 d0), con 58,2 W y 1,206 J/tok.
- Latencia y throughput en otras configuraciones (multi-chip, Wormhole) no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix (BFP8) | 4B | No disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | safetensors BFP |
| Spark-X2.6-4B-Base-GGUF (Q4_K_M) | 4B | No disponible | Apache 2.0 | CPU/GPU via llama.cpp | GGUF |
| XHToken/Spark-X2.6-4B-Base (BF16) | 4B | No disponible | Apache 2.0 | GPU generica | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de 4B (por ejemplo, familias Llama, Qwen o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta ajustado para instrucciones ni para chat, por lo que su uso directo en conversacion requerira fine-tuning o prompting especifico.
- Solo soporta ingles y chino; el resto de idiomas no esta garantizado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03158 frente a BF16, mayor que la de BFP8 (0,00029); en tareas sensibles a la precision conviene usar BFP8.
- Las metricas KL se calcularon sobre 8.188 posiciones de ingles y coreano, no sobre chino, por lo que la fidelidad en chino no esta verificada.
- Riesgo de alucinacion inherente a un modelo base de 4B sin ajuste por preferencias.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El despliegue esta limitado al ecosistema `tensix-runner` y tt-metal; no hay soporte documentado para vLLM, TGI u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-tenstorrent-tensix/
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
