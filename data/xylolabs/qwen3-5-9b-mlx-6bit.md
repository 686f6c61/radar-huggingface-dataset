# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base Qwen3.5-9B integra una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas y una FFN, con un total de 32 capas y 9B de parametros, y fue entrenado con fusion temprana de tokens multimodales.

La cuantizacion aplica aritmetica afina con tamano de grupo 64 y cuantizacion OBS/GPTQ a las proyecciones de atencion, recurrencia y MLP, mientras que los embeddings y la LM head se mantienen en 8 bits y las RMSNorms en BF16. El repositorio ocupa 7.6 GB y sirve para desplegar el modelo en portatiles y estaciones de trabajo con chips Apple M-series, donde el formato MLX es el camino nativo de ejecucion. Es relevante porque permite ejecutar un modelo de 9B con contexto nativo de 262 144 tokens (extensible hasta 1 010 000) en hardware de escritorio sin GPU dedicada, conservando un 97,27 % de acuerdo top-1 con el modelo BF16 en WikiText-2.

El modelo soporta generacion de texto y conversacion, y el modelo base incluye codificador de vision y cobertura de 201 idiomas y dialectos. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, transformer causal con codificador de vision en el modelo base |
| Parametros totales | 9B (modelo base Qwen3.5-9B); el recuento del repositorio cuantizado no esta verificado |
| Parametros activos | no disponible (la model card no confirma que el modelo sea MoE en esta variante de 9B) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 010 000 |
| Tipos de cuantizacion | 6-bit affine, group size 64 (OBS/GPTQ) en atencion, recurrencia y MLP; 8-bit affine en embeddings y LM head; BF16 en RMSNorms |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B tiene 32 capas con un layout de 8 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguido de FFN y 1 subcapa de Gated Attention seguido de FFN. La dimension oculta es 4096, la dimension intermedia de la FFN es 12288 y el vocabulario tiene 248 320 entradas (con padding). Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. El modelo fue entrenado con prediccion multi-token (MTP) en varios pasos, lo que habilita decodificacion especulativa con MTP en oMLX >= 0.8.6rc1.

El entrenamiento del modelo base combina preentrenamiento con fusion temprana de tokens multimodales (paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual), postentrenamiento con RL escalado a entornos de millones de agentes y una infraestructura asincrona de RL. La cuantizacion de Xylolabs se realizo con OBS/GPTQ y se evaluo contra el modelo BF16 con step=1024, midiendo divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento, generacion de codigo, matematicas y comprension visual (heredadas del modelo base, que incluye codificador de vision).
- Soporte de agentes y razonamiento multi-paso, con RL entrenado en entornos de agentes a gran escala.
- Capacidades multilingues en 201 idiomas y dialectos.
- Prediccion multi-token (MTP) entrenada para decodificacion especulativa.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Modo thinking: la informacion disponible no lo menciona.

## Casos de uso

- Asistente de codigo local en Mac: con mlx-lm se ejecuta sobre Apple Silicon sin GPU dedicada; el contexto de 262 144 tokens permite cargar repositorios completos o ficheros grandes en una sola ventana.
- Analisis de documentos largos: contratos, informes o libros de cientos de miles de tokens caben en la ventana nativa o en la extendida hasta 1 010 000 tokens, con un coste de memoria controlado por la cuantizacion de 6 bits.
- Agentes autonomos multi-paso: el entrenamiento con RL en entornos de agentes y la prediccion multi-token reducen la latencia en bucles de razonamiento y llamadas a herramientas.
- Atencion al cliente multilingue: los 201 idiomas y dialectos del modelo base permiten atender conversaciones en idiomas minoritarios sin modelos adicionales.
- Prototipado en estaciones de trabajo Apple: el formato MLX y mlx-lm permiten iterar rapido con un solo comando (`mlx_lm.generate`) antes de escalar a despliegues en servidor.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la ventana de contexto larga reduce la necesidad de trocear agresivamente los documentos recuperados.
- Evaluacion de modelos en investigacion: la tabla de precision por cuantizacion (8/6/4/3 bits) permite comparar el compromiso entre tamano y fidelidad frente al BF16 de referencia.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a Qwen3.5-9B BF16 (step=1024), publicados por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card del modelo base enlaza a una imagen de resultados de benchmark sin cifras textuales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 7,6 GB solo para los pesos en 6 bits; con overhead de contexto y KV cache, prever al menos 10-12 GB de memoria unificada para ventanas moderadas y bastante mas para contextos de cientos de miles de tokens.
- Hardware objetivo: Apple Silicon (M-series). El formato MLX esta disenado para memoria unificada de chips Apple; no es ejecutable directamente en GPUs NVIDIA sin conversion.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; la variante de 3 bits (4,98 GB) esta pensada explicitamente para entornos con memoria limitada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1 con MTP speculative decoding (`mtp_enabled = true`), y el Model Zoo de Xylolabs. No es compatible con vLLM, llama.cpp, TGI ni Ollama, que usan formatos distintos; el modelo base BF16 si es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262 144 (ext. 1 010 000) | MLX safetensors 6-bit | Apache 2.0 | 97,27 % top-1 vs BF16 en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-8-bit | 9B | 262 144 (ext. 1 010 000) | MLX 8-bit (9,805 GB) | Apache 2.0 | 99,05 % top-1 vs BF16 |
| Xylolabs/Qwen3.5-9B-MLX-4-bit | 9B | 262 144 (ext. 1 010 000) | MLX 4-bit (5,990 GB) | Apache 2.0 | 92,22 % top-1 vs BF16 |
| Qwen/Qwen3.5-9B (BF16 original) | 9B | 262 144 (ext. 1 010 000) | safetensors BF16 | Apache 2.0 | Referencia; compatible con vLLM, SGLang, Transformers |

## Limitaciones y advertencias

- La cuantizacion de 6 bits degrada la fidelidad respecto al BF16 (97,27 % de acuerdo top-1 frente a 99,05 % del 8-bit) y falla 1 de 7 comprobaciones de respuesta en el answer check.
- El modelo solo es ejecutable en Apple Silicon con MLX; requiere conversion previa para GPUs NVIDIA u otros ecosistemas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 9B; la model card no publica tasas de alucinacion.
- Los sesgos del modelo base no estan documentados en la informacion disponible.
- El recuento de parametros del repositorio cuantizado no esta verificado; el tamano real de los pesos (7,6 GB) es el dato fiable.
- El soporte de tool calling, function calling y modo thinking no esta confirmado en la informacion disponible para esta variante.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda revisar los terminos heredados del modelo base.
- No se han publicado cifras de latencia ni throughput para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
