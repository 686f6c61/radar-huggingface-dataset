# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos del modelo base Nanbeige/Nanbeige4.3-33B, empaquetados como tiles Tensix en formato `bfloat4_b` (block floating point de 4 bits) para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El objetivo es ejecutar un modelo de 33B de parametros en hardware Tensix con una huella de memoria reducida: el repositorio empaquetado ocupa 22,1 GB.

La cuantizacion afecta a las capas de atencion y MLP (en `bfloat4_b`) mientras el resto de tensores permanece en `bf16`. El autor reporta una divergencia media de KL de 0,0702 frente a BF16 medida sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano. El modelo base es un transformer de tipo Llama con soporte para ingles y chino, y la cuantizacion conserva la licencia Apache 2.0.

Es relevante porque demuestra un flujo de cuantizacion especifico para NPUs Tensix (no GPU), con metricas de rendimiento medidas en un TT-QuietBox 2 con un chip Blackhole p300c, y porque publica el tooling de empaquetado/desempaquetado (`tensix-bfp-gptq`) y el runtime (`tensix-runner`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada del base Nanbeige4.3-33B) |
| Parametros totales | 33B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atencion y MLP; resto en `bf16` |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetable a BF16 |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo Nanbeige4.3-33B, no a un modelo entrenado desde cero. La arquitectura subyacente es un transformer tipo Llama (el tag `llama` aparece en la model card) con 33B de parametros. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion `bfloat4_b` (block floating point de 4 bits) aplicado a atencion y MLP, con empaquetado en tiles Tensix para su ejecucion en NPUs Wormhole y Blackhole mediante TT-NN, tt-metal y tt-forge. El autor reporta una divergencia media de KL de 0,0702 frente a BF16 en 16.220 posiciones de WikiText-2 y Wikipedia en coreano, y una coincidencia de decodificacion greedy-32 con transformers de 30+2/32 y PCC por capa >= 0,999993. El flujo de empaquetado y desempaquetado se distribuye como `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (heredadas del modelo base; no se detallan capacidades especificas en la informacion disponible).
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Decodificacion greedy reproducible respecto a transformers (30+2/32 coincidencias en greedy-32).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue del modelo en TT-QuietBox 2 o placas Wormhole/Blackhole para servir generacion de texto en ingles y chino sin depender de GPU NVIDIA.
- Evaluacion de cuantizacion BFP4: uso como referencia para medir el impacto de `bfloat4_b` frente a BF16 en tareas de generacion, comparando la divergencia KL reportada (0,0702) con otras cuantizaciones.
- Prototipado de pipelines Tensix: integracion con `tensix-runner` y `tensix-kernels` para validar kernels y comparar rendimiento prefill/decode en hardware Tensix.
- Servicio de bajo consumo energetico: el autor reporta 91,1 W y 3,976 J/token en Blackhole p300c con limite de placa de 180 W, lo que permite estimar coste energetico por token en despliegues edge o de borde.
- Generacion de texto multilingue en/zh: el modelo base cubre ingles y chino, adecuado para aplicaciones bilingues en entornos con NPU Tensix.
- Investigacion en formatos block floating point: el repositorio incluye el tooling de empaquetado/desempaquetado (`tensix-bfp-gptq`) para reproducir y extender el esquema a otros modelos Llama.
- Benchmarking de hardware: el modelo sirve como carga de trabajo de referencia (prefill pp512, decode tg128 y d4096) para comparar configuraciones de chips Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, chip p300c, limite de placa 180 W, batch 1, decode trazado simple, MTP desactivado):

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 711,76 |
| Decode tg128 (tok/s) | 22,62 |
| Decode d4096 (tok/s) | 21,18 |
| Decode sostenido tg (tok/s) | 22,92 |
| Potencia (W) | 91,1 |
| Energia (J/token) | 3,976 |
| KL media vs BF16 | 0,0702 (16.220 posiciones) |
| Coincidencia greedy-32 | 30+2/32 |
| PCC por capa | >= 0,999993 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El entorno de medida es `tensix-runner` commit `ce67aea` con `tensix-kernels` commit `02d7470` sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); no es un modelo para GPU convencional en este formato empaquetado.
- Tamano del repositorio empaquetado: 22,1 GB (`bfp4-packed/`), lo que determina la memoria necesaria para cargar los pesos empaquetados.
- VRAM/DRAM estimada para inferencia en GPU: no disponible (el formato Tensix no es directamente ejecutable en GPU; requeriria desempaquetar a BF16, con un tamano mayor no especificado).
- Configuracion medida: 1 chip Blackhole p300c en TT-QuietBox 2, 91,1 W de consumo, 22,92 tok/s de decode sostenido.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para su uso con transformers.
- No cabe en GPU consumer en el formato empaquetado; no se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B | no disponible | Tensix BFP4 empaquetado | Apache 2.0 | Hugging Face (143 descargas) |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La model card menciona "rivals" en `BENCHMARKS.md`, pero no se proporcionan sus datos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia frente a BF16 (KL media 0,0702), lo que puede degradar tareas sensibles a precision.
- El formato empaquetado es especifico de Tenstorrent Tensix; no es directamente ejecutable en GPU ni en runtimes estandar como vLLM, llama.cpp u Ollama sin desempaquetar.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- El modelo solo cubre ingles y chino; no hay soporte documentado de otros idiomas.
- El recuento de parametros (33B) no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento se midieron en una configuracion concreta (Blackhole p300c, batch 1, MTP desactivado) y pueden no representar otros despliegues.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (NOTICE).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
