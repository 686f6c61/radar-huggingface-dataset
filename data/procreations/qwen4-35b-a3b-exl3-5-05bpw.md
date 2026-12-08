# ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.05bpw es una cuantizacion de alta fidelidad del modelo Qwen4-35B-A3B, publicada por el usuario ProCreations. Emplea el framework ExLlamaV3 (EXL3) para reducir el peso de los pesos del modelo base a 5.05 bits por peso (bpw), manteniendo los pesos en GPU en 25.38 GB (23.64 GiB) frente a los 72.7 GB del modelo BF16 de referencia. El modelo base es un MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token.

La ficha tecnica del autor describe una receta de cuantizacion centrada en minimizar la divergencia KL de salida, no el error cuadratico medio de los pesos. Para ello usa hessianos de Fisher/KL del lado de salida (metodo YAQA), calibracion multi-dominio de aproximadamente 614.000 tokens y una tabla de embeddings n-gram PLE de 128 dimensiones cuantizada a 8 bits que se mantiene fuera de la VRAM. El resultado es un checkpoint pensado para inferencia con ExLlamaV3 en GPUs de consumo y profesionales.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35.000 millones de parametros con un contexto declarado de hasta 65.536 tokens en el ejemplo de uso, con una perdida de calidad medible y documentada frente a BF16, FP8 oficial y NVFP4. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention |
| Parametros totales | 12.681.027.200 (dato de safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3.000 millones (segun nombre del modelo); top-8 de 256 expertos enrutados |
| Longitud de contexto | 65.536 tokens (max_num_tokens en el ejemplo de uso); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 5.05 bpw; tabla n-gram PLE a 8 bits; lm_head a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados y activacion top-8, con cuatro hyper-connections en flujo y una columna vertebral hibrida compuesta por 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention. Incorpora ademas una tabla de embeddings n-gram PLE (Positional Language Embedding) de 128 dimensiones que funciona como memoria externa y que en esta cuantizacion se almacena en disco o RAM de host, no en VRAM.

La cuantizacion EXL3 se realizo con la rama `dev` de ExLlamaV3, que soporta de forma nativa `Qwen4MoeForConditionalGeneration`. La receta incluye 260 tensores de hessianos de Fisher/KL del lado de salida calculados con `yaqa_hessians.py` (parametros `-s out -r 96 -n 2`), de modo que la asignacion de bits y la optimizacion de trellis minimizan la divergencia KL de salida en lugar del MSE de pesos. La calibracion combina 300 secuencias empaquetadas de 2.048 tokens (unas 614.000 tokens) con aproximadamente un 40% de trazas de razonamiento y codigo auto-destiladas del propio modelo en BF16 y un 60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones. Se aplica proteccion de alta precision en `lm_head` (8 bits), routers, expertos compartidos, hyper-connections y la columna GDN/QSA.

## Capacidades

- Generacion de texto y razonamiento general multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento matematico y resolucion de problemas con trazas de razonamiento (el modelo base se entreno con trazas auto-destiladas de tipo thinking).
- Generacion de codigo y codigo agentico: la calibracion incluye corpus especificos de agentic coding y software engineering.
- Soporte de tool calling y function calling (heredado del modelo base; no verificado de forma independiente en esta cuantizacion).
- Razonamiento multi-paso y flujos agenticos, segun la evaluacion de generacion con 16 prompts de codigo agentico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede generar parches y completar funciones en pipelines de CI/CD, apoyandose en su soporte de tool calling y en la ventana de 65.536 tokens para incluir varios ficheros de contexto.
- Agente de ingenieria de software: con prompts agenticos de multiples pasos, el modelo puede planificar cambios, editar ficheros y verificar resultados, gracias al entrenamiento de calibracion en codigo agentico.
- Razonamiento matematico asistido: resolucion de problemas con verificacion paso a paso, adecuado por la calibracion en math reasoning y las trazas de razonamiento del modelo base.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 65.536 tokens) para mantener el historial de la sesion y documentos de referencia sin truncar.
- Analisis de documentos largos: resumen y extraccion de informacion en contextos de hasta 8K tokens evaluados (la evaluacion long-context usa 8K), util para informes y actas.
- Despliegue en GPU de consumo: al ocupar 23.64 GiB de VRAM en pesos, cabe en GPUs de 24 GB como la RTX 4090, permitiendo servir el modelo en estaciones de trabajo sin clúster.
- Prototipado e investigacion: al ser una cuantizacion Apache 2.0 con metricas KL documentadas, sirve para comparar tecnicas de cuantizacion frente a BF16, FP8 y NVFP4.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. La evaluacion usa divergencia KL en cinco dominios retenidos y una suite de 48 prompts verificables. La columna de precision mide aciertos sobre 48.

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/disco) | KLD agentico | KLD codigo | KLD matematicas | KLD general | KLD longctx 8K | KLD medio 4 dominios | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 72.7 GB | 41.0 GB | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 0.00000 | 60.42% (29/48) | 1.000x |
| Qwen4-35B-A3B-FP8 oficial | 39.7 GB | 20.5 GB | 0.01487 | 0.01617 | 0.01253 | 0.04396 | 0.01056 | 0.02188 | 58.33% (28/48) | 1.048x |
| RadixArk NVFP4 | 26.4 GB | 20.5 GB | 0.02920 | 0.03105 | 0.02366 | 0.08090 | 0.02084 | 0.04120 | 58.33% (28/48) | 1.042x |
| EXL3 3.05bpw | 17.3 GB | 15.7 GB | 0.02018 | 0.02207 | 0.01749 | 0.08008 | 0.01451 | 0.03495 | 58.33% (28/48) | 1.010x |
| EXL3 4.5bpw | 23.3 GB | 15.7 GB | 0.01220 | 0.01355 | 0.01043 | 0.05079 | 0.00881 | 0.02174 | 64.58% (31/48) | 1.087x |
| **EXL3 5.05bpw** | **25.4 GB** | **20.8 GB** | **0.01125** | **0.01202** | **0.00959** | **0.04637** | **0.00758** | **0.01981** | **56.25% (27/48)** | **1.026x** |
| EXL3 6.05bpw | 29.4 GB | 20.8 GB | 0.01018 | 0.01050 | 0.00892 | 0.04103 | 0.00719 | 0.01766 | 58.33% (28/48) | 1.051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 25.38 GB (23.64 GiB) a 5.05 bpw. Ademas hay que reservar memoria para la cache KV segun la longitud de contexto.
- Tabla PLE n-gram: 20.80 GB (19.37 GiB) en disco o RAM de host; no ocupa VRAM.
- Espacio total en disco del repo: 46.3 GB.
- GPU recomendadas: RTX 4090 (24 GB) es el limite justo para los pesos; con cache KV para contextos largos se recomienda A100 40 GB, L40S 48 GB o H100 80 GB.
- Cabe en GPU de consumo de 24 GB solo si se limita el contexto y se acepta poco margen para cache KV; en GPUs de 32 GB o mas hay holgura.
- Despliegue: ExLlamaV3 (framework nativo del formato). No compatible directamente con llama.cpp, Ollama ni vLLM sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio 4 dominios | Precision 48 prompts | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 35B totales / 3B activos | no disponible | 0.00000 | 60.42% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 oficial | 35B / 3B | no disponible | 0.02188 | 58.33% | Apache 2.0 | Hugging Face |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | 0.04120 | 58.33% | no disponible | Hugging Face |
| EXL3 4.5bpw (mismo autor) | 35B / 3B | 65.536 en ejemplo | 0.02174 | 64.58% | Apache 2.0 | Hugging Face |
| **EXL3 5.05bpw (este)** | 35B / 3B | 65.536 en ejemplo | 0.01981 | 56.25% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La precision en la suite de 48 prompts (56.25%) es inferior a la de BF16 (60.42%) y a la de la variante EXL3 4.5bpw del mismo autor (64.58%); la varianza de una suite de 48 prompts es alta, pero el dato debe tenerse en cuenta.
- La divergencia KL frente a BF16 no es cero en ningun dominio; el dominio de instrucciones generales es el mas afectado (KLD 0.04637).
- La evaluacion de contexto largo se limita a 8K tokens; el comportamiento mas alla de esa longitud no esta verificado.
- Requiere ExLlamaV3; no es portable a otros runtimes sin conversion, lo que limita su uso en ecosistemas como vLLM u Ollama.
- La tabla PLE n-gram debe residir en disco o RAM de host; un despliegue mal configurado puede degradar el rendimiento por accesos a disco.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la calibracion se documento en ingles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3 3.05bpw del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Cuantizacion EXL3 4.5bpw del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantizacion EXL3 6.05bpw del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada.
