# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, preparada por Xylolabs con ModelOpt (dominio FP4 E2M1, grupo de 16) y cuantizacion OBS/GPTQ en las 36 capas del decoder. Las embeddings, normalizaciones y `lm_head` se mantienen en BF16. El resultado ocupa 2,82 GB en safetensors, frente a los pesos completos en BF16, lo que permite desplegar un modelo de 4.000 millones de parametros en GPU de gama enterprise y en dispositivos tipo NVIDIA DGX Spark con perdida de precision limitada (KL medio de 0,04018 y 92,52 % de acuerdo top-1 frente a BF16).

El modelo base es un transformer de la familia Qwen3 en su revision Instruct-2507, con una ventana de contexto que el autor del cuantizado configura a 32.768 tokens en vLLM y una licencia Apache 2.0 que permite uso comercial. La relevancia de esta variante radica en que reduce el peso a menos de 3 GB manteniendo una perplejidad cercana a BF16 (16,1 frente a 15,6 en WikiText-2 sobre H200), lo que facilita servir modelos conversacionales competentes en infraestructura modesta y con `--quantization modelopt_fp4` en vLLM 0.35.0.

La ficha se ha redactado con la informacion publicada en la model card del cuantizado y en los metadatos de Hugging Face; no se han encontrado datos de idiomas ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en NVFP4 W4A16 con ModelOpt |
| Parametros totales | No disponible (el recuento de la ficha de Hugging Face no esta verificado; el modelo base es Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada en vLLM (`--max-model-len 32768`); contexto nativo del modelo base no disponible en esta ficha |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16, W4A16) con escalas de pesos; embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB; `model.safetensors` de 2,82 GB) |
| Capas cuantizadas | 36 capas del decoder |
| Revision del modelo base | `cdbee75f17c01a7cc42f958dc650907174af0554` |
| Fecha de cuantizado | Diciembre de 2026 (actualizado el 2026-12-26) |

## Arquitectura y entrenamiento

El peso cuantizado deriva de Qwen/Qwen3-4B-Instruct-2507, un transformer causal de 4.000 millones de parametros de la familia Qwen3. La cuantizacion emplea el formato NVFP4 de NVIDIA via ModelOpt con escalas de grupo de 16 y precision FP4 E2M1, aplicando cuantizacion OBS/GPTQ a las 36 capas del decoder. Las embeddings, las capas de normalizacion y el `lm_head` permanecen en BF16, de modo que la perdida de precision se concentra en las matrices de proyeccion. En la version de 2026-12-22 del fichero, las capas que vLLM fusiona comparten una unica escala y los pesos no incluyen escalas de activacion, lo que implica comportamiento W4A16 (pesos en 4 bits, activaciones en BF16).

El modelo base Qwen3-4B-Instruct-2507 se entrena por Alibaba Qwen y su model card upstream no forma parte de la informacion disponible en esta ficha; los detalles de corpus de entrenamiento, numero de tokens y tecnicas de ajuste (SFT, RLHF/DPO) no se documentan en la model card del cuantizado. La model card incluye un evaluacion especifica del efecto de la cuantizacion mediante divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, usando las escalas de pesos que aplica vLLM.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta frente a preguntas factuales; la tarjeta reporta 7 aciertos de 7 en un conjunto de respuestas tanto en NVFP4 como en BF16.
- Integracion con transformers y con text-generation-inference; la ficha indica compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de despliegue en vLLM con cuantizacion `modelopt_fp4`, pensado para servidores NVIDIA.
- Compatibilidad con flujos de agentes de programacion mediante instrucciones directas de despliegue.
- Capacidades del modelo base Qwen3-4B-Instruct-2507 (tool calling, agentes, multilingue) no verificadas en esta ficha; heredadas en teoria del modelo base, pero no disponibles en la documentacion proporcionada.

## Casos de uso

- Servicio conversacional de bajo coste en una GPU enterprise: el modelo se sirve con `vllm serve` en una unica NVIDIA H200 con 32.768 tokens de contexto, ocupando 2,82 GB de pesos y dejando el resto de la VRAM para el cache KV y batching.
- Despliegue en equipos suburbanos tipo DGX Spark: la model card indica perplejidad identica sobre DGX Spark que sobre H200 (16,1 WikiText-2 y 13,3 held-out), lo que permite llevar el modelo a estaciones de trabajo con GPU de consumo alto.
- Evaluacion y prototipado rapido de variantes cuantizadas: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas por tamano de fichero, utiles para comparar compresiones NVFP4 frente a otros esquemas antes de comprometerse con un despliegue.
- Backends para endpoints compatibles con Hugging Face: la etiqueta `endpoints_compatible` indica que la ficha cumple los requisitos para lanzarse como endpoint gestionado, util en entornos donde no se quiere operar la GPU directamente.
- Generacion de texto y respuestas en chat de produccion en entornos con licencia permisiva: Apache 2.0 permite redistribucion y modificacion sin clausulas adicionales, adecuada para integrar en productos comerciales.
- Pipelines de agentes de codigo que delegan el despliegue: la model card propone instruir a un agente de programacion para levantar el modelo en vLLM, escenario util en entornos de desarrollo interno con automatizacion de provisionamiento.
- Uso en entornos con memoria limitada al no funcionar cuantizacion´s W4A16: al mantener embeddings y `lm_head` en BF16 y solo 2,82 GB de pesos, encaja en GPU con 16-24 GB de VRAM reservando espacio para activaciones, con la penalizacion de perplejidad de 16,1 frente a 15,6 en BF16 en WikiText-2.

## Benchmarks y rendimiento

La model card publica una tabla de fidelidad frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,82 GB | 0,02818 | 0,06379 | 0,02857 | 0,04018 | 92,52 % | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA H200 | - | 15,6 | 13,1 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 16,1 | 13,3 |
| BF16, NVIDIA DGX Spark | - | 15,6 | 13,1 |

La propia model card advierte que la tabla redondea solo los pesos; con activaciones tambien en 4 bits, la perplejidad sobre DGX Spark subia a 16,9 y 13,8 frente a 16,1 y 13,3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 2,82 GB en NVFP4; el resto de la VRAM se destina a cache KV y activaciones (BF16), dimensionada por la longitud de contexto elegida (hasta 32.768 tokens segun la configuracion recomendada).
- GPU verificadas en la model card: NVIDIA H200 y NVIDIA DGX Spark, ambos con la misma perplejidad reportada.
- GPU recomendadas: cualquier NVIDIA con soporte de cuantizacion modelopt_fp4 en vLLM 0.35.0; no se documentan pruebas sobre Ampere, Ada, L40S, RTX 4090 ni otras referencias en la informacion disponible.
- Cabe en GPU de consumo: no disponemos de validacion del autor sobre RTX 4090 o similares; los 2,82 GB de pesos son compatibles con tarjetas de 24 GB, pero el formato NVFP4 depende del soporte de kernel en vLLM.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` (comando de la tarjeta), transformers como libreria (`library_name: transformers`) y text-generation-inference (etiqueta `text-generation-inference`). No se documentan soportes para llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | Modelo base Qwen3-4B (parametros exactos no disponibles) | 32.768 tokens en la configuracion recomendada | 2,82 GB | Apache 2.0 | NVFP4 W4A16, 36 capas cuantizadas, perplejidad 16,1 WikiText-2 |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | Qwen3-4B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Referencia de precision; perplejidad 15,6 WikiText-2, 13,1 held-out en H200 y DGX Spark |
| Otros cuantizados de Qwen3-4B-Instruct-2507 | Depende del esquema | Variable | Variable | Segun autor | No disponibles en la informacion proporcionada |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion frente a BF16: KL medio de 0,04018 y acuerdo top-1 del 92,52 %; la perplejidad en WikiText-2 sube de 15,6 a 16,1 y en held-out de 13,1 a 13,3.
- Si se sirve con activaciones tambien en 4 bits (no es el modo por defecto de la tarjeta), la perplejidad empeora hasta 16,9 y 13,8 en DGX Spark.
- La model card avisa de que el fichero `model.safetensors` fue reemplazado el 2026-12-22: las capas fusionadas por vLLM comparten ahora una escala y los ficheros no incluyen escalas de activacion. Descargas anteriores al 2026-12-22 no son comparables y deben repetirse.
- Requiere vLLM 0.35.0 o superior con soporte de `modelopt_fp4`; no se documenta compatibilidad con llama.cpp, Ollama, GGUF ni otros motores, lo que restringe el despliegue a entornos NVIDIA.
- Los idiomas soportados no estan documentados en la ficha; no se puede asumir cobertura multilingue del modelo base sin verificarla en la tarjeta de Qwen.
- No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas son de fidelidad frente a BF16 sobre textos de evaluacion.
- El modelo base Qwen3-4B-Instruct-2507 tiene sus propios sesgos y riesgos de alucinacion, no evaluados en la ficha del cuantizado.
- No hay informacion sobre el efecto de la cuantizacion en tool calling, agentes o razonamiento de multiples pasos; las etiquetas de la ficha no garantizan que esas capacidades se conserven intactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del cuantizado: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- Fichero de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL medio por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1 por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-top1-dark.png
