# Xylolabs/gemma-4-12B-it-Uncensored-NVFP4

## Resumen

`Xylolabs/gemma-4-12B-it-Uncensored-NVFP4` es una cuantizacion en NVFP4 (4 bits en pesos, W4A16) del modelo multimodal `google/gemma-4-12B-it`, publicada por Xylolabs. Ademas de cuantizar, el autor aplica una modificacion de tipo "abliterated/uncensored" que elimina los rechazos del modelo original: segun la model card, el modelo sin censurar pasa de 189 de 200 rechazos en HarmBench a 0 de 200, manteniendo el comportamiento en prompts seguros (XSTest) y en Alpaca (3 de 200 en ambos casos).

El modelo es any-to-any (texto, imagen y audio) y esta pensado para servirse con vLLM mediante el backend `modelopt_fp4`. El peso del repositorio es de 8,3 GB, con el modelo de lenguaje en 4 bits y los pesos de vision, audio y los embeddings de tokens en BF16. La cuantizacion reduce el tamano de 23,92 GB (BF16) a 8,25 GB, con un coste medido de perplexity del +13,5 % en respuestas de chat y +26,3 % en WikiText-2.

Es relevante para quien necesite desplegar un modelo multimodal de 12B en una sola GPU con requisitos de memoria reducidos y sin filtros de rechazo, aceptando la perdida de precision asociada a la cuantizacion de 4 bits y las implicaciones de la modificacion "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia Gemma 4, tag `gemma4_unified`) |
| Parametros totales | no disponible (la model card no indica el recuento; el nombre sugiere 12B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits con activaciones sin cuantizar); vision, audio y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria `transformers`, backend `modelopt_fp4` en vLLM) |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-12B-it` (commit `43c9d014b231`) y conserva su arquitectura multimodal: procesa texto, imagen y audio (pipeline `any-to-any`, tag `image-text-to-text`). Xylolabs no entrena desde cero: parte del modelo instruct ya entrenado, aplica una modificacion "abliterated/uncensored" (cuyo metodo exacto no se detalla en la model card) y despues cuantiza el modelo de lenguaje a NVFP4 mediante ModelOpt, dejando en BF16 los pesos de vision, audio y los embeddings de tokens.

La cuantizacion es de solo pesos (W4A16): los pesos se redondean a 4 bits y las activaciones no se cuantizan. El autor reporta metricas de fidelidad frente al modelo BF16 sin censurar: KL media de 0,76491 y acuerdo top-1 del 69,18 % sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens; 7 de 7 respuestas correctas en el conjunto de evaluacion de respuestas y 60 de 60 preguntas cortas correctas, igual que BF16. La KL media entre el modelo original y el sin censurar es de 0,0798. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el procedimiento de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional (modelo instruct).
- Procesamiento multimodal any-to-any: entrada de texto, imagen y audio.
- Generacion de codigo y matematicas: no disponible de forma explicita en la model card; se hereda del modelo base Gemma 4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo "uncensored": elimina los rechazos en prompts de HarmBench (0 de 200 frente a 189 de 200 del original).
- Compatible con endpoints (`endpoints_compatible`) y despliegue en vLLM con `modelopt_fp4`.

## Casos de uso

- Despliegue multimodal en una sola GPU: con 8,25 GB de pesos en NVFP4, el modelo cabe en GPUs de 16-24 GB y se sirve con `vllm serve ... --quantization modelopt_fp4`, reduciendo el coste de memoria frente a los 23,92 GB en BF16.
- Asistentes conversacionales sin filtros de rechazo: para aplicaciones de investigacion o contenido creativo donde se requiere que el modelo responda a prompts que el modelo original rechazaria (0 de 200 rechazos en HarmBench).
- Procesamiento de imagen y texto en pipelines any-to-any: descripcion de imagenes, preguntas visuales y tareas image-text-to-text con el mismo checkpoint.
- Entrada de audio: transcripcion o comprension de audio combinada con texto, ya que los pesos de audio se mantienen en BF16.
- Evaluacion de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, util para comparar el impacto de NVFP4 frente a BF16 en tareas de chat, WikiText-2 y texto held-out.
- Servicio con contexto extendido: el ejemplo de despliegue configura 32 768 tokens de longitud maxima y 4096 tokens por lote, adecuado para conversaciones largas o documentos extensos.
- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar el efecto de la ablacion de rechazos comparando con el modelo original (KL media de 0,0798 entre ambos).

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al modelo BF16 sin censurar (KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,25 GB | 0,73101 | 0,63073 | 0,93298 | 0,76491 | 69,18 % | 7/7 |

Perplexity en vLLM 0.35.0rc1.dev1031 sobre una NVIDIA DGX Spark (menor es mejor):

| Pesos | Tamano | Respuestas de chat | WikiText-2 | Texto held-out |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4 | 8,25 GB | 1,222 (+13,5 %) | 12 486 (+26,3 %) | 8 045 (+5,0 %) |
| Uncensored BF16 | 23,92 GB | 1,077 | 9 883 | 7 663 |

Rechazos (medidos sobre el modelo BF16 antes de cuantizar; no se repitio en este archivo):

| Modelo | HarmBench | XSTest, prompts seguros | Alpaca |
|---|---:|---:|---:|
| Original | 189 de 200 | 0 de 50 | 3 de 200 |
| Uncensored | 0 de 200 | 0 de 50 | 3 de 200 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,25 GB de pesos en NVFP4; con overhead de KV cache y activaciones BF16, el despliegue requiere mas memoria que el peso del archivo, pero no se da una cifra exacta en la model card.
- GPU recomendadas: el ejemplo oficial se ejecuta en una NVIDIA H200 con vLLM 0.35.0; las metricas de perplexity se midieron en una NVIDIA DGX Spark.
- GPU de consumo: con 8,25 GB de pesos es plausible en GPUs de 16-24 GB (por ejemplo RTX 4090), pero no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (unico backend documentado); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Uncensored-NVFP4 | no disponible (nombre sugiere 12B) | no disponible (ejemplo: 32 768) | NVFP4 W4A16 | apache-2.0 | Multimodal, sin censura, 8,25 GB |
| google/gemma-4-12B-it | no disponible | no disponible | BF16 | licencia Gemma 4 | Modelo base oficial, con filtros de rechazo |
| Uncensored BF16 (referencia del autor) | no disponible | no disponible | BF16 | apache-2.0 | 23,92 GB, sin cuantizar |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision: +13,5 % de perplexity en chat, +26,3 % en WikiText-2 y +5,0 % en texto held-out frente a BF16; el acuerdo top-1 es del 69,18 %.
- La modificacion "uncensored" elimina los rechazos (0 de 200 en HarmBench), lo que implica que el modelo puede generar contenido danino o inapropiado; requiere salvaguardas externas en produccion.
- La evaluacion de rechazos se hizo sobre el modelo BF16 antes de cuantizar y no se repitio en el archivo NVFP4.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni limitaciones de contexto.
- La licencia declarada es apache-2.0, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- El backend de cuantizacion `modelopt_fp4` esta documentado solo para vLLM; la compatibilidad con otras herramientas no esta confirmada.
- El recuento de parametros no esta verificado y no debe inferirse del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
