# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una version cuantizada a NVFP4 del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. Se trata de un modelo de generacion de texto con arquitectura hibrida bailing (etiqueta `bailing_hybrid`), del que se han cuantizado a FP4 E2M1 las 8.832 proyecciones lineales de expertos MoE enrutados en las capas 1 a 23, manteniendo en BF16 sin perdida la capa densa 0, las proyecciones de atencion KDA/MLA, los expertos compartidos, los routers MoE, los embeddings y el `lm_head`.

La relevancia de esta build radica en que reduce el peso total del checkpoint a 5,81 GB (5.806.829.032 bytes) con una degradacion medida frente al checkpoint BF16 de KL 0,0688 en W4A16 y 0,1327 en W4A4, lo que la hace adecuada para despliegues en vLLM y SGLang con requisitos de VRAM reducidos. El modelo base tiene licencia MIT y la build cuantizada conserva esa misma licencia.

Al no haberse publicado en la informacion disponible el numero total de parametros del modelo base, el contexto maximo ni los idiomas soportados, esos datos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida bailing (`bailing_hybrid`), con capas MoE enrutadas y atencion KDA/MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 128 expertos por capa en capas 1 a 23) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`), FP4 E2M1 con escalas de grupo-16 FP8 E4M3; modos W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 5,81 GB totales) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida denominada `bailing_hybrid`, con capas MoE de 128 expertos enrutados en las capas 1 a 23 y proyecciones de atencion de tipo KDA/MLA. La cuantizacion se aplica exclusivamente a las 8.832 proyecciones lineales de expertos (`gate_proj`, `up_proj`, `down_proj`) mediante OBS/GPTQ, usando escalas globales unificadas por experto para `gate_proj` y `up_proj` (`w1_weight_global_scale == w3_weight_global_scale`) por compatibilidad con FusedMoE de vLLM. El resto de componentes (capa densa 0, atencion KDA/MLA, expertos compartidos, routers MoE, embeddings y `lm_head`) permanecen en BF16 sin perdida.

La calibracion de los pesos cuantizados se realizo con OBS/GPTQ sobre un corpus bilingue. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la calibracion uso un corpus bilingue, pero no se detallan los idiomas soportados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad de despliegue con vLLM y SGLang mediante `--trust-remote-code`.

## Casos de uso

- Despliegue en produccion con VRAM limitada: al ocupar 5,81 GB en pesos, el modelo cabe en GPUs de consumo de 8 GB o 12 GB, lo que permite servir generacion de texto conversacional en entornos donde una build BF16 no cabria.
- Servicio de chat multi-turno en vLLM: la build esta preparada para `vllm serve Xylolabs/Ling-3.0-tiny-NVFP4 --trust-remote-code`, con FusedMoE compatible gracias a las escalas globales unificadas por experto.
- Inferencia de baja latencia en SGLang: el formato `compressed-tensors` `nvfp4-pack-quantized` esta soportado por SGLang, lo que permite aprovechar kernels FP4 en GPUs compatibles.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la degradacion de calidad (KL, top-1) frente a builds RTN NVFP4 del mismo tamano y al checkpoint BF16.
- Prototipado de aplicaciones conversacionales en local: el tamano reducido facilita ejecutar el modelo en estaciones de trabajo con una sola GPU consumer.
- Investigacion sobre arquitecturas hibridas MoE: el modelo permite estudiar el comportamiento de capas `bailing_hybrid` con atencion KDA/MLA y expertos enrutados en un checkpoint cuantizado de bajo coste.

## Benchmarks y rendimiento

Resultados de precision medidos frente al checkpoint BF16 sobre WikiText-2, Chat y textos held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83% | 0,036230 | 95,27% | 0,063466 | 93,97% | 0,068815 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77% | 0,076437 | 93,17% | 0,131580 | 91,54% | 0,132677 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 5,81 GB | 0,145944 | 92,76% | 0,057845 | 93,99% | 0,100962 | 92,66% | 0,101584 | - |
| RTN NVFP4 mismo tamano (W4A4) | 5,81 GB | 0,230691 | 90,94% | 0,094270 | 92,24% | 0,158297 | 91,09% | 0,161086 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,81 GB solo en pesos; con overhead de KV cache y activaciones, se recomienda al menos 8 GB para contexto corto y 12-16 GB para contextos mayores (la longitud de contexto no esta disponible).
- GPU recomendadas: GPUs con soporte de FP4/NVFP4 (generacion Blackwell) para aprovechar los kernels nativos; en GPUs Ampere o Hopper la build puede ejecutarse con de-cuantizacion o kernels emulados, con menor rendimiento.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores (por ejemplo, RTX 4060 Ti 8 GB, RTX 4070 12 GB, RTX 4090 24 GB), siempre que el runtime soporte `compressed-tensors` NVFP4 o de-cuantice a BF16.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`), SGLang; no se mencionan builds GGUF ni soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-NVFP4 | no disponible | no disponible | NVFP4 (safetensors) | MIT | Hugging Face |
| Xylolabs/Ling-3.0-tiny-MLX-8bit | no disponible | no disponible | MLX 8-bit | MIT | Hugging Face |
| Xylolabs/Ling-3.0-tiny-MLX-4bit | no disponible | no disponible | MLX 4-bit | MIT | Hugging Face |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | safetensors BF16 | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la degradacion KL frente al BF16 ya recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision medible: Mean KL de 0,0688 en W4A16 y 0,1327 en W4A4 frente al BF16, con top-1 de 93,83% y 91,77% respectivamente en WikiText-2.
- El modo W4A4 degrada mas la calidad que W4A16; para tareas sensibles a la precision conviene usar W4A16 o el checkpoint BF16.
- Requiere `--trust-remote-code` en vLLM y soporte de `compressed-tensors` `nvfp4-pack-quantized`; runtimes sin soporte NVFP4 no podran cargar los pesos directamente.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; consultar LICENSE y NOTICE del repositorio.
- La build deriva de la revision upstream `9a98e35f` de inclusionAI/Ling-3.0-tiny; cambios posteriores en el modelo base no estan reflejados.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision upstream: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Build Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- CSV de precision: accuracy-by-size.csv (en el repositorio del modelo)
