# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una version cuantizada en NVFP4 (W4A16, group-16) del modelo Qwen3-0.6B de Qwen, distribuida por Xylolabs con licencia Apache 2.0. Emplea el formato NVFP4 de ModelOpt (FP4 E2M1 con escalas de grupo) y ha sido generada con cuantizacion OBS/GPTQ aplicada en las 28 capas del decoder, mientras que los embeddings, normalizaciones y la cabeza de salida se mantienen en BF16. El repo ocupa ~0.6 GB y su archivo principal pesa 0.56 GB.

El modelo resuelve un problema concreto: reducir el peso y el coste de memoria para servir el pequeno Qwen3-0.6B en GPUs NVIDIA con soporte de FP4 (H200, DGX Spark), manteniendo una fidelidad cercana al BF16 original. Segun su model card, la divergencia KL media frente a BF16 es de 0.09098, con un acuerdo top-1 del 85.10% y perplejidades casi identicas a las del original (34.5 vs 32.8 en WikiText-2 y 26.8 vs 25.6 en held-out en H200).

Es relevante ahora porque el soporte de NVFP4 en vLLM (`--quantization modelopt_fp4`) permite desplegar modelos de 0.6B con un consumo de memoria minimo y una caida de calidad pequena, interesante para inferencia de bajo coste en hardware Blackwell/Hopper y para tareas de generacion de texto y chat donde la huella de memoria importa mas que el rendimiento maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-0.6B, 28 capas de decoder) |
| Parametros totales | no disponible (recuento de parametros sin verificar; tamano del repo 0.6 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`), un transformer causal con 28 capas de decoder. La cuantizacion se ha aplicado con OBS/GPTQ a las 28 capas usando el esquema NVFP4 (`modelopt`, group-16 FP4 E2M1, W4A16), manteniendo en BF16 los embeddings, las capas de normalizacion y la `lm_head`. El archivo distribuye solo pesos (weights only), sin escalas de activacion, tal como indica el changelog del 2026-12-22 en el que se reemplazo `model.safetensors` para compartir una unica escala entre las capas que vLLM fusiona.

No se proporcionan datos sobre el dataset de entrenamiento original de Qwen3-0.6B, el numero de tokens, ni si el modelo base uso RLHF o DPO; esos detalles no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es la cuantizacion NVFP4 con GPTQ/OBS que permite servir el modelo con `--quantization modelopt_fp4` en vLLM 0.35.0 sobre una NVIDIA H200, con las cifras de fidelidad frente a BF16 detalladas en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento basico y respuesta a preguntas cortas sobre hechos y aritmetica: segun la model card, responde correctamente 50 de 60 preguntas en modo greedy y con thinking desactivado, igual que BF16.
- Modo thinking del modelo base Qwen3 (la model card hace referencia a "thinking off" al evaluar, lo que implica soporte de ese modo en el modelo original).
- No se documentan capacidades de vision, audio, codigo, tool calling ni agentes en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags.

## Casos de uso

- Inferencia de bajo coste en GPU Hopper/Blackwell: el modelo pesa 0.56 GB en NVFP4, lo que permite desplegarlo con `vllm serve Xylolabs/Qwen3-0.6B-NVFP4 --quantization modelopt_fp4` ocupando una fraccion minima de la VRAM de una H200 o DGX Spark.
- Servicio de chat y generacion de texto en produccion con requisitos de latencia y memoria estrictos: al mantener una divergencia KL media de 0.09 y un 85.1% de acuerdo top-1 frente a BF16, es adecuado para respuestas conversacionales donde el ahorro de memoria compensa la ligera perdida de fidelidad.
- Prototipado y validacion de pipelines de cuantizacion NVFP4: los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` del repo permiten reproducir curvas de KL y top-1 frente a BF16 para comparar tecnicas de cuantizacion.
- Evaluacion de modelos en entornos con GPU de memoria limitada: su tamano permite ejecutar baterias de evaluacion (preguntas de hechos y aritmetica, perplejidad) en una unica GPU consumer o de centro de datos pequeña sin necesidad de tensor parallelism.
- Agentes de codigo que necesiten lanzar el modelo: la model card incluye un prompt listo para que un agente de programacion lo monte en vLLM, util como patron de despliegue automatizado en entornos de desarrollo.
- Base para fine-tuning o adaptacion ligera (LoRA) sobre un checkpoint ya cuantizado, siempre que el framework de entrenamiento soporte NVFP4 o se desplace la adaptacion a capas BF16; el tamano de 0.6 GB reduce el coste de iteracion exponencialmente respecto al BF16.
- Generacion de texto offline/edge en DGX Spark: la model card reporta perplejidades practicamente identicas en H200 y DGX Spark (34.5/26.7 en DGX Spark frente a 34.5/26.8 en H200), lo que facilita despliegues en dispositivos con menos memoria.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad frente a BF16 (KL divergence y top-1 agreement sobre 80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0.56 GB | 0.08205 | 0.09193 | 0.09897 | 0.09098 | 85.10% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | weights only | 34.5 | 26.8 |
| BF16, NVIDIA H200 | - | 32.8 | 25.6 |
| Xylolabs NVFP4, NVIDIA DGX Spark | weights only | 34.5 | 26.7 |
| BF16, NVIDIA DGX Spark | - | 32.7 | 25.6 |

La model card anade que, si se cuantizan tambien las activaciones a 4 bits, la perplejidad en DGX Spark pasa a 38.5 y 30.5 en lugar de 34.5 y 26.7. En 60 preguntas cortas de hechos y aritmetica (DGX Spark, greedy decoding, thinking off), el archivo NVFP4 acierta 50 y BF16 tambien 50.

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el archivo de pesos pesa 0.56 GB; con overhead de vLLM y KV cache para contexto moderado, el consumo puede mantenerse en el orden de 1-2 GB, aunque no se proporciona una cifra medida por el autor.
- GPU recomendadas: NVIDIA H200 (donde la model card confirma que arranca vLLM 0.35.0) y NVIDIA DGX Spark. El formato NVFP4 requiere GPUs NVIDIA con soporte de FP4 (generacion Blackwell/Hopper segun el stack de vLLM).
- GPU consumer: no se documenta compatibilidad confirmada con GPUs consumer; NVFP4 depende de hardware NVIDIA con soporte FP4, por lo que no cabe asumir RTX 4090 sin verificacion.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` (comando oficial de la model card). Los tags listan text-generation-inference y endpoints compatibles.
- Latencia y throughput: no se proporcionan datos medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | no disponible (recuento sin verificar; archivo 0.56 GB) | no disponible | NVFP4 (W4A16) | Apache 2.0 |
| Qwen/Qwen3-0.6B (base) | 0.6B | no disponible en la informacion proporcionada | BF16 | Apache 2.0 |
| Otras cuantizaciones de Qwen3-0.6B | no disponible | no disponible | no disponible | Apache 2.0 |

Los modelos alternativos de la misma categoria y sus cifras no estan documentados en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa mas alla de la posicion frente al checkpoint BF16 original.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4 bits, existe una perdida medible de fidelidad frente a BF16: KL media de 0.09098 y acuerdo top-1 del 85.10%; en perplejidad, 34.5 frente a 32.8 en WikiText-2.
- El archivo distribuye solo pesos y no incluye escalas de activacion; si se aplica cuantizacion de activaciones adicional, la perplejidad empeora (38.5 y 30.5 en DGX Spark).
- El changelog del 2026-12-22 advierte de que se reemplazo `model.safetensors`; los archivos anteriores deben volver a descargarse.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada; al tratarse de un modelo de 0.6B, el riesgo de alucinacion en tareas factuales complejas es previsiblemente alto, aunque esto no se mide en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repo.
- La compatibilidad confirmada se limita a NVIDIA H200 y DGX Spark con vLLM 0.35.0; en otras GPUs o backends el soporte NVFP4 puede no estar disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/accuracy-by-size.csv
