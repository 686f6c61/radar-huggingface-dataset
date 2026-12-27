# Xylolabs/Qwen3.5-2B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs el 5 de diciembre de 2026. Se trata de una version de precision mixta (3 y 4 bits en grupos de 64, embeddings y LM head en 6 bits, normalizaciones en BF16) generada mediante tecnicas de cuantizacion OBS/GPTQ, pensada para ejecucion en Apple Silicon a traves de la libreria mlx-lm.

El modelo base Qwen3.5-2B, desarrollado por Alibaba Qwen, es un modelo causal de 2.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion con compuertas, con una ventana de contexto nativa de 262.144 tokens. Su relevancia actual radica en que permite ejecutar un modelo de contexto muy largo en equipos con memoria unificada limitada (el repositorio pesa 0,9 GB), a costa de una perdida apreciable de fidelidad frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor.

La cuantizacion de 3 bits esta explicitamente etiquetada por el autor como recomendada para entornos con restricciones de memoria («below 4.5 bits per weight: for memory-limited use»), lo que la situa como una opcion de compromiso entre huella de memoria y calidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con bloques FFN; incluye Vision Encoder en el modelo base y MTP (multi-token prediction) entrenado en varios pasos |
| Parametros totales | 2B (modelo base Qwen3.5-2B; hidden dimension 2048, 24 capas, FFN intermedio 6144, embedding de 248.320 tokens) |
| Parametros activos | No disponible (la arquitectura del modelo base no se describe como MoE en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens de forma nativa |
| Tipos de cuantizacion | MLX afin de 3 bits en proyecciones MLP, precision mixta 4/3 bits en atencion y capas tempranas/tardias sensibles, 6 bits en embeddings y LM head (tied), BF16 en RMSNorms; tamano de grupo 64; cuantizacion OBS/GPTQ |
| Idiomas soportados | No disponible en la ficha del modelo cuantizado; el modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx); tamano del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo base emplea un layout hibrido de 24 capas organizado como 6 repeticiones de (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El modelo base fue preentrenado y postentrenado con fusion temprana multimodal (tokens de vision y texto), RL a escala de entornos multi-agente y MTP entrenado en varios pasos, lo que habilita decodificacion especulativa.

La cuantizacion de Xylolabs aplica un mapa de precision selectivo: las proyecciones MLP gate/up/down se comprimen a 3 bits afines con grupo 64, mientras que atencion y capas sensibles usan una mezcla de 4 y 3 bits; los embeddings y la LM head (tied) se mantienen en 6 bits y los RMSNorms en BF16. No se proporcionan detalles sobre el calibrado (numero de muestras, composicion del conjunto de calibracion) mas alla de la mencion a OBS/GPTQ. El modelo base esta fijado al commit `15852e8c1636`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento, codigo, matematicas y comprension visual heredados del modelo base Qwen3.5-2B (la fusion vision-lenguaje del base; en esta cuantizacion MLX solo se declara el pipeline de generacion de texto).
- Soporte de contexto largo: hasta 262.144 tokens nativos, adecuado para documentos extensos y conversaciones persistentes.
- Decodificacion especulativa mediante MTP, soportada en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Cobertura multilingue declarada en el modelo base: 201 idiomas y dialectos.
- Capacidades de agente y RL entrenadas en el base a escala de entornos multi-agente (la model card del cuantizado no detalla tool calling de forma explicita).
- Ejecucion optimizada para Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado en Mac con memoria unificada limitada: con 0,9 GB de pesos en disco y menos de 4,5 bits por peso, permite experimentar con Qwen3.5-2B en equipos donde una cuantizacion de 6 u 8 bits seria incomoda.
- Analisis de documentos largos en local: la ventana nativa de 262.144 tokens permite resumir o consultar contratos, informes o repositorios completos sin fragmentar en exceso.
- Asistentes conversacionales de baja latencia en portatiles Apple Silicon: el modelo cabe holgadamente y ofrece generacion rapida para chat de proposito general.
- Generacion de codigo asistida en editor: el tamano reducido permite ejecutarlo junto al IDE en un MacBook, con calidad degradada respecto a BF16 pero suficiente para autocompletado y borradores.
- Evaluacion de pipelines de decodificacion especulativa: la combinacion de MTP y MLX en oMLX >= 0.8.6rc1 permite medir aceleraciones de throughput en hardware Apple.
- Clasificacion y extraccion de informacion en lotes locales: tareas de baja exigencia semantica donde la perdida de KL de 0,20 frente a BF16 es tolerable a cambio de la reduccion de memoria.
- Educacion e investigacion: base de estudio para analisis de degradacion por cuantizacion, dado que el autor publica metricas KL y top-1 para 3, 4, 6 y 8 bits.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a Qwen3.5-2B BF16 (evaluacion con `step=1024`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,602 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

La cuantizacion de 3 bits multiplica por aproximadamente 4,6 la divergencia KL (WikiText-2) respecto a 4 bits y reduce la coincidencia top-1 de 87,91 % a 75,69 %. El autor no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,9 GB en disco; el autor indica que la variante de 3 bits esta destinada a entornos con memoria limitada (menos de 4,5 bits por peso). No se proporcionan cifras exactas de memoria en inferencia.
- Hardware objetivo: Apple Silicon (tags `mlx` y `apple-silicon`); no hay soporte declarado para GPUs NVIDIA ni AMD en esta build.
- Cabe en equipos consumer: si, en Mac con memoria unificada de 8 GB o superior (estimacion conservadora no proporcionada por el autor).
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3.5-2B-MLX-3bit`) y oMLX >= 0.8.6rc1 con decodificacion especulativa MTP (`mtp_enabled = true`). El modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion es MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B | 262.144 | 0,9 GB | KL WikiText-2 0,203; top-1 75,69 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 262.144 | 1,151 GB | KL 0,044; top-1 87,91 % | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 | 1,602 GB | KL 0,0034; top-1 95,65 % | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-2B (BF16) | 2B | 262.144 | No disponible | Referencia | Apache 2.0 | Hugging Face, vLLM, SGLang, KTransformers |

La comparativa con familias alternativas de 2B (Llama, Gemma, Phi) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion notable de calidad: KL de 0,203 en WikiText-2 y top-1 de 69,39 % en held-out frente a 95-98 % en 6 y 8 bits; no recomendada para tareas de precision.
- El propio autor la describe como opcion para entornos con memoria restringida, por debajo de 4,5 bits por peso; la cuantizacion de 4 bits dobla el tamano pero multiplica por 4,6 la fidelidad.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva en proyecciones MLP.
- Restringida a Apple Silicon y a mlx-lm/oMLX; no es ejecutable en vLLM, TGI ni llama.cpp.
- Los idiomas soportados no se detallan para esta cuantizacion; la cobertura de 201 idiomas corresponde al modelo base y puede degradarse de forma desigual.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos, pero la calidad reducida debe validarse en cada caso de uso productivo.
- Benchmark publico limitado: solo metricas KL y top-1 internas; no hay evidencia de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K).
- El uso previsto del modelo base segun Qwen es prototipado, ajuste fino y desarrollo; no se garantiza aptitud para produccion critica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit/blob/main/BENCHMARKS.md
