# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Mistral-7B-Instruct-v0.3-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de punto flotante con escalas de bloque) del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. Se trata de una exportacion de pesos cuantizados con ModelOpt (`W4A16_NVFP4`) que reduce el modelo original de 7.000 millones de parametros a un unico shard de 4,463 GB, manteniendo `embed_tokens`, `lm_head` y las normalizaciones de capa en BF16 para preservar la precision.

El modelo hereda todas las capacidades del Mistral-7B-Instruct-v0.3 original: generacion de texto conversacional, razonamiento, generacion de codigo y soporte de tool calling, con una ventana de contexto de 32.000 tokens. Su relevancia actual radica en que permite servir el modelo en GPUs de gama consumer o en aceleradores de NVIDIA con soporte nativo de FP4 (como H200 o DGX Spark) con una degradacion de calidad medida muy baja: una divergencia KL media de 0,02513 y un acuerdo top-1 del 93,04% respecto a BF16.

La cuantizacion esta pensada para despliegue con vLLM, que en la version 0.35.0 arranca el modelo con el flag `--quantization modelopt_fp4`. Segun la model card, la huella completa de despliegue (pesos de 4,5 GB mas 4,3 GB de cache para un contexto de 32K) aconseja planificar una GPU de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7B (modelo base); cuantizado en NVFP4 con capas selectas en BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (cache de 4,3 GB para 32K) |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt), activaciones de 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible (no indicado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4,463 GB) |
| Tamano del repo | 4,5 GB |
| Requisitos de despliegue | vLLM 0.35.0 con `--quantization modelopt_fp4` |
| Revision fuente | c170c708c41dac9275d15a8fff4eca08d52bab71 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3: un transformer decoder-only de 7.000 millones de parametros con la innovacion de attention deslizante (sliding window attention) y RoPE, que le permite procesar secuencias de hasta 32.000 tokens. Esta version no modifica la arquitectura, sino que reemplaza los pesos en BF16 del modelo original por pesos cuantizados en NVFP4 usando el toolkit ModelOpt de NVIDIA.

La cuantizacion aplica un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) con escalas de bloque. Segun la model card, `embed_tokens`, `lm_head` y las normalizaciones de capa se mantienen en BF16. Los datos de entrenamiento del modelo base no se detallan en la informacion disponible: la model card remite a la ficha de mistralai/Mistral-7B-Instruct-v0.3 y no incluye composicion de dataset, numero de tokens ni si hubo RLHF o DPO. La unica informacion de calidad es la validacion post-cuantizacion frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens.

La innovacion tecnica principal es el formato NVFP4, especifico de hardware NVIDIA de nueva generacion, que permite servir el modelo con pesos de 4 bits y escalas compartidas por bloque. La model card indica que en 2026-12-22 se reemplazo `model.safetensors` para que las capas que vLLM fusiona compartan escala; se recomienda redescargar el modelo si se tiene una copia anterior.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct original.
- Razonamiento y resolucion de problemas de matematicas y codigo (capacidades del modelo base).
- Soporte de tool calling y function calling, segun la ficha original de Mistral-7B-Instruct-v0.3.
- Ventana de contexto de 32.000 tokens apta para documentos largos y conversaciones extensas.
- Compatible con el pipeline de text-generation-transformers y endpoints de Hugging Face.
- Despliegue optimizado en vLLM con cuantizacion NVFP4 nativa.
- Capacidades multilingues: no detalladas en la model card, heredadas del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de 32.000 tokens, suficiente para hilos largos e historial de cliente, y cabe en GPUs de 12 GB.
- Generacion de codigo asistida: soporta tool calling y comparte arquitectura con el modelo Instruct base, lo que permite integrarlo en asistentes de programacion con bucles de llamada a herramientas.
- On-premise en entornos con GPU consumer: la huella de 4,5 GB de pesos y la recomendacion de 12 GB de GPU lo hacen desplegable en tarjetas de gama media siempre que tengan soporte NVFP4 o el backend vLLM adecuado.
- Servicio de inferencia en NVIDIA H200 o DGX Spark: la model card valida el modelo en vLLM 0.35.0 en ambos aceleradores con perplexity equivalente a BF16 (9,81 y 5,55 frente a 9,87 y 5,52).
- Clasificacion y resumen de documentos largos: la ventana de 32K permite procesar contratos, articulos o informes completos en una sola pasada.
- Integracion en pipelines CI/CD de asistentes de codigo: el modelo se sirve como endpoint compatible con TGI y transformers, lo que simplifica su incorporacion a sistemas de revision automatizada.
- Prototipado rapido de agentes: el soporte de tool calling y el bajo requisito de memoria permiten desplegar agentes ligeros sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas como MMLU o HumanEval.

| Quantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,46 GB | 0,02199 | 0,02519 | 0,02820 | 0,02513 | 93,04% |

| Servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 9,81 | 5,55 |
| BF16, NVIDIA H200 | - | 9,87 | 5,52 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 9,81 | 5,55 |
| BF16, NVIDIA DGX Spark | - | 9,87 | 5,52 |

Las diferencias de perplexity entre NVFP4 y BF16 son de 0,06 puntos en WikiText-2 y 0,03 en held-out. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,5 GB de pesos mas 4,3 GB de cache para un contexto de 32K, mas los buffers de vLLM; la model card recomienda planificar una GPU de 12 GB.
- GPU validadas: NVIDIA H200 (arranque de vLLM 0.35.0 en una sola GPU) y NVIDIA DGX Spark.
- GPU consumer: el modelo es viable en tarjetas de gama media con 12 GB o mas, siempre que el backend soporte NVFP4; la model card no detalla tarjetas consumer concretas.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; la libreria declarada es transformers y el pipeline text-generation, con compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo incluye los comandos de arranque y las metricas de calidad, no datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-NVFP4 | 7B | 32K | NVFP4 W4A16, 4,46 GB | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | 32K | BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 en GGUF (4-8 bits) | 7B | 32K | GGUF Q4/Q8 | Apache 2.0 | Hugging Face |

El modelo NVFP4 reduce la huella de pesos respecto al BF16 original aproximadamente a la mitad (4,46 GB frente al tamano tipico de un 7B en BF16) con una divergencia KL media de 0,02513 y un acuerdo top-1 del 93,04%. Frente a las cuantizaciones GGUF convencionales, NVFP4 esta disenado para aceleradores NVIDIA con soporte FP4 y requiere vLLM con el plugin modelopt, mientras que GGUF funciona en llama.cpp y Ollama. No se dispone de datos de benchmarks de tareas comparativos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medida de calidad: 0,02513 de KL medio y 93,04% de acuerdo top-1 frente a BF16; no es una perdida nula.
- Requiere soporte hardware y software especifico: vLLM 0.35.0 con `--quantization modelopt_fp4` y GPU NVIDIA compatibles con NVFP4; no funciona en llama.cpp ni en GPUs sin soporte FP4.
- En 2026-12-22 se reemplazo `model.safetensors`; las copias descargadas antes de esa fecha pueden dar resultados incorrectos en vLLM y deben redescargarse.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion; el modelo base Mistral-7B-Instruct-v0.3 tiene limitaciones tipicas de un modelo de 7B en razonamiento complejo y conocimiento factual.
- El contexto maximo de 32.000 tokens consume 4,3 GB de cache adicionales; con contextos largos la memoria total puede superar los 12 GB si los buffers de vLLM son grandes.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repo para condiciones de atribucion.
- La model card advierte que la revision del modelo base es `c170c708c41dac9275d15a8fff4eca08d52bab71`, lo que fija la compatibilidad con esa version concreta de Mistral-7B-Instruct-v0.3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
