# wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4

## Resumen
Qwen4-35B-A3B-General-10in1-NVFP4 es una cuantizacion calibrada con NVIDIA ModelOpt en formato NVFP4 del modelo fusionado inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicado por el usuario wzy2786. El modelo base combina diez especialistas de codigo abierto (tres modelos completos en BF16 y siete adaptadores PEFT) sobre la arquitectura Qwen/Qwen4-35B-A3B mediante el metodo sin entrenamiento CalibFlow.

El checkpoint resultante comprime los 113,65 GB del modelo original en BF16 hasta 46,88 GB, manteniendo en BF16 los pesos sensibles (atencion GDN + QSA, expertos compartidos, routers, hyper-connections, vision, MTP, embeddings y lm_head) y cuantizando solo los expertos MoE enrutados a NVFP4 y la tabla PLE N-gram a FP8. La receta replica 1:1 la de nvidia/Qwen4-35B-A3B-NVFP4.

Es relevante porque permite ejecutar un modelo MoE de 35B parametros (aproximadamente 3B activos) con capacidad de vision, tool calling y contexto largo de 131.072 tokens en hardware Blackwell como la RTX 5090, reduciendo los requisitos de VRAM a costa de perder precision unicamente en los expertos enrutados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con atencion GDN + QSA, hyper-connections, PLE N-gram embeddings y MTP |
| Parametros totales | 40.717.134.483 (~40,7B; el nombre comercial indica 35B) |
| Parametros activos | ~3B (variante A3B; valor exacto no disponible) |
| Longitud de contexto | 131.072 tokens (max-model-len usado en los ejemplos de vLLM) |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16, escala UE4M3 por grupo y FP32 global) en expertos MoE enrutados; FP8 E4M3FN en PLE N-gram; BF16 en el resto |
| Idiomas soportados | No disponible (los prompts de calibracion cubren EN/ZH/Code/Math/Agent, pero no hay lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 124.140 tensores, 46,88 GB) |
| Libreria | Model Optimizer (nvidia-modelopt 0.49.0) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE disperso con atencion hibrida GDN (Gated Delta Network) y QSA, hyper-connections entre capas, expertos compartidos ademas de los enrutados y una tabla PLE N-gram de embeddings de 160M x 128. Incluye tambien cabezal MTP para decodificacion especulativa. Sobre esta base, inclusionAI aplica Uni-Merge con CalibFlow, un metodo de fusion sin entrenamiento que integra diez especialistas (tres modelos BF16 completos y siete adaptadores PEFT) en un unico checkpoint.

La cuantizacion de wzy2786 usa nvidia-modelopt 0.49.0 con PyTorch CUDA sobre dos RTX 5090. Solo los expertos MoE enrutados (layers.0..39.mlp.experts) se cuantizan a NVFP4 con 30.720 bloques de escala, calibrados con prompts multidominio de ingles, chino, codigo, matematicas y agentes. La tabla PLE N-gram pasa a FP8 (de 38,15 GiB a 19,07 GiB). El resto de componentes permanece en BF16 sin cuantizar.

## Capacidades
- Generacion de texto y razonamiento en contexto largo de hasta 131.072 tokens.
- Generacion y analisis de codigo (pipeline image-text-to-text, benchmarks HumanEval+ y LiveCodeBench en el modelo base).
- Matematicas: MATH-500 con 83,0 en el merge upstream.
- Capacidades de vision al mantener la torre de vision en BF16 y pipeline image-text-to-text.
- Tool calling y function calling: BFCL-v3 en 86,3 y multi-turno en 37,8.
- Razonamiento multi-paso con cabezal MTP para decodificacion especulativa.
- Capacidades multilingues EN/ZH implicitas (usadas en calibracion), sin lista oficial publicada.
- Evaluacion orientada a seguridad y conocimiento chino (SecEval, C-Eval, CTI-MCQ).

## Casos de uso
- Asistente de codigo en produccion: con HumanEval+ de 90,9 y LiveCodeBench de 50,9, se puede integrar en pipelines de revision de codigo y generacion de parches con tool calling (BFCL-v3 86,3).
- Atencion al cliente multi-turno: la ventana de 131.072 tokens permite mantener historiales largos y contexto de productos sin truncamiento.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y la torre de vision en BF16 permiten extraer informacion de capturas, formularios o graficos.
- Agentes autonomos locales: el soporte de MTP acelera la generacion en bucle de pasos y el tool calling permite orquestar APIs y scripts.
- Razonamiento matematico asistido: MATH-500 de 83,0 en el base lo hace util para tutoria y resolucion paso a paso en entornos sin nube.
- Despliegue en estaciones de trabajo Blackwell: con 46,88 GB de pesos NVFP4, un par de RTX 5090 ejecuta el modelo en local con vLLM o SGLang para tareas sensibles a la privacidad.
- Evaluacion de conocimiento en chino y seguridad: las mejoras en SecEval (+17,4) y C-Eval (+16,3) lo orientan a aplicaciones en dominio chino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks especificos para el checkpoint NVFP4. Los datos disponibles corresponden al modelo base Uni-Merge 10-in-1 frente a Qwen4-35B-A3B en BF16:

| Benchmark | Qwen4-35B-A3B | Uni-Merge 10-in-1 | Mejora |
|---|---:|---:|---:|
| SecEval | 60,6 | 78,0 | +17,4 |
| C-Eval | 59,8 | 76,1 | +16,3 |
| CTI-MCQ | 63,0 | 74,4 | +11,4 |
| IFEval | 76,3 | 81,7 | +5,4 |
| MATH-500 | 79,6 | 83,0 | +3,4 |
| HumanEval+ | 87,8 | 90,9 | +3,1 |
| LiveCodeBench | 48,0 | 50,9 | +2,9 |
| BFCL-v3 Multi-Turn | 35,1 | 37,8 | +2,6 |
| BFCL-v3 | 84,3 | 86,3 | +2,0 |

No hay mediciones publicadas del impacto de la cuantizacion NVFP4 sobre estas cifras.

## Requisitos de hardware
- VRAM estimada: 46,88 GB solo para pesos NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 2x 24 GB o 1x 48 GB para contexto moderado.
- GPU recomendadas: Blackwell (RTX 5090, B200), ya que NVFP4 requiere aceleracion FP4 nativa; los ejemplos oficiales usan tensor-parallel de 2 GPUs.
- En GPU consumer: si cabe en dos RTX 5090; en GPUs Ampere o Ada no se ejecuta NVFP4 nativo sin degradar a emulacion.
- Despliegue: vLLM (`--quantization modelopt --tensor-parallel-size 2 --max-model-len 131072`) y SGLang (`--quantization modelopt_fp4 --tp 2`), ambos con `--trust-remote-code`. No se indica soporte de llama.cpp, Ollama ni TGI.
- Variantes locales: packs Basalt Engine y Strata Engine en modelo unico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-General-10in1-NVFP4 | ~40,7B totales, ~3B activos | 131.072 | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face (este repo) |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | ~40,7B totales, ~3B activos | no disponible | BF16 (113,65 GB) | Apache 2.0 | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | ~40,7B totales, ~3B activos | no disponible | NVFP4 con receta equivalente | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~40,7B totales, ~3B activos | no disponible | BF16 base | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce error en los expertos enrutados; no hay evaluacion publicada del degradado de calidad frente al BF16.
- El modelo hereda sesgos y riesgo de alucinacion del Qwen4-35B-A3B base y de la fusion de diez especialistas.
- Requiere hardware Blackwell para aprovechar FP4 nativo; en otras GPUs el rendimiento y la precision se degradan.
- Los datos de idiomas no estan publicados oficialmente; el soporte multilingue fuera de EN/ZH no esta verificado.
- El modelo base es un merge sin entrenamiento adicional: puede presentar interferencias entre especialistas en dominios solapados.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen4-35B-A3B.
- El repositorio tiene 167 descargas y 0 likes, poca validacion comunitaria; conviene evaluar en el caso de uso concreto antes de produccion.
- Requiere `--trust-remote-code` en vLLM y SGLang, lo que ejecuta codigo remoto no auditado.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4
- Modelo base fusionado: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Arquitectura base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de cuantizacion NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Pack Basalt Engine: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt
- Pack Strata Engine: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata
- Toolkit NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
