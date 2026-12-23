# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion weight-only en formato NVFP4 (W4A16_NVFP4) del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, un transformer de arquitectura MoE orientado a generacion de codigo y tareas conversacionales. La cuantizacion la publica Xylolabs y se distribuye en safetensors en formato NVIDIA ModelOpt, con 18,094 GB repartidos en 4 shards frente a los 61,067 GB del modelo base en BF16.

El modelo reduce el peso de los expertos MoE enrutados a FP4 con grupos de 16, mientras que la atencion, los routers, los embeddings, las normas y la cabeza lm_head permanecen en BF16/FP32. Esta combinacion busca mantener la fidelidad numerica en las capas mas sensibles al mismo tiempo que recorta aproximadamente un 70 % el espacio de pesos, lo que facilita el despliegue en GPUs con poca memoria o en nodos como el NVIDIA DGX Spark.

Es relevante ahora porque el ecosistema de inferencia (vLLM con `--quantization modelopt`) ya soporta este formato de forma nativa, y porque el autor publica metricas de divergencia KL y acuerdo top-1 frente al modelo BF16, algo poco habitual en cuantizaciones de este tipo. La licencia Apache 2.0 heredada del modelo base permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | No disponible de forma verificada (el recuento de parametros de la ficha de HF no esta verificado; el nombre indica familia 30B-A3B del modelo base) |
| Parametros activos | No disponible de forma verificada (el nombre del modelo base sugiere 3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16_NVFP4), expertos MoE en grupos de 16; atencion, routers, embeddings, normas y lm_head en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVIDIA ModelOpt), 18,094 GB en 4 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3-Coder, disenado para generacion de codigo y conversacion. La cuantizacion aplicada por Xylolabs es weight-only: los pesos de los expertos enrutados se almacenan en FP4 con escalas por grupo de 16, mientras que las activaciones se mantienen en BF16 (de ahi la notacion W4A16). Las capas de atencion, los routers de enrutamiento MoE, los embeddings, las capas de normalizacion y la cabeza de salida lm_head se conservan en BF16/FP32 para no degradar las decisiones de enrutamiento ni la proyeccion final.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; esos datos corresponden a la model card de Qwen y no aparecen en la informacion proporcionada. La cuantizacion se genero con NVIDIA ModelOpt y el autor indica que el 2026-12-23 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala, corrigiendo una perdida de precision significativa con los ficheros anteriores.

## Capacidades

- Generacion de texto y codigo, con foco en tareas de programacion segun el nombre y los tags del modelo base (`code`).
- Razonamiento conversacional multi-turno y modo instruct (`Instruct` en el nombre del modelo base).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, aunque es una capacidad habitual de la familia Qwen3-Coder.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en la ficha.
- Capacidad especial de cuantizacion: inferencia en FP4 con activaciones BF16, compatible con vLLM mediante `--quantization modelopt`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de autocompletado y generacion de codigo en IDE: el modelo puede servir peticiones de completado con 32.768 tokens de contexto en una unica GPU de gama alta o en un nodo DGX Spark, gracias a que los pesos ocupan 18,09 GB en lugar de 61,07 GB en BF16.
- Asistente de revision de codigo en pipelines de CI/CD: al ejecutarse con vLLM y soportar contexto largo, puede analizar diffs y ficheros completos de un repositorio pequeno en una sola pasada.
- Chat tecnico de atencion a desarrolladores: el modelo base es instruct y conversacional, por lo que puede gestionar conversaciones multi-turno sobre APIs, errores de compilacion o configuracion de infraestructura.
- Generacion de tests unitarios y documentacion: la combinacion de codigo y contexto de 32k permite pasar una funcion o un modulo y obtener pruebas y docstrings coherentes con el estilo del proyecto.
- Despliegue en entornos con VRAM limitada: la cuantizacion W4A16 reduce el requisito de memoria a aproximadamente 18 GB de pesos, lo que permite ejecutar el modelo en GPUs de 24 GB o en nodos tipo DGX Spark donde el BF16 no cabria.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y acuerdo top-1 frente a BF16, por lo que el modelo sirve como referencia para medir el impacto de NVFP4 en tareas de generacion de codigo.
- Prototipado de agentes de codigo: si se confirma el soporte de tool calling del modelo base, podria integrarse en bucles de agente que ejecutan comandos y editan ficheros, aunque esta capacidad no esta verificada en la informacion disponible.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM.

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 18,09 GB | 61,07 GB |
| WikiText-2 KL | 0,03263 | referencia |
| Chat KL | 0,03499 | referencia |
| Held-out KL | 0,03222 | referencia |
| Mean KL | 0,03328 | referencia |
| Top-1 agreement | 93,16 % | referencia |
| Respuestas correctas | 6/7 | 6/7 |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 14,3 | 13,9 |
| Perplejidad held-out (vLLM, DGX Spark) | 11,9 | 11,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden la degradacion introducida por la cuantizacion, no la calidad absoluta del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,094 GB en NVFP4; hay que sumar la cache KV para 32.768 tokens de contexto y el overhead de vLLM, por lo que el total realista supera los 20 GB.
- GPU recomendadas: el autor valida el despliegue en un NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031; tambien son candidatas GPUs con soporte nativo de FP4 (familia Blackwell) y, en general, cualquier GPU con al menos 24 GB de VRAM.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores (por ejemplo RTX 4090 o RTX 5090), siempre que el runtime soporte el formato ModelOpt/NVFP4; no se confirma compatibilidad en GPUs consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt --max-model-len 32768` es el metodo documentado. No se mencionan llama.cpp, Ollama ni TGI como compatibles con este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | No verificado (familia 30B-A3B) | 32.768 tokens (configurado en vLLM) | safetensors ModelOpt NVFP4, 18,09 GB | Apache 2.0 | Hugging Face, 363 descargas |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | No verificado (familia 30B-A3B) | No disponible en la informacion proporcionada | safetensors BF16, 61,07 GB | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | No verificado | No disponible | No disponible | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia cuantizacion; no se han proporcionado datos de alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia media de KL de 0,03328 y un acuerdo top-1 del 93,16 % frente a BF16; en tareas sensibles a precision numerica puede haber degradacion apreciable.
- Los ficheros se reemplazaron el 2026-12-23 para corregir un problema de escalas en capas fusionadas por vLLM; versiones anteriores presentaban una precision mucho menor, por lo que hay que verificar la fecha de descarga.
- El formato NVFP4/ModelOpt requiere runtimes con soporte especifico (vLLM con `--quantization modelopt`); no es portable a llama.cpp, Ollama o TGI segun la informacion disponible.
- No se listan idiomas soportados ni se documentan sesgos conocidos en la informacion proporcionada.
- El riesgo de alucinacion del modelo base no se cuantifica en la informacion disponible.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los ficheros LICENSE, NOTICE y MANIFEST del repositorio.
- El modelo esta orientado a codigo y conversacion; no se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-coder-30b-a3b-instruct-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
