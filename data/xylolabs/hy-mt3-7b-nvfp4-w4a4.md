# Xylolabs/Hy-MT3-7B-NVFP4-W4A4

## Resumen
Hy-MT3-7B-NVFP4-W4A4 es una cuantizacion NVFP4 (pesos de 4 bits y activaciones de 4 bits, W4A4) del modelo tencent/Hy-MT3-7B, publicada por Xylolabs el 28 de diciembre de 2026. El modelo base pertenece a la familia Hunyuan (arquitectura declarada en el campo `hunyu_v1_dense`) de Tencent y esta orientado a generacion de texto conversacional. La cuantizacion se realizo con OBS/GPTQ en grupos de 16 pesos con ModelOpt, y esta pensada sobre todo para GPU Blackwell, donde el formato FP4 se acelera por hardware.

El repositorio ocupa 5,0 GB, y una inferencia con contexto de 32K requiere alrededor de 16 GB de VRAM si se suma la cache KV (4,3 GB) y la sobrecarga de vLLM (3,4 GB en la medicion del autor). Frente a la version NVFP4 solo de pesos, esta variante acelera la lectura de prompts (2,9x en un NVIDIA DGX Spark) a costa de una generacion 6 % mas lenta y de una mayor divergencia respecto a BF16.

Es relevante ahora porque muestra el estado practico de NVFP4 (W4A4) aplicado a un modelo denso de 7B: con soporte en vLLM 0.34.0 mediante `--quantization modelopt_fp4`, un modelo de 7B puede servirse con contexto de 32K en una GPU de 16 GB, algo habitual en estaciones de trabajo y DGX Spark. Las cifras publicadas (KL medio 0,16023, top-1 87,14 % frente a BF16) permiten decidir si el ahorro de memoria y el aumento de throughput en prompts merecen la perdida de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (campo `hunyu_v1_dense` en transformers; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | 7B segun el nombre del modelo base (recuento sin verificar; no se infieren tamanos de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el `--max-model-len` del quickstart; cache KV de 4,3 GB) |
| Tipos de cuantizacion | NVFP4 W4A4: pesos de 4 bits y activaciones de 4 bits, bloque de 16 pesos, OBS/GPTQ y ModelOpt |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (coincide con tencent/Hy-MT3-7B) |
| Formato de pesos | safetensors con configuracion transformers, etiqueta `modelopt`; repo de 5,0 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint tencent/Hy-MT3-7B en la revision `769b1a2c00af`, de arquitectura densa de la familia Hunyuan. No se ha publicado en la informacion disponible informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, RLHF o DPO). El propio checkpoint cuantizado se obtiene mediante cuantizacion post-entrenamiento con OBS/GPTQ en grupos de 16 pesos y redondeo de activaciones a 4 bits (W4A4).

La innovacion tecnica principal es el uso de bloques de 16 pesos con escalas aplicadas de forma coherente entre PyTorch y vLLM, lo que permite validar la fidelidad numérica con una metrica de divergencia KL frente a BF16. Los resultados de esa validacion se detallan en la seccion de benchmarks.

## Capacidades
- Generacion de texto conversacional en una unica peticion o en multi-turno, con ventana de hasta 32.768 tokens.
- Razonamiento y generacion de codigo: el modelo base es un LLM de proposito general, aunque la informacion disponible no especifica benchmarks de codigo o matematicas.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada; el autor no lo documenta.
- Uso en agentes: la card propone un flujo de "slowstart" para agentes de codigo, pero no certifica capacidades de multi-step reasoning.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation unicamente.

## Casos de uso
- Servicio de chat conversacional de bajo coste en GPU de 16 GB: el modelo cabe con 32K de contexto (5,0 GB de pesos + 4,3 GB de KV + 3,4 GB de vLLM), lo que permite desplegar un asistente conversacional en una estacion de trabajo o en un DGX Spark sin recurrir a GPU de 40 GB.
- Clasificacion, resumen y extraccion de informacion con prompts largos: en vLLM sobre Blackwell el modelo lee prompts 2,9 veces mas rápido que la variante NVFP4 solo de pesos (10.629 frente a 3.724 tokens/s en prompt de 2.048 tokens), lo que favorece tareas de type "documento largo, respuesta corta".
- Inferencia de extremo a extremo en un nodo DGX Spark: el autor documenta el arranque con `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8` en un solo DGX Spark, lo que facilita despliegues locales de evaluacion.
- Prototipado de agentes conversacionales con tool calling a validar: aunque la card no documenta function calling, el modelo base es un LLM general; los equipos pueden integrarlo en frameworks de agentes y evaluar su comportamiento en su propio entorno antes de produccion.
- Generacion de texto en entornos con memoria restringida: el formato NVFP4 reduce el peso a 5,0 GB, por debajo de las cuantizaciones de 8 bits habituales (tamano no detallado para este repo), lo que permite ejecutar un 7B en GPU consumer con 16 GB o mas.
- Batch offline de generacion de texto: el throughput medido en generacion es de 40,2 tokens/s por peticion en DGX Spark, util para pipelines de generacion masiva cuando se puede paralelizar por lotes.
- Evaluacion de fidelidad de cuantizaciones: el repo incluye metricas de KL y coincidencia top-1 frente a BF16, lo que sirve como referencia interna para equipos que comparan formatos de cuantizacion en su infraestructura.

## Benchmarks y rendimiento
Los datos publicados por el autor son metricas de fidelidad de la cuantizacion y una comparativa de throughput en vLLM 0.34.0 sobre un NVIDIA DGX Spark. No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

Fidelidad frente a BF16 (PyTorch, ventanas de 512 tokens: 80 de WikiText-2, 39 de chat y 40 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A4) | 4,98 GB | 0,16255 | 0,10259 | 0,21555 | 0,16023 | 87,14 % |

Rendimiento en vLLM 0.34.0 sobre NVIDIA DGX Spark (prompt de 2.048 tokens, una peticion; perplexidades sobre 16 ventanas de 512 tokens por texto):

| Servido en vLLM | Redondeo | Prompt (tok/s) | Generacion (tok/s) | KL medio | Perplexity WikiText-2 | Perplexity held-out |
|---|---|---:|---:|---:|---:|---:|
| NVFP4 (solo pesos) | pesos | 3.724 | 42,6 | 0,05975 | 78,6 | 16,4 |
| NVFP4-W4A4 (este repo) | pesos y activaciones | 10.629 | 40,2 | 0,16023 | 78,4 | 17,3 |
| BF16 | - | 4.297 | 15,2 | - | 81,1 | 16,1 |

Con `--linear-backend humming` en vLLM 0.34.0, la variante NVFP4 solo de pesos alcanza 5.489 tokens/s en prompt y 41,6 en generacion, de modo que este archivo W4A4 sigue siendo 1,9 veces mas rápido en lectura de prompts. Sobre GPU anteriores a Blackwell, vLLM solo redondea los pesos, por lo que este archivo no ofrece ventaja en ese hardware.

## Requisitos de hardware
- VRAM: los pesos ocupan 5,0 GB; la cache KV para un contexto de 32K ocupa 4,3 GB; vLLM añadio 3,4 GB en la medicion del autor. El propio autor recomienda planificar una GPU de 16 GB.
- GPU recomendadas: NVIDIA Blackwell, donde el formato FP4 tiene aceleracion por hardware (probado en un NVIDIA DGX Spark). En GPU anteriores a Blackwell, vLLM solo redondea pesos y este archivo no presenta ventaja frente a NVFP4.
- GPU consumer: cabe en tarjetas de 16 GB o superiores con 32K de contexto; para contextos menores el margen es mayor (no se detalla el requisito para contextos reducidos).
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; el pipeline de transformers esta soportado. No se documenta soporte en llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput medidos en DGX Spark: 10.629 tokens/s en prompt y 40,2 tokens/s en generacion con este archivo; 3.724 y 42,6 con NVFP4 solo de pesos; 4.297 y 15,2 con BF16.
- Overhead de redondeo: en W4A4 el prompt pasa por redondeo a 4 bits, lo que reduce la fidelidad respecto a la variante de solo pesos (KL medio 0,160 frente a 0,0598).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy-MT3-7B-NVFP4-W4A4 (este repo) | 7B (base denso) | 32.768 | NVFP4 W4A4, bloques de 16 | KL medio 0,160; 10.629 tok/s prompt; 40,2 tok/s generacion en DGX Spark | Apache 2.0 | Hugging Face, vLLM 0.34.0 |
| Hy-MT3-7B-NVFP4 (solo pesos, Xylolabs) | 7B | 32.768 | NVFP4, solo pesos | KL medio 0,0598; 3.724 tok/s prompt; 42,6 tok/s generacion en DGX Spark | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-7B (BF16) | 7B | No disponible | Ninguna | 4.297 tok/s prompt; 15,2 tok/s generacion en DGX Spark | Apache 2.0 | Hugging Face |

La variante NVFP4 solo de pesos es la recomendacion del autor para todo uso distinto de prompts largos con respuestas cortas en Blackwell; BF16 es la referencia de fidelidad y la opcion a usar cuando la memoria no es limitante.

## Limitaciones y advertencias
- Fidelidad reducida: el KL medio de 0,16023 (frente a 0,05975 de la variante de solo pesos) y una coincidencia top-1 del 87,14 % implican cambios de tokenizacion respecto a BF16; no es adecuado para tareas que requieran maxima precision.
- Hardware especifico: la ventaja de rendimiento solo aparece en GPU Blackwell con soporte FP4; en GPU anteriores el archivo no aporta beneficio.
- Proposito limitado: el autor lo recomienda unicamente para prompts largos y respuestas cortas; para el resto recomienda la variante NVFP4 solo de pesos.
- Riesgo de alucinacion: no se han publicado evaluaciones de sesgo, alucinacion ni seguridad del modelo base en la informacion disponible.
- Idiomas: no se declara lista de idiomas; la cobertura multilingue no esta verificada.
- Licencia: Apache 2.0 permite uso comercial, pero se deben conservar los ficheros `LICENSE.txt` y `NOTICE` del repositorio.
- Tool calling y agentes: no documentados; si un pipeline de produccion depende de function calling, debe validarse antes de desplegar.
- Versionado: los resultados se validaron en vLLM 0.34.0 sobre un checkpoint concreto (`769b1a2c00af`); otras versiones o checkpoints del modelo base pueden alterar las metricas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4-W4A4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B (revision `769b1a2c00af445807aa1b623a43f21549b9feae`: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae)
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-nvfp4-w4a4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante NVFP4 solo de pesos: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Ficheros adjuntos del repo: BENCHMARKS.md, accuracy-by-size.csv, accuracy-mean-kl-dark.png, accuracy-top1-dark.png, LICENSE.txt, NOTICE
