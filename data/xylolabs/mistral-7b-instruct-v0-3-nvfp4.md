# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo instruct mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs. Se trata de un transformer decoder-only de 7.000 millones de parametros (segun el modelo base) destinado a generacion de texto conversacional, donde solo los pesos lineales se cuantizan a 4 bits en formato FP4 de NVIDIA mientras las normas de capa, `embed_tokens` y `lm_head` se mantienen en BF16, dando un fichero unico de 4,463 GB. La cuantizacion se ha generado con ModelOpt (`W4A16_NVFP4`) y esta disenada para ejecutarse en vLLM con la opcion `--quantization modelopt_fp4`.

El modelo resuelve el problema del coste de memoria y del ancho de banda para servir un LLM de 7B en produccion, manteniendo una divergencia KL media de 0,02513 frente a la version BF16 y un 93,04% de agreement top-1 sobre 159 ventanas de 512 tokens. Es relevante ahora porque las GPU Blackwell y sus equivalentes (H200, DGX Spark) soportan aritmetica FP4 nativa, y esta ficha proporciona numeros reproducibles de perplejidad y KL junto con un comando de arranque de vLLM, lo que facilita evaluar el impacto real de la cuantizacion antes de desplegar.

La licencia es Apache 2.0, heredada del modelo original de Mistral AI, y el repositorio tiene 551 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con cuantizacion NVFP4 W4A16 |
| Parametros totales | ~7.000 millones (segun modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (segun modelo base; no confirmado en la ficha del repo) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en FP4, activaciones en BF16); normas, `embed_tokens` y `lm_head` en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4,463 GB), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only con atencion full (no sliding window), GQA y tokenizer v3 de Mistral, ajustado para instrucciones. Sobre ese modelo, Xylolabs aplica una cuantizacion post-entrenamiento con ModelOpt en el esquema `W4A16_NVFP4`: los pesos de las proyecciones lineales se almacenan en FP4 con escalas de bloque, mientras que las activaciones se computan en BF16 y las capas sensibles (`embed_tokens`, `lm_head` y layer norms) permanecen en precision completa para contener la perdida de calidad. La revision fuente de los pesos originales es `c170c708c41dac9275d15a8fff4eca08d52bab71`.

No se proporcionan datos de entrenamiento propios de esta version: la cuantizacion es post-entrenamiento y no se indica el numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo original. Como innovacion tecnica destacable, la ficha reporta que las capas que vLLM fusiona comparten una misma escala (`model.safetensors` se reemplazo el 2026-12-22 para aplicar este ajuste), lo que evita divergencias numericas al servir con kernels fusionados. Tambien se documentan mediciones de KL y agreement top-1 usando exactamente las escalas que aplica vLLM, lo que hace las cifras directamente verificables.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Razonamiento general, redaccion y respuesta a preguntas de conocimiento.
- Generacion de codigo, aunque es un modelo de 7B y no un modelo especializado en codigo.
- Capacidad de math basica e intermedia sin herramientas externas (limitada por tamano).
- Soporte de tool calling y function calling heredado de Mistral-7B-Instruct-v0.3 (tokenizer v3 incluye tokens de llamada a herramientas).
- Uso en pipelines de agentes y razonamiento multi-paso, aunque sin modo "thinking" explicito.
- Multilingue de facto por el modelo base, pero sin lista de idiomas confirmada en esta ficha.
- Sin capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.000 tokens de contexto sobre GPU de NVIDIA con soporte FP4, ofreciendo respuestas coherentes con coste de memoria reducido (4,46 GB de pesos).
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y puede invocarse como servicio vLLM detras de un CLI o bot de revision, con perplejidad equiparable a BF16 (9,81 frente a 9,87 en WikiText-2).
- Extraccion estructurada de informacion sobre documentos largos: con contexto de 32k y cuantizacion W4A16, es viable procesar informes largos en un unico prompt sin segmentar.
- Asistente interno self-hosted: para equipos con una sola GPU de datacenter o un DGX Spark, el modelo cabe comodamente y ofrece licencia Apache 2.0 sin restricciones de uso comercial.
- Prototipado rapido de agentes con function calling: gracias al comando `vllm serve ... --quantization modelopt_fp4` se puede levantar en minutos y sustituir por BF16 si hace falta mas precision.
- Clasificacion y enrutado de tickets: se pueden usar prompts cortos con etiquetas predefinidas y comparar el KL medio (0,02513) frente a BF16 para validar que no degrada la decision.
- Chat embebido en aplicaciones con presupuesto de VRAM ajustado: los 4,46 GB de pesos permiten compartir GPU con otras cargas pequenas.

## Benchmarks y rendimiento

| Modelo / configuracion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) frente a BF16 | 4,46 GB | 0,02199 | 0,02519 | 0,02820 | 0,02513 | 93,04% | 6/7 |

| Servido en vLLM | Redondeo | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 9,81 | 5,55 |
| BF16, NVIDIA H200 | - | 9,87 | 5,52 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 9,81 | 5,55 |
| BF16, NVIDIA DGX Spark | - | 9,87 | 5,52 |

Las mediciones se realizaron sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 4,463 GB; en vLLM hay que anadir cache KV (dependiente del contexto) y overhead de runtime, por lo que 8.000 MB son un minimo practico para contextos cortos.
- GPU recomendadas: NVIDIA H200 (el autor confirma arranque en vLLM 0.35.0 sobre una H200) y NVIDIA DGX Spark; en general, GPU con soporte FP4 nativo.
- Consumidor: la cuantizacion W4A16 depende del backend `modelopt_fp4` de vLLM, por lo que las RTX de consumo no estan confirmadas como soportadas; no se dispone de datos de ejecucion en RTX 4090 en la informacion proporcionada.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 --quantization modelopt_fp4`), transformers y endpoints compatibles con text-generation-inference. llama.cpp, Ollama y TGI nativo no estan documentados para NVFP4 en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion indicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 | ~7B | 32k (heredado) | NVFP4 W4A16 (4,46 GB) | Apache 2.0 | Hugging Face + vLLM |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7B | 32k | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ/AWQ/GGUF) | ~7B | 32k | 4-8 bits | Apache 2.0 | Hugging Face; no detalladas en esta ficha |

La ventaja principal de NVFP4 es el ahorro de peso (4,46 GB frente a ~14,5 GB en BF16) con Mean KL de 0,02513 y 93,04% de top-1 frente a BF16. No se han publicado comparativas frente a otros esquemas de cuantizacion en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Mistral-7B-Instruct-v0.3; la ficha no documenta analisis adicionales.
- Riesgo de alucinacion: tipico de un modelo instruct de 7B; conviene anadir verificacion y footers en produccion.
- Idiomas: no se ha publicado la lista de idiomas soportados en esta ficha.
- Contexto: los 32k de mistral v0.3 son un limite tecnico, pero la calidad efectiva mas alla de 8-16k no esta verificada en la ficha.
- Licencia: Apache 2.0 permite uso comercial sin restricciones derivadas del modelo base; no obstante, el uso de kernels NVFP4 y ModelOpt puede tener condiciones adicionales propias de NVIDIA que no cubre la licencia del modelo.
- Caveat de produccion: la ficha indica que la cuantizacion se ha validado con las escalas que aplica vLLM; servirla con otros motores o versiones de vLLM distintas de la probada puede alterar las cifras de KL y perplejidad.
- Caveat de compatibilidad: es necesario `--quantization modelopt_fp4` en vLLM; sin esa opcion el modelo no se carga correctamente.
- Advertencia de revision: `model.safetensors` se reemplazo el 2026-12-22; si tienes copias antiguas, hay que volver a descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq (asset citado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
- Imagen Mean KL: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Imagen Top-1: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/resolve/main/accuracy-top1-dark.png
