# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion de Qwen2.5-7B desarrollada por Xylolabs, empaquetada como tiles Tensix en bloque para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo base es Qwen/Qwen2.5-7B, un transformer decoder-only de 7.000 millones de parametros con licencia Apache 2.0 y contexto nativo de 131.072 tokens (segun el modelo original). El repositorio ofrece dos variantes: BFP4 (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`) y BFP8 (MLP y atencion en `bfloat8_b`, resto en `bf16`).

La relevancia de esta ficha radica en que no es una cuantizacion generica para GPU, sino un formato especifico para el ecosistema software de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`), lo que permite desplegar un modelo de 7B en hardware NPU alternativo a NVIDIA, con medidas de rendimiento y consumo publicadas. Los pesos se empaquetan con la herramienta `tensix-bfp-gptq` y se ejecutan con `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B), cuantizacion en bloque (block floating point) |
| Parametros totales | No verificado en la ficha del repo (el modelo base Qwen2.5-7B tiene 7.615 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card (base Qwen2.5-7B: 131.072 tokens) |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`; BFP8: MLP y atencion `bfloat8_b`, resto `bf16` |
| Idiomas soportados | Ingles (segun `language: [en]` de la card; el base soporta multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ) del modelo Qwen2.5-7B. Xylolabs aplica block floating point (BFP) con granularidad de bloque: los parametros de la MLP se representan en `bfloat4_b` en la variante BFP4, mientras que la atencion usa `bfloat8_b` y los modulos no cuantizados (embeddings, layernorms, etc.) permanecen en `bf16`. Los pesos se reempaquetan en tiles nativos de Tensix para minimizar conversiones en tiempo de ejecucion sobre `ttnn`.

No se detalla en la model card el numero de tokens de entrenamiento del modelo base ni el proceso de RLHF/DPO de Qwen2.5. La cuantizacion mantiene una fidelidad medida frente al modelo BF16: la divergencia KL media es 0.05152 para BFP4 y 0.00133 para BFP8, evaluada sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. En Blackhole, la decodificacion greedy del BFP4 coincide con transformers (32/32 tokens en 1 chip y TP4; 31+1/32 en TP2), con PCC por capa >= 0.999806.

## Capacidades

- Generacion de texto autoregresiva en ingles (heredada del modelo base).
- Razonamiento, codigo y matematicas (capacidades del Qwen2.5-7B original; no evaluadas de forma especifica en la card de la cuantizacion).
- Soporte de tool calling y function calling de Qwen2.5 (segun el modelo base; no verificado tras la cuantizacion).
- Razonamiento multi-paso y uso en agentes (heredado del base).
- Capacidades multilingues del base limitadas en la practica por la cuantizacion en idioma ingles (el autor solo declara `en`).
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole mediante `ttnn`/`tensix-runner`.
- Desempaquetado a BF16 para verificacion o uso fuera de NPU con `tensix-bfp-gptq`.

## Casos de uso

- Despliegue en hardware no NVIDIA: ejecutar un LLM de 7B en Tenstorrent Blackhole (TT-QuietBox 2) sin cedula de GPU; la variante BFP4 cabe en 1 chip con 58,27 tok/s sostenidos a 70 W.
- Inferencia de bajo consumo energetico: 1,206 J/token en BFP4 a 1 chip, util en entornos con presupuesto termico o electrico ajustado.
- Servicio de generacion de texto en ingles con prefill rapido: 4.296 tok/s en pp512 con 1 chip; escala a 9.194 tok/s con 4 chips.
- Evaluacion y prototipado de investigacion: comparar la fidelidad BFP4 vs BFP8 frente al BF16 original usando las metricas KL publicadas.
- Integracion en pipelines de evaluacion con `tt-forge`: embeber Qwen2.5-7B cuantizado en grafo de compilacion para aplicaciones edge.
- Benchmarking de hardware: uso como carga de referencia para medir throughput y consumo en Wormhole/Blackhole con `tensix-runner`.
- Desempaquetado a BF16 para validar comportamiento fuera de NPU con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La card si publica metricas de fidelidad y throughput.

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado | 6,269 GB | 9,121 GB |
| Mean KL vs BF16 | 0,05152 | 0,00133 |

Rendimiento en Blackhole p300c (180 W, batch 1, decode trazado simple, TT-NN 0.83.0):

| Cantidad de chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 (BFP4) | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| 2 (BFP4) | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| 4 (BFP4) | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| 1 (BFP8) | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| 2 (BFP8) | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| 4 (BFP8) | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

## Requisitos de hardware

- Diseno orientado a NPU Tenstorrent: Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Tamano empaquetado: 6,269 GB (BFP4) y 9,121 GB (BFP8); la VRAM no aplica porque no son pesos pensados para GPU NVIDIA.
- No cabe en consumer GPU estandar en su formato Tensix empaquetado; requiere desempacar a BF16 con `tensix-bfp-gptq` para usar en GPU, lo que implicaria ~15 GB en BF16.
- Despliegue: `tensix-runner` con kernels Tensix, `ttnn`, `tt-forge`; no compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Latencia/throughput medidos: 58,27 tok/s sostenidos en decode con 1 chip BFP4 (100,76 tok/s con 4); prefill 4.296 tok/s con 1 chip y 9.194 tok/s con 4.
- Validacion: coincidencia greedy 32/32 en 1 chip y TP4, 31+1/32 en TP2, lo cual indica que el rendimiento bajo TP4 es correcto pese a la fragmentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP | 7B (cuantizado a 4/8 bits) | Base 131k | KL 0,05152 vs BF16 | Apache 2.0 | HF (26 descargas, 0 likes) |
| Qwen/Qwen2.5-7B | 7,615M | 131.072 | Referencia BF16 | Apache 2.0 | HF |
| Qwen2.5-7B-Instruct | 7,615M | 131.072 | Referencia instruct | Apache 2.0 | HF |
| Otros Qwen2.5-7B GPTQ/AWQ en HF | 7,615M | 131.072 | Variable | Apache 2.0 | HF |

La particularidad frente a las cuantizaciones GPTQ/AWQ estandar es el formato Tensix y la orientacion a hardware Tenstorrent; las cuantizaciones genericas no se ejecutan en NPU sin adaptacion.

## Limitaciones y advertencias

- Solo se declara idioma ingles; comportamiento multilingue no validado.
- BFP4 introduce divergencia notable (KL 0,05152); util para perfilado, pero BFP8 (KL 0,00133) es mas fiel para produccion sensible.
- No es compatible con pilas habituales (vLLM, TGI, llama.cpp); requiere `tensix-runner` y kernels especificos.
- Repositorio muy reciente y con bajo uso (26 descargas, 0 likes), lo que implica soporte comunitario limitado.
- La model card no documenta el numero de parametros activos ni el proceso de entrenamiento del base; cualquier uso en produccion exige validar calidad con datos propios.
- El proyecto es independiente de Tenstorrent; las marcas Wormhole/Blackhole/Tensix son de Tenstorrent Inc.
- El prompt de la card invoca un repositorio con nombre distinto (`Qwen2.5-7B-Tenstorrent-Tensix`) al del repo actual, lo que puede provocar confusion en despliegues automatizados.
- Sin datos de benchmark de calidad (MMLU/HumanEval); solo KL y throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciados en la card): BENCHMARKS.md dentro del repositorio.
