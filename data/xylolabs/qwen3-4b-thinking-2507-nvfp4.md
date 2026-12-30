# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Qwen3-4B-Thinking-2507-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen3-4B-Thinking-2507 de Qwen, publicada por Xylolabs. La cuantizacion se ha realizado con ModelOpt y reduce el peso total de los ficheros a 2,822 GB en un unico shard, manteniendo los embeddings atados (`embed_tokens`/`lm_head`) y las layer norms en BF16 para preservar la precision numerica.

El modelo resuelve el problema de desplegar un modelo de razonamiento de parametros moderados (4.000 millones, segun la nomenclatura oficial de Qwen) en GPUs con poca memoria, como una RTX 4090 o un NVIDIA DGX Spark, con una perdida de calidad medida y acotada: un KL medio de 0,02973 y un 93,11 % de acuerdo top-1 frente a BF16 sobre ventanas de 512 tokens en WikiText-2, chat y datos held-out.

Es relevante ahora porque permite ejecutar con vLLM (`--quantization modelopt_fp4`) un modelo con modo de razonamiento y contexto de 32.768 tokens en un entorno de 12 GB de VRAM, incluyendo la cache de un contexto completo de 32K (4,8 GB). La licencia Apache 2.0 y el soporte nativo en vLLM facilitan su uso en produccion y en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (familia Thinking-2507); cuantizacion W4A16 NVFP4 con ModelOpt |
| Parametros totales | 4B (nomenclatura del modelo base); recuento oficial no disponible. Recuento sin verificar indicado por el autor |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (max-model-len usado en vLLM; segun la documentacion del modelo base) |
| Tipos de cuantizacion | NVFP4 W4A16 (weights en FP4, activaciones en BF16); embeddings atados y layer norms en BF16; tag del repo clasificado como 8-bit |
| Idiomas soportados | no disponibles en la informacion de la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen/Qwen3-4B-Thinking-2507 (revision `768f209d9e`) realizada con ModelOpt en el esquema `W4A16_NVFP4`: los pesos de las matrices lineales se almacenan en precision FP4 de NVIDIA (NVFP4), mientras que las activaciones y las capas sensibles (layer norms y embeddings atados) permanecen en BF16. El autor indica que las capas que vLLM fusiona comparten una sola escala, y que el fichero `model.safetensors` se reemplazo el 22 de diciembre de 2026 por esa razon.

Los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, estrategia de post-entrenamiento como RLHF o DPO) no aparecen en la informacion proporcionada; solo se enlaza la model card original de Qwen. La innovacion destacable del checkpoint cuantizado es la conservacion de la calidad en PCQ: frente a BF16, con las escalas que aplica vLLM, el modelo logra 0,02973 de KL medio y 93,11 % de acuerdo top-1, con perplejidad de 17,9 frente a 17,2 en BF16 sobre WikiText-2, y de 15,1 frente a 14,8 en el conjunto held-out, tanto en NVIDIA H200 como en NVIDIA DGX Spark.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think heredadas del modelo base Qwen3 Thinking.
- Razonamiento matematico y de logica derivado de la familia Qwen3-4B-Thinking-2507.
- Generacion de codigo: se ofrece una plantilla de prompt para que agentes de programacion lancen el modelo en vLLM.
- Conversacional multi-turno (etiqueta `conversational` en el repo).
- Uso en pipelines de text-generation-inference y compatibility con endpoints (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento en local sobre GPU de consumo: el modelo cuantizado se sirve con `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768` en una GPU de 12 GB, lo que permite ejecutar un modelo de razonamiento de 4B con contexto completo en una RTX 4090 o equipos equivalentes.
- Agentes de programacion: la model card propone dar al agente de codigo un prompt que arranca el modelo en vLLM; es adecuado porque el checkpoint funciona con la ruta `modelopt_fp4` de vLLM y se integra como backend de un agente local.
- Procesamiento de documentos largos: con 32.768 tokens de contexto en el arranque de vLLM, el modelo puede analizar contratos, informes o codebases rara vez divididos en fragmentos.
- Despliegue en NVIDIA DGX Spark: el autor la reporta con las mismas cifras de perplejidad que en H200, lo que permite homogeneizar un entorno de desarrollo con un equipo de escritorio DGX Spark y un nodo H200.
- Evaluacion rapidas de calidad entre cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y acuerdo top-1 por tamano, utiles para elegir un punto de equilibrio entre tamaño y precision.
- Prototipado de chat con TGI: la etiqueta `text-generation-inference` y `endpoints_compatible` permiten conectarlo a clientes de chat sin escribir un servidor propio.
- Investigacion sobre cuantizacion NVFP4: usar este checkpoint como referencia reproducible de W4A16 frente a BF16 con las mismas ventanas de 512 tokens y las mismas condiciones (H200 y DGX Spark).

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a la fidelidad de la cuantizacion frente a BF16, no a resultados de tareas estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano | 2,82 GB | no disponible |
| WikiText-2 KL | 0,02723 | 0 (referencia) |
| Chat KL | 0,03513 | 0 (referencia) |
| Held-out KL | 0,02683 | 0 (referencia) |
| KL medio | 0,02973 | 0 (referencia) |
| Acuerdo top-1 | 93,11 % | 100 % (referencia) |
| Perplejidad WikiText-2 (H200) | 17,9 | 17,2 |
| Perplejidad held-out (H200) | 15,1 | 14,8 |
| Perplejidad WikiText-2 (DGX Spark) | 17,9 | 17,2 |
| Perplejidad held-out (DGX Spark) | 15,1 | 14,8 |

Las metricas se han calculado sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, como se indica en BENCHMARKS.md.

## Requisitos de hardware

- VRAM estimada: 2,8 GB de pesos mas 4,8 GB de cache para un contexto de 32K; con los buffers de vLLM el autor recomienda planificar 12 GB de GPU.
- GPU recomendadas: NVIDIA H200 (configuracion de referencia probada por el autor), NVIDIA DGX Spark (tambien probada con las mismas cifras) y, por requisito de 12 GB, una RTX 4090.
- ¿Cabe en GPU de consumo?: si, en tarjetas con 12 GB o mas de VRAM, siempre que el kernel NVFP4 sea compatible; no se especifican requisitos de arquitectura (Blackwell) en la informacion disponible, salvo que las pruebas son en H200 y DGX Spark.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` es la ruta documentada; tambien se etiqueta text-generation-inference y endpoints compatibles. No se documenta soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponible; no se publican medidas de tokens por segundo ni latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo compara el checkpoint contra su version BF16 (Qwen/Qwen3-4B-Thinking-2507), que es el modelo base cuantizado.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: 93,11 % de acuerdo top-1 frente a BF16; no es equivalente al modelo original en tareas sensibles a precision.
- Riesgo de alucinacion: inherente a modelos generativos de 4B, sin datos especificos publicados para este momento; ademas, el modo thinking puede producir razonamientos erroneos que no se detectan facilmente.
- Limitacion de idiomas: no se documenta en la informacion disponible, por lo que no se puede garantizar el rendimiento multilingue del checkpoint.
- Requiere hardware NVIDIA compatible con NVFP4 y la ruta `modelopt_fp4` de vLLM 0.35.0 o posterior; no se documentan otras rutas.
- Etiquetado como 8-bit en el repo pese a ser NVFP4 W4A16; conviene verificar las escalas y el formato antes de desplegar.
- Licencia Apache 2.0 con aviso adicional (NOTICE) del modelo base; revisar las condiciones del modelo original Qwen3-4B-Thinking-2507 antes de uso comercial.
- El fichero `model.safetensors` fue reemplazado el 22 de diciembre de 2026 para unificar escalas en las capas que vLLM fusiona; si se tiene una copia anterior hay que descargarla de nuevo.
- El recuento de parametros que aparece en el repo esta sin verificar, segun la propia informacion de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion del model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
