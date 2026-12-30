# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo klein-ml/KV1-1.2B, publicada por Xylolabs. El modelo original tiene 1,2 mil millones de parametros y arquitectura LFM2 (familia Liquid AI), y esta version reduce el peso de los pesos a 0,85-0,9 GB manteniendo una calidad cercana al BF16 original, con una divergencia KL media de 0,039 y un 89,87 % de acuerdo top-1 frente a la version sin cuantizar.

La cuantizacion se ha realizado con ModelOpt y OBS/GPTQ en grupos de 16 pesos, con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM. El modelo esta pensado para despliegue en vLLM con la opcion `--quantization modelopt_fp4` sobre GPUs NVIDIA con soporte nativo de FP4, como H200 o DGX Spark.

Su relevancia radica en que demuestra que un modelo conversacional de 1,2B puede servirse en un espacio de pesos inferior a 1 GB con degradacion minima de perplejidad (32,4 frente a 30,9 en WikiText-2), abriendo la puerta a despliegues de bajo coste en hardware con aceleracion FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers, familia LFM2 (etiqueta `lfm2`), con codigo personalizado (`custom_code`) |
| Parametros totales | 1,2B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun la seccion de hardware de la model card: "cache for one 32K context") |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en FP4 con activaciones en 16 bits) generada con ModelOpt y OBS/GPTQ en grupos de 16; el archivo redondea solo los pesos |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo de 0,9 GB; pesos de 0,85 GB) |

## Arquitectura y entrenamiento

El modelo base es klein-ml/KV1-1.2B, de la familia LFM2 (Liquid AI), que emplea una arquitectura de tipo transformer con bloques hibridos propios de LFM2. Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint `56695c436711` de la rama principal de klein-ml/KV1-1.2B. Los pesos se cuantizaron con ModelOpt usando cuantizacion OBS/GPTQ en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas FP4 globales. No se incluyen escalas de activacion, por lo que la inferencia aplica cuantizacion solo de pesos (W4A16).

La model card no detalla datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones de arquitectura mas alla de la propia familia LFM2. El changelog del 22 de diciembre de 2026 indica que se reemplazo `model.safetensors` para compartir escalas entre capas que vLLM fusiona y eliminar escalas de activacion, por lo que descargas anteriores deben repetirse.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en formato chat, segun la naturaleza conversacional declarada.
- Capacidades multilingues: no disponibles (no se enumeran idiomas en la ficha).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Vision, audio o modos think: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional en produccion de bajo coste: con pesos de 0,85 GB y 32K de contexto, el modelo cabe en una GPU de 8 GB y puede servir chat multi-turno en entornos con presupuesto de VRAM limitado.
- Despliegue en estaciones de trabajo con DGX Spark: la model card valida el modelo en DGX Spark con perplejidades identicas a H200 (32,4 y 16,6), lo que permite prototipar en hardware de escritorio con aceleracion FP4.
- Chatbot embebido en aplicaciones de escritorio o edge con vLLM local: la combinacion de bajo peso y soporte `endpoints_compatible` facilita exponer una API compatible con OpenAI en un portatil o mini-PC con GPU NVIDIA.
- Evaluacion comparativa de cuantizaciones: el repo incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, utiles para investigar el compromiso entre tamano y calidad de NVFP4 frente a BF16 en modelos de ~1B.
- Servicio de generacion de texto en pipelines por lotes: con 725 descargas y el flujo documentado `vllm serve ... --quantization modelopt_fp4`, se puede integrar en procesos de generacion masiva donde la memoria es la restriccion principal.
- Base para fine-tuning o adaptaciones posteriores sobre modelos LFM2: al ser un checkpoint cuantizado de KV1-1.2B, sirve como referencia para investigar tecnicas de cuantizacion o distillation sobre la familia LFM2.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a BF16 (KL y acuerdo top-1 sobre 80 ventanas WikiText-2, 39 de chat y 40 reservadas, de 512 tokens):

| Metrica | Valor |
|---|---:|
| Tamano de pesos | 0,85 GB |
| WikiText-2 KL | 0,03725 |
| Chat KL | 0,03810 |
| Held-out KL | 0,04261 |
| Mean KL | 0,03932 |
| Top-1 agreement | 89,87 % |

Perplejidad servida en vLLM:

| Configuracion | Dispositivo | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| Xylolabs NVFP4 (solo pesos) | NVIDIA H200 | 32,4 | 16,6 |
| BF16 | NVIDIA H200 | 30,9 | 16,3 |
| Xylolabs NVFP4 (solo pesos) | NVIDIA DGX Spark | 32,4 | 16,6 |
| BF16 | NVIDIA DGX Spark | 30,9 | 16,3 |

Con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 34,3 y 17,6, peor que con cuantizacion solo de pesos.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos de 0,85-0,9 GB; cache KV para 32K de contexto ~0,4 GB. La model card recomienda planificar una GPU de 8 GB sumando buffers de vLLM.
- GPUs recomendadas: NVIDIA H200 (validada en vLLM 0.35.0) y NVIDIA DGX Spark (validada). Cualquier GPU NVIDIA con soporte de FP4/MXFP4 es la opcion natural, aunque no se confirman otras en la ficha.
- GPU de consumo: cabe en GPUs consumer de 8 GB o mas, pero la ejecucion requiere soporte NVFP4 en vLLM; no se documenta soporte en RTX consumer concretas.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` es el metodo documentado (comando `vllm serve Xylolabs/KV1-1.2B-NVFP4 --quantization modelopt_fp4`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ficha solo aporta las perplejidades medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | 1,2B | 32K | NVFP4 W4A16 | LFM 1.0 | Hugging Face + vLLM |
| klein-ml/KV1-1.2B (base) | 1,2B | 32K (heredado) | BF16 | LFM 1.0 | Hugging Face |
| Otros cuantizados del mismo base (GGUF/otras) | 1,2B | 32K | No disponible | LFM 1.0 | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada; la unica comparacion publicada es frente al propio BF16 del modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia respecto a BF16: perplejidad WikiText-2 de 32,4 frente a 30,9 y acuerdo top-1 del 89,87 %. En tareas sensibles a precision puede haber degradacion adicional.
- La cuantizacion solo de pesos (W4A16) es sensiblemente mejor que la de 4 bits en activaciones (34,3 frente a 32,4 en WikiText-2); no se recomienda activar activaciones en 4 bits.
- Requiere vLLM con soporte `modelopt_fp4`; no hay informacion de compatibilidad con llama.cpp, Ollama u otros motores, lo que limita su portabilidad.
- La licencia LFM Open License v1.0 tiene condiciones de uso comercial que deben revisarse en `LICENSE`; no se detallan en la ficha.
- No se enumeran idiomas soportados, sesgos, tasas de alucinacion ni longitudes de contexto distintas de 32K.
- El archivo se reemplazo el 22 de diciembre de 2026; descargas antiguas pueden no coincidir en escalas compartidas con la version actual.
- El recuento de parametros no esta verificado; el identificador indica 1,2B pero no debe usarse para inferir VRAM sin consultar los tamanos reales de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card del base: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Guia de despliegue en Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/NOTICE
