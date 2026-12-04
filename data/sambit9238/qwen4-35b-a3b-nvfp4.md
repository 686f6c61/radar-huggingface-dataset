# sambit9238/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario sambit9238. Se trata de un modelo de mezcla de expertos (MoE) con 56.823 millones de parámetros totales y 3.000 millones activos por token, especializado en generación de texto e imagen-a-texto. La cuantización aplica formato FP4 (W4A4) a los expertos enrutados del MoE, FP8 a las proyecciones de atención y mantiene en BF16 el resto de componentes, lo que permite servir el modelo en una única DGX Spark con solo 21,9 GiB de pesos en GPU.

El problema que resuelve es la imposibilidad de servir el checkpoint BF16 original en hardware de 128 GB de memoria unificada: el modelo completo requiere aproximadamente 73 GB de pesos en GPU más 41 GB de tabla n-gram en RAM del host. La versión NVFP4 reduce los pesos en GPU a 21,9 GiB y deja espacio para una caché KV FP8 de hasta 374.000 tokens, habilitando despliegues multimodales y de agentes en una sola caja con GPU Blackwell.

La relevancia actual radica en que demuestra el flujo de cuantización NVFP4 de NVIDIA Model Optimizer aplicado a una arquitectura híbrida (atención completa + atención lineal gated-delta + atención dispersa QSA), con validación end-to-end en DGX Spark y un rendimiento declarado de 97,33% en GSM8K con chain-of-thought.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención completa + atención lineal gated-delta + atención dispersa QSA) con torre de visión |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (aproximado, según nombre A3B) |
| Longitud de contexto | No disponible en la información proporcionada (caché KV validada para 374k tokens en DGX Spark) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; FP8 W8A8 en atención; FP8 KV cache; BF16 en visión, MTP, indexer QSA, hyper-connections, PLE, shared expert, router, lm_head y embeddings |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (66,1 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas de decoder. Combina atención completa con atención lineal gated-delta y un indexador de atención dispersa QSA (Qwen Sparse Attention). Los expertos enrutados concentran la mayor parte del cómputo y 32B de los 57B de parámetros. Incluye además una cabeza MTP (multi-token prediction) para decodificación especulativa, un módulo de hyper-connections y una capa PLE con tablas de embedding n-gram de 20,6B de parámetros que se mantienen en BF16.

La cuantización se realizó con NVIDIA Model Optimizer 0.49.0rc1 mediante post-training quantization (PTQ) con receta adaptada de la validada para Qwen3.8 (`nvfp4_experts_mse-fp8_self_attn-fp8_linear_attn-kv_fp8_cast`). Los expertos usan grupo de 16, escalas de bloque FP8 E4M3, escalas de peso calibradas por máximo y escalas de entrada dinámicas. La calibración empleó 512 muestras de 1.024 tokens: 384 de `nvidia/Nemotron-Post-Training-Dataset-v2` (divisiones stem, chat, math y code) y 128 de `nvidia/Nemotron-SFT-Agentic-v2` (split de búsqueda) para cubrir tráfico de uso de herramientas. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (chain-of-thought), validado en GSM8K.
- Razonamiento matemático: 97,33% de exact match en GSM8K con 8-shot CoT.
- Capacidades multimodales de imagen-a-texto mediante torre de visión mantenida en BF16.
- Tool calling / function calling: JSON válido con nombre de función y esquema correctos en 94,3% de los casos a temperatura 0; no invoca herramienta cuando no es necesaria en el 100% de los casos probados (45 a T=0 y 135 a T=0,7).
- Soporte de agentes y razonamiento multi-paso, con calibración específica sobre tráfico de uso de herramientas.
- Decodificación especulativa mediante cabeza MTP mantenida en BF16 para conservar los pesos del draft original.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio multimodal en una sola caja Blackwell: el modelo cabe en una DGX Spark con 21,9 GiB de pesos en GPU, permitiendo servir imagen-a-texto y texto sin clúster multi-GPU.
- Backend de agentes y tool calling: la validez de JSON en llamadas a herramientas (94,3%) y la ausencia de llamadas espurias (100%) lo hacen adecuado para orquestadores que dependen de function calling fiable.
- Razonamiento matemático en producción: con 97,33% en GSM8K en modo thinking, sirve para asistentes de resolución de problemas y verificación de cálculos.
- Atención al cliente con contexto largo: la caché KV FP8 de 374k tokens permite conversaciones multi-turno y documentos extensos sin truncar.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 permite extracción de información de capturas, formularios y gráficos en pipelines de digitalización.
- Despliegue con vLLM en entornos con restricciones de memoria: los kernels FP4 nativos (`FlashInferExperts [w=nvfp4, a=nvfp4]`) ofrecen 33,4 tok/s con un usuario y 165 tok/s con 8 concurrentes.
- Evaluación y prototipado de modelos MoE multimodales en hardware de consumo profesional (DGX Spark) sin necesidad de reentrenar ni disponer de clúster.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (subconjunto de 300 preguntas, 8-shot CoT) | 97,33% exact match (flexible-extract) | Declarado por el autor, no verificado de forma independiente |
| Validez de JSON en tool call (T=0) | 94,3% | Sobre casos evaluados por el autor |
| No invocar herramienta cuando no procede (T=0) | 100% | 45 casos |
| No invocar herramienta cuando no procede (T=0,7) | 100% | 135 casos |
| Velocidad de generación, 1 usuario | 33,4 tok/s | DGX Spark |
| Throughput, 8 usuarios concurrentes | 165 tok/s | DGX Spark |
| Time to first token, 1 usuario | 243 ms | DGX Spark |

El autor indica que una comparación lado a lado contra el checkpoint FP8 oficial de Qwen está en curso, cubriendo tool calling, GSM8K, KL/top-1 agreement y velocidad. La evaluación completa (IFEval, MMLU-Pro, OCRBench, pruebas de aguja en contexto largo y comparación ciega) queda pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,9 GiB de pesos en GPU con vLLM, más 41 GB de tabla n-gram en RAM del host.
- GPU recomendadas: DGX Spark (validado end-to-end); GPUs Blackwell con soporte de tensor cores FP4 para aprovechar los kernels nativos.
- Cabe en GPU de consumo: no disponible confirmación para RTX 4090 u otras; el modelo fue validado en DGX Spark con memoria unificada de 128 GB.
- Opciones de despliegue: vLLM (contenedor `vllm/vllm-openai:qwen4-arm64-cu132`), transformers 5.26.0 o superior (primera versión con `qwen4_moe`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,4 tok/s con 1 usuario, 165 tok/s con 8 concurrentes, TTFT de 243 ms en DGX Spark.
- Caché KV: capacidad de 374k tokens con FP8 KV y utilización 0,8 en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales / 3B activos | No disponible | NVFP4 W4A4 expertos + FP8 atención | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 56,8B totales / 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | 56,8B totales / 3B activos | No disponible | FP8 W8A8 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada; el autor indica que la comparación contra el checkpoint FP8 oficial está en curso.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La calibración de la cuantización se realizó solo con texto (512 muestras), por lo que el comportamiento en tareas de visión puede degradarse respecto al modelo base.
- La tabla n-gram PLE de 41 GB debe residir en RAM del host; esto limita el despliegue a sistemas con memoria suficiente y añade latencia potencial en el primer acceso.
- La validez de JSON en tool calling es del 94,3%, lo que implica aproximadamente un 5,7% de llamadas malformadas que requieren validación y reintento en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- El modelo está pensado para GPUs Blackwell con soporte FP4; en hardware sin tensor cores FP4 el rendimiento puede degradarse significativamente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El autor advierte que esta es una primera validación y que la evaluación completa (IFEval, MMLU-Pro, OCRBench, contexto largo) aún no se ha publicado.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset de calibración agentic: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
