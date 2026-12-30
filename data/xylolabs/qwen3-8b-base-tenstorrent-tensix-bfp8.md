# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion en formato bloque de punto flotante (block floating point, BFP) del modelo Qwen3-8B-Base, empaquetada y optimizada para aceleradores Tensix de Tenstorrent (en concreto Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El modelo mantiene la arquitectura original del Qwen3-8B-Base (transformer causal denso, 8.2B parametros totales, 36 capas, GQA con 32 cabezas Q y 8 KV, contexto de 32.768 tokens) pero sustituye los pesos de atencion y MLP por tensores `bfloat8_b` (o `bfloat4_b` en la variante BFP4) mientras el resto se conserva en BF16. Esta reduccion permite ejecutar inferencia sobre chips Tenstorrent con menor huella de memoria y mayor ancho de banda efectivo que en BF16.

Su relevancia radica en que habilita el despliegue de un modelo de 8B parametros sobre hardware no-GPU (Tenstorrent Blackhole p300c) mediante tooling propio (`tensix-runner`, `tensix-kernels`, `tensix-bfp-gptq`), con soporte de tensor paralelismo (TP2/TP4) y metricas de degradacion medidas (KL medio de 0,00161 en BFP8 y 0,04163 en BFP4 sobre 8.184 posiciones de texto ingles y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA 32 Q / 8 KV, 36 capas; pesos cuantizados en bloque BFP sobre Tensix |
| Parametros totales | 8.2B (6.95B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atencion y MLP; resto en BF16 |
| Idiomas soportados | No disponibles en la ficha; el modelo base declara preentrenamiento en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`) con esquema de packing Xylolabs; repo de 13.8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B-Base es un transformer causal denso de 36 capas con 8.2B parametros (6.95B no-embedding), atencion con GQA (32 cabezas Q, 8 KV) y qk-layernorm. Se preentreno sobre 36 billones de tokens en 119 idiomas en tres fases: lenguaje general y conocimiento, razonamiento (STEM, codigo, logica) y extension de contexto hasta 32k tokens. No es un modelo de chat: no lleva postentrenamiento instructivo ni RLHF/DPO.

Esta variante concreta no introduce un reentrenamiento: aplica cuantizacion BFP (block floating point) con procedimiento de tipo GPTQ sobre atencion y MLP, dejando las capas restantes en BF16. El resultado se empaqueta en tensores `bfloat8_b`/`bfloat4_b` consumibles por kernels Tensix. Segun las metricas del autor, la cuantizacion degrada poco la distribucion de salida: KL medio de 0,00161 para BFP8 y 0,04163 para BFP4. La decodificacion voraz reproduce la salida de Transformers en 32/32 casos, con PCC minimo por capa >= 0,999956.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje (modelo base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general heredados del preentrenamiento del Qwen3-8B-Base.
- Generacion de codigo y matemáticas, favorecidos por la fase 2 del preentrenamiento.
- Capacidades multilingues amplias del modelo base (119 idiomas declarados), aunque la ficha del particionado no detalla cobertura.
- No se documenta soporte de tool calling ni de function calling: al ser un modelo base sin postentrenamiento, no es el formato adecuado para agentes con herramientas.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- Ejecutable sobre Tenstorrent Blackhole con tensor paralelismo TP2/TP4, decodificacion con trazado (traced decode) y compilacion previa de kernels.

## Casos de uso

- Investigacion en aceleradores no-GPU: emplear el modelo para evaluar kernels Tensix (`tt-metal`, `ttnn`) y medir throughput, energia y latencia en Blackhole p300c frente a referencia BF16.
- Generacion de texto offline en entornos sin CUDA: ejecutar el modelo con `tensix-runner` y `tensix-kernels` para tareas de completado y evaluacion de calidad en hardware Tenstorrent.
- Evaluacion de compresion BFP en produccion: comparar BFP8 (KL 0,00161) y BFP4 (KL 0,04163) para decidir el punto de operacion energetico y de memoria en despliegues Tenstorrent.
- Prototipado de aplicaciones de completado sobre servidores Blackhole: usar TP2 o TP4 para atender peticiones con contexto de hasta 32.768 tokens, midiendo el dr0/d4096 de `tensix-runner` como referencia de latencia.
- Benchmarking de infraestructura: usar las cifras de pp512 y tg128 como linea base validada (32/32 coincidencias con Transformers) para regresiones de kernel o cambios de version de `ttnn`.
- Experimentacion academica en cuantizacion: reutilizar el flujo `tensix-bfp-gptq` (`tensix_bfp.packed unpack` para reconstruir BF16) como caso de estudio de cuantizacion por bloques con metricas KL publicadas.
- Inferencia integrada en `oTensix`: el modelo se expone como `qwen3-base:8b` para entornos de despliegue Xylolabs, util para pruebas de integracion con contexto largo.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion con trazado, MTP desactivado, `ttnn` 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Fidelidad frente a BF16: KL medio de 0,04163 (BFP4) y 0,00161 (BFP8) sobre 8.184 posiciones de texto plano en ingles y coreano. Decodificacion voraz coincidiendo 32/32 con Transformers y PCC minimo por capa >= 0,999956.

No se han publicado resultados de benchmarks de calidad tarea a tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (180 W TDP). No se indica soporte para Wormhole ni para GPU convencionales.
- Tamanos empaquetados del repo: 6,404 GB para `bfp4-packed/` y 9,877 GB para `bfp8-packed/`, frente a 13,8 GB totales del repo.
- No hay datos de VRAM para placas NVIDIA; el despliegue documentado es sobre farm de Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips.
- Escalado observado: 1 chip alcanza 75,26 tok/s (tg128, BFP4) y 106,51 tok/s con 2 chips; 4 chips apenas mejoran el throughput de un solo token decode (102,73 tok/s) pero reducen el rendimiento por vatio (1,937 J/tok frente a 1,034 J/tok con 1 chip).
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, `tensix-kernels` v0.4.0, `tensix-bfp-gptq` (para `tensix_bfp.packed unpack` a BF16), `ttnn` 0.83.0, `tt-metal` y `tt-forge`, e integracion como `qwen3-base:8b` en `oTensix`.
- Latencia y throughput estimados: primera ejecucion incluye compilacion de kernels y es mas lenta; los valores de tabla corresponden a ejecuciones ya compiladas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---:|---|---|---|
| Xylolabs BFP8 (este) | Cuantizado BFP8 para Tensix | 8.2B | 32.768 | Apache 2.0 | Blackhole p300c |
| Xylolabs BFP4 | Cuantizado BFP4 para Tensix | 8.2B | 32.768 | Apache 2.0 | Blackhole p300c |
| Qwen/Qwen3-8B-Base | Original BF16 | 8.2B | 32.768 | Apache 2.0 | GPU / CPU / NPU convencionales |
| Qwen3 modelos cuantizados GGUF/AWQ (terceros) | Cuantizacion generica | 8.2B | 32.768 | Apache 2.0 | GPU consumer / CPU |

Diferencia clave: los cuantizados GGUF o AWQ apuntan a GPU/CPU, mientras que este formato exige el stack Tensix (`tt-metal`, `ttnn`). No se han publicado comparativas numericas del Qwen3-8B-Base cuantizado en otros formatos dentro de la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no esta ajustado para instrucciones ni conversacion; seguira texto en lugar de responder ordenes sin formateo previo.
- Riesgo de alucionacion propio de un modelo base sin calibracion postentrenamiento; se agrava en uso informal.
- BFP4 degrada notablemente mas que BFP8 (KL 0,04163 frente a 0,00161); para cargas sensibles se recomienda BFP8.
- Las metricas de KL se limitan a 8.184 posiciones de ingles y coreano; no cubren codigo, matematicas ni otros idiomas.
- Requiere hardware Tenstorrent Blackhole; no funciona en GPU CUDA ni CPU convencionales sin conversiones adicionales.
- La primera ejecucion compila kernels y presenta latencia elevada; no apta para arranques frios interactivos.
- El campo de idiomas esta marcado como "no disponibles" en la ficha del modelo; la cobertura de 119 idiomas proviene solo del modelo base y no esta verificada tras la cuantizacion.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- Licencia Apache 2.0 del modelo base: permite uso comercial, pero el archivo NOTICE recoge los cambios introducidos por el cuantizado, que deberian revisarse antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Model Zoe run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado: arXiv:2505.09388
