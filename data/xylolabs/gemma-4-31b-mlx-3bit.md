# Xylolabs/gemma-4-31B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-3bit` es una cuantizacion a 3 bits en formato MLX de `google/gemma-4-31B`, el modelo multimodal de Google DeepMind dentro de la familia Gemma 4. Lo publica Xylolabs (repositorio `XylolabsInc/tensix-bfp-gptq`) y esta orientado a ejecucion local en hardware Apple Silicon mediante `ml-explore/mlx-lm`, con un tamano de pesos de 15,19 GB.

El modelo base es multimodal de entrada texto-imagen (pipeline `image-text-to-text`) con salida de texto, ventana de contexto de hasta 256K tokens en los modelos medianos de la familia y soporte de mas de 140 idiomas. La familia Gemma 4 combina arquitecturas densas y MoE, atencion hibrida (sliding window local intercalada con atencion global, con la ultima capa siempre global), modos de razonamiento configurables, soporte nativo de function calling y del rol `system`.

La relevancia de esta ficha concreta es practica: permite ejecutar un modelo de 31B en equipos con memoria unificada limitada, a costa de una perdida medible de fidelidad frente a BF16 (KL de 0,104 en WikiText-2 y 87,33 % de acuerdo top-1). Es un compromiso de memoria, no una version equivalente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global); familia con variantes densas y MoE |
| Parametros totales | 31B (segun el nombre del modelo base `gemma-4-31B`; el recuento del repo no esta verificado) |
| Parametros activos | No disponible (no se especifica si esta variante de 31B es densa o MoE) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 |
| Tipos de cuantizacion | 3 bits (esta publicacion); la serie de Xylolabs incluye tambien 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4); no se detalla lista por modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), libreria `mlx`; tamano del repo 15,2 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados para reducir el consumo de memoria en contextos largos. La familia Gemma 4 se publica en variantes densas y MoE, en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con variantes preentrenadas e instruidas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esa informacion no aparece en la documentacion proporcionada. La cuantizacion de Xylolabs se realiza sobre el checkpoint `google/gemma-4-31B` (revision `5bbc2fb1c1b2`) y se evalua frente a BF16 en WikiText-2, conversacion y texto retenido, midiendo divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto y razonamiento, con modos de pensamiento configurables (etiquetas think) en toda la familia Gemma 4.
- Entrada multimodal de texto e imagen con soporte de relaciones de aspecto y resolucion variables; la familia soporta ademas video, y audio de forma nativa en los modelos E2B, E4B y 12B (no confirmado para esta variante de 31B).
- Generacion de codigo y capacidades agenticas, con soporte nativo de function calling.
- Razonamiento multi-paso y flujos de agente autonomo.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Contexto largo de hasta 256K tokens en los modelos medianos de la familia.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: con 15,19 GB de pesos, el modelo cabe en equipos Apple Silicon de 32 GB o mas, permitiendo inferencia privada sin GPU dedicada mediante `mlx_lm.generate`.
- Asistente multimodal de escritorio: analisis de capturas de pantalla, documentos escaneados o diagramas combinado con preguntas en lenguaje natural, aprovechando el pipeline `image-text-to-text`.
- Generacion de codigo asistida en el IDE: el soporte nativo de function calling y el modo de razonamiento permiten integrarlo en flujos de autocompletado y refactorizacion con llamadas a herramientas.
- Agentes autonomos de varios pasos: la ventana de 256K tokens y el rol `system` nativo facilitan mantener instrucciones persistentes y trazas largas de herramientas.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion sobre contratos, informes o expedientes que superan la ventana de modelos de 8K-32K.
- Atencion al cliente multilingue: conversaciones multi-turno en mas de 140 idiomas con contexto extenso, desplegables en infraestructura propia.
- Prototipado e investigacion: la cuantizacion a 3 bits permite experimentar con un modelo de 31B en portatiles antes de escalar a cuantizaciones de 4, 6 u 8 bits o al modelo BF16.

## Benchmarks y rendimiento

Evaluacion de cuantizacion medida en NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 15,19 GB | 0,104080 | 87,33 % | 0,056169 | 90,75 % | 0,114637 | 87,53 % | 7/7 |
| Xylolabs MLX 4-bit | 17,73 GB | 0,031661 | 93,23 % | 0,021049 | 94,20 % | 0,032489 | 92,84 % | no disponible |
| Xylolabs MLX 6-bit | 25,88 GB | 0,004053 | 97,15 % | 0,002018 | 98,24 % | 0,003243 | 97,22 % | 7/7 |
| Xylolabs MLX 8-bit | 32,60 GB | 0,002090 | 97,67 % | 0,001199 | 98,45 % | 0,001777 | 97,94 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden unicamente la fidelidad de la cuantizacion respecto a BF16.

## Requisitos de hardware

- VRAM/memoria estimada: 15,19 GB solo para pesos en 3 bits; hay que anadir la cache KV para contextos largos (hasta 256K tokens), por lo que en la practica se recomienda un minimo de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada (la libreria `mlx` esta pensada para chips M-series). Las mediciones de accuracy se realizaron en NVIDIA H200, pero el despliegue previsto es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 32 GB o mas; no se proporcionan datos para GPUs NVIDIA consumer con este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-31B-MLX-3bit --prompt "Hello"`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas de la misma serie si hay mas memoria: 4 bits (17,73 GB), 6 bits (25,88 GB) y 8 bits (32,60 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B MLX 3-bit | 31B | hasta 256K | 87,33 % | Apache 2.0 | MLX, 15,19 GB |
| Xylolabs gemma-4-31B MLX 4-bit | 31B | hasta 256K | 93,23 % | Apache 2.0 | MLX, 17,73 GB |
| Xylolabs gemma-4-31B MLX 6-bit | 31B | hasta 256K | 97,15 % | Apache 2.0 | MLX, 25,88 GB |
| Xylolabs gemma-4-31B MLX 8-bit | 31B | hasta 256K | 97,67 % | Apache 2.0 | MLX, 32,60 GB |
| google/gemma-4-31B (BF16) | 31B | hasta 256K | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de comparacion con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits implica una degradacion notable: 87,33 % de acuerdo top-1 en WikiText-2 y KL de 0,104, frente al 97,67 % del 8-bit. No es recomendable para tareas sensibles a la precision sin validacion previa.
- El propio autor la etiqueta como opcion "for memory-limited use" y por debajo de 4,5 bits por peso.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad para esta cuantizacion; la degradacion por cuantizacion puede amplificarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: la familia declara mas de 140 idiomas, pero no hay evaluacion por idioma de esta cuantizacion concreta; el rendimiento en idiomas distintos del ingles puede degradarse mas que en las metricas agregadas.
- Contexto: aunque la arquitectura soporta hasta 256K tokens, la memoria adicional de la cache KV puede hacer inviable ese contexto en equipos de 32 GB con pesos de 15 GB.
- Licencia: Apache 2.0, permisiva para uso comercial; conviene revisar igualmente los terminos del modelo base de Google.
- Dependencia de plataforma: el formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es portable directamente a servidores x86 con CUDA.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
