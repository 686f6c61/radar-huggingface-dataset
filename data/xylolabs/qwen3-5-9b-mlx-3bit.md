# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3.5-9B de Alibaba (Qwen), preparada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base es un transformer hibrido causal con vision encoder, 9B de parametros, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. La cuantizacion emplea OBS/GPTQ con un mapa de precision mixto: proyecciones MLP en 3 bits, capas de atencion y capas sensibles iniciales/finales en 4/3 bits mezclados, embeddings y LM head en 6 bits, y RMSNorms en BF16, todo con group size 64.

El resultado ocupa 4,69 GB (4,65 bits por peso) frente a los 9,515 GB de la variante de 8 bits, lo que permite cargar el modelo en equipos Apple Silicon con 16 GB de memoria unificada o menos. La perdida de calidad medida frente al BF16 es de KL 0,062546 en WikiText-2 (top-1 del 88,667 %) y KL 0,082314 en held-out (top-1 del 87,720 %), con 6/7 en la prueba de respuesta. Es relevante porque demuestra que una cuantizacion por debajo de 4,5 bits por peso con GPTQ mantiene utilidad practica en un modelo de 9B con contexto de 262K, algo que las cuantizaciones RTN estandar no consiguen con la misma fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con vision encoder |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 3-bit (OBS/GPTQ), precision mixta: MLP 3-bit, atencion y capas sensibles 4/3-bit, embeddings y LM head 6-bit, RMSNorms BF16; group size 64 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base combina Gated Delta Networks (atencion lineal) con atencion gated clasica y capas FFN, en un patron de 8 bloques repetidos. Las Gated DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension 256 y RoPE de 64 dimensiones. La dimension oculta es 4096, el FFN tiene dimension intermedia 12288 y el vocabulario (padded) es de 248.320 tokens. Incluye MTP (multi-token prediction) entrenado con multiples pasos. Segun la model card del modelo base, el entrenamiento emplea fusion temprana multimodal (paridad con Qwen3 y superior a Qwen3-VL en razonamiento, codigo, agentes y vision), RL a escala en entornos de millones de agentes e infraestructura de entrenamiento asincrona. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo DPO o RLHF especifico.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre el checkpoint BF16 del commit fijado `c20223623576` de Qwen/Qwen3.5-9B. El mapa de precision reserva 6 bits para embeddings y LM head, BF16 para RMSNorms y 4/3 bits para atencion y capas sensibles, lo que concentra la perdida en las proyecciones MLP (gate/up/down_proj) en 3 bits. El repo publica evaluacion de divergencia KL y acuerdo top-1 frente al BF16 con `step=1024`, ademas de una prueba de respuesta (answer check) que el 3-bit supera con 6/7.

## Capacidades

- Generacion de texto causal y conversacional, con soporte de modo thinking segun el modelo base Qwen3.5.
- Razonamiento multi-paso y agentes: el modelo base se entrena con RL a escala en entornos multi-agente.
- Generacion de codigo y matematicas (capacidades declaradas del modelo base Qwen3.5).
- Vision: el modelo base incluye vision encoder con fusion temprana multimodal; la cuantizacion MLX conserva las capas del modelo base, aunque la model card de Xylolabs no detalla si el vision encoder se cuantiza o se mantiene en BF16.
- Capacidades multilingues: 201 idiomas y dialectos segun la model card del modelo base.
- Tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque el modelo base Qwen3.5 lo soporta por su entrenamiento orientado a agentes.
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Multi-token prediction (MTP) entrenado en el modelo base.

## Casos de uso

- Asistente local en Mac con 16 GB de RAM unificada: el modelo cabe en 4,69 GB y permite ejecutar un LLM de 9B con contexto de 262K en un MacBook Air o Mac mini, sin GPU dedicada, usando `mlx_lm.generate`.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto se pueden analizar contratos, informes o bases de codigo completas en un solo prompt sin fragmentacion, algo inviable en modelos de 7-9B con contexto de 8K-32K.
- Generacion de codigo asistida en el editor: el modelo base Qwen3.5 rinde en benchmarks de codigo y agentes; la variante 3-bit mantiene top-1 del 88,667 % frente al BF16, suficiente para autocompletado y refactorizacion local.
- Prototipado de agentes multi-paso en Apple Silicon: el modelo base se entrena con RL en entornos de agentes; la cuantizacion permite iterar localmente sin coste de API antes de desplegar en produccion.
- Analisis multimodal ligero (descripcion de imagenes, extraccion de informacion de capturas) si se conserva el vision encoder en la carga MLX; conviene validar la fidelidad de la rama visual en esta cuantizacion.
- Evaluacion comparativa de cuantizaciones: el repo publica KL y top-1 frente al BF16, lo que permite usar esta variante como referencia de suelo de calidad (4,65 bpw) en estudios de compresion de modelos.
- Despliegue en entornos con memoria muy restringida (Raspberry Pi 5 con 8 GB, contenedores con 6 GB de RAM): al ocupar 4,69 GB deja margen para el runtime y el KV cache en contextos moderados.

## Benchmarks y rendimiento

Datos publicados por Xylolabs frente al checkpoint BF16 de Qwen/Qwen3.5-9B (step=1024). KL menor es mejor; top-1 es el porcentaje de coincidencia con el token BF16.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) especificos para esta cuantizacion; la model card del modelo base menciona una grafica de benchmarks sin cifras textuales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,69 GB de pesos; con KV cache y overhead del runtime, entre 6 y 8 GB para contextos moderados (8K-32K). Para 262K tokens de contexto el KV cache crece de forma significativa y puede requerir 16 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones de 16 GB o mas). El formato MLX no es compatible con GPU NVIDIA/AMD.
- Cabe en consumer GPU: no aplica en el sentido clasico; cabe en Mac con 8-16 GB de memoria unificada. No es ejecutable en RTX 4090 via CUDA sin reconvertir a otro formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial de Apple para MLX). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en este formato; requeriria conversion a GGUF o safetensors estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | 262K (ext. 1,01M) | Apache 2.0 | MLX safetensors 3-bit | 4,69 GB; KL WikiText-2 0,0625; solo Apple Silicon |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262K (ext. 1,01M) | Apache 2.0 | MLX safetensors 4-bit | 5,70 GB; KL 0,0244; mejor fidelidad, +1 GB |
| Qwen/Qwen3.5-9B (BF16) | 9B | 262K (ext. 1,01M) | Apache 2.0 | safetensors BF16 | ~18 GB; referencia de calidad; compatible con Transformers, vLLM, SGLang, KTransformers |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262K (ext. 1,01M) | Apache 2.0 | MLX safetensors 8-bit | 9,515 GB; KL 0,000573; casi sin perdida |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida medible: KL 0,062546 en WikiText-2 y top-1 del 88,667 % frente al BF16, lo que supone aproximadamente un 11 % de tokens distintos al modelo original. Aceptable para uso conversacional, arriesgado para tareas que exijan fidelidad exacta (extraccion estructurada, codigo critico, matematicas formales).
- Solo ejecutable en Apple Silicon via MLX; no hay soporte para CUDA, ROCm ni CPU generica en este formato.
- El modelo base Qwen3.5-9B es multimodal, pero la model card de Xylolabs no documenta si el vision encoder se cuantiza o se mantiene en BF16; conviene verificar la fidelidad de la rama visual antes de usarla en produccion.
- La longitud de contexto efectiva en 3 bits puede degradarse mas rapido que en BF16 en prompts muy largos; no hay evaluacion publicada de calidad por longitud de contexto.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion agrava la deriva en generaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia (Apache 2.0 segun los tags); verificar terminos del modelo base antes de redistribuir.
- El repo tiene 577 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen, por lo que no hay garantia de mantenimiento.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
