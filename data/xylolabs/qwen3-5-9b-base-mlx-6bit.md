# Xylolabs/Qwen3.5-9B-Base-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-9B-Base-MLX-6bit es una cuantizacion en 6 bits del modelo base Qwen/Qwen3.5-9B-Base, realizada por Xylolabs (metodo OBS/GPTQ) y empaquetada en formato MLX (`safetensors`) para su ejecucion en Apple Silicon mediante la libreria `mlx` / `mlx-lm`. El modelo subyacente es un modelo de lenguaje causal multimodal (con codificador de vision) de la familia Qwen3.5, desarrollado por Alibaba Qwen, disenado como base preentrenada para ajuste fino, aprendizaje en contexto y experimentos de investigacion, no para interaccion directa en chat.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 9B parametros con capacidades vision-language en portatiles y equiposs Mac con memoria unificada, manteniendo una divergencia KL muy baja frente a la referencia BF16 (0,001747 en WikiText-2 y 97,87 % de acuerdo top-1). El repositorio ocupa 8,1 GB e incluye, opcionalmente, un drafter MTP de 8 bits de 290 MB para decodificacion especulativa en oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador de vision; arquitectura hibrida combinando Gated Delta Networks (atencion lineal) y mezcla de expertos dispersa (MoE, segun la model card del modelo base) |
| Parametros totales | 9B (segun la model card de Qwen3.5-9B-Base); el alcance del recuento de parametros en HF no esta verificado |
| Parametros activos | No disponible (la model card indica MoE disperso, pero no especifica el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit affine con group_size=64; capas preserve en 8-bit affine (embeddings/lm_head no atadas e in_proj_a/in_proj_b); pesos de normalizacion y GatedDeltaNet (A_log, dt_bias, conv1d) en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base Qwen3.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); drafter MTP opcional en `model-mtp.safetensors` (290 MB, 8 bits) |
| Tamano del repositorio | 8,1 GB (pesos 6-bit: 8,076 GB) |
| Libreria | mlx (mlx-lm), compatible con oMLX >= 0.8.6rc1 para decodificacion especulativa MTP |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo original Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (una forma de atencion lineal con estado recurrente) con capas de mezcla de expertos dispersa. Segun la model card del base model, esta combinacion busca alto rendimiento de inferencia con baja latencia y coste reducido. El modelo incluye un codificador de vision y fue entrenado con fusion temprana de tokens multimodales, de modo que el modelo base unifica vision y lenguaje desde el preentrenamiento. El entrenamiento incluyo preentrenamiento y postentrenamiento, con RL escalado en entornos multiagente y un vocabulario ampliado (mencionado en la model card como "larger vocabulary").

Sobre la cuantizacion: Xylolabs aplica una cuantizacion OBS/GPTQ con un mapa de precision mixto. Embeddings y lm_head (no atados) se mantienen en 8-bit affine con group_size=64; las proyecciones de atencion lineal `in_proj_a` e `in_proj_b` tambien en 8-bit; el resto de proyecciones de atencion (`self_attn.*`, `in_proj_qkv`, `in_proj_z`, `out_proj`) y las proyecciones MLP (`gate`, `up`, `down`) van en 6-bit affine; las normalizaciones y los parametros de GatedDeltaNet se conservan en BF16 o FP32. El drafter MTP (29 tensores `language_model.mtp.*`, 8 bits, 290 MB) se anadio el 2026-12-20 para decodificacion especulativa en oMLX.

## Capacidades
- Generacion de texto y modelos de lenguaje base: el modelo es un base preentrenado, por lo que su uso previsto es el ajuste fino y el aprendizaje en contexto, no la interaccion directa conversacional.
- Comprension de imagen y texto: pipeline `image-text-to-text` con codificador de vision y fusion temprana multimodal.
- Razonamiento, codigo y agentes: la model card del modelo base afirma paridad generacional con Qwen3 y superacion de Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.
- Soporte ampliado de idiomas: 201 idiomas y dialectos segun la model card de Qwen3.5.
- Tokens de control entrenados (`im_start` / `im_end`) para permitir ajuste fino tipo LoRA con la plantilla de chat oficial sin reentrenar embeddings.
- Decodificacion especulativa MTP opcional en oMLX >= 0.8.6rc1 (`mtp_enabled = true`).
- Soporte de tool calling y function calling: no especificado en la informacion disponible para este modelo base.

## Casos de uso
- Ejecucion local en Apple Silicon: el formato MLX 6-bit (8,076 GB) permite desplegar un modelo de 9B con comprender vision en Macs con memoria unificada de 16 GB o mas, usando `mlx_lm.generate` o `omlx serve` sin GPU dedicada.
- Ajuste fino especifico de dominio: al ser un modelo base preentrenado con licencia Apache 2.0 y tokens de control de chat, es adecuado como punto de partida para LoRA/PEFT en tareas concretas (clasificacion, extraccion, resumen) en entornos Mac.
- Investigacion en cuantizacion y fidelidad numerica: el repositorio publica metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que lo convierte en un caso de estudio reproducible para evaluar esquemas de cuantizacion mixta 6/8 bits.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo base puede ajustarse con datos de codigo; hereda las capacidades de razonamiento y codigo declaradas para Qwen3.5, aunque no hay benchmarks verificados de este artefacto en la informacion disponible.
- Procesamiento documento-imagen con modelos base: el pipeline `image-text-to-text` permite construir tareas de OCR, descripcion o VQA ajustando el modelo para el dominio concreto.
- Inferencia de baja latencia con decodificacion especulativa: el drafter MTP de 290 MB reduce la latencia de generacion en oMLX en equipos Apple, util para prototipos interactivos.
- Experimentos de aprendizaje en contexto: la model card del base recomienda el modelo para experimentos de ICL; el artefacto cuantizado permite iterar rapidamente con menor consumo de memoria.

## Benchmarks y rendimiento
Xylolabs publica metricas de fidelidad frente a la referencia PyTorch BF16 (evaluacion en fp16) en WikiText-2 (80x512) y en prosa reservada (40x512), con decodificacion greedy en `mlx-lm` (BF16 con 7/7 comprobaciones de completado):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Prosa reservada KL | Top-1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este artefacto cuantizado; la model card del modelo base solo menciona de forma cualitativa paridad con Qwen3 y superioridad sobre Qwen3-VL en razonamiento, codigo, agentes y comprension visual.

## Requisitos de hardware
- VRAM/memoria necesaria: los pesos 6-bit ocupan 8,076 GB; el repositorio completo ocupa 8,1 GB. Para inferencia conviene disponer de margen de memoria unificada o VRAM adicional para el contexto (longitud de contexto no disponible). El drafter MTP opcional anade 290 MB.
- GPU recomendadas: GPU Apple Silicon (M-series, MLX); no es un formato para GPU CUDA (no hay pesos GGUF ni safetensors PyTorch en este repositorio).
- Encaje en GPU de consumo: si cabe en Macs con memoria unificada de al menos 16 GB (pesos mas KV cache y margen del sistema); no se dispone de datos para GPUs NVIDIA de consumo porque el formato es exclusivo de MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), servidor `omlx serve` (oMLX >= 0.8.6rc1 para MTP), descarga con `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad/benchmarks) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3.5-9B-Base-MLX-6bit | 9B (MoE disperso, activos no disponibles) | No disponible | KL 0,001747 (WikiText-2); top-1 97,87 % | Apache 2.0 | HF (MLX, 6 bits) |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B | No disponible | KL 0,000765; top-1 97,94 % | Apache 2.0 | HF (MLX, 8 bits, 9,805 GB) |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B | No disponible | KL 0,026754; top-1 90,88 % | Apache 2.0 | HF (MLX, 4 bits, 5,328 GB) |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible | Referencia BF16 | Apache 2.0 | HF (Transformers, compatibles con vLLM, SGLang) |

La variante 6-bit se situa en un equilibrio entre la 8-bit (casi identica en fidelidad, con 1,7 GB menos) y la 4-bit (que pierde aproximadamente 7 puntos de acuerdo top-1 y dos ordenes de magnitud en KL).

## Limitaciones y advertencias
- Modelo base preentrenado: la model card del modelo base indica explicitamente que el uso previsto es ajuste fino, aprendizaje en contexto y experimentos de investigacion, no interaccion directa; no debe desplegarse como chatbot sin ajuste previo.
- Formato exclusivo MLX: no es compatible con vLLM, SGLang, llama.cpp ni TGI en GPU CUDA; solo funciona en el ecosistema MLX (Apple Silicon).
- Longitud de contexto y parametros activos no especificados en la informacion disponible; no se pueden dimensionar presupuestos de KV cache con los datos proporcionados.
- Riesgo de alucinacion: inherente a los modelos base preentrenados sin postentrenamiento conversacional; no se han publicado evaluaciones de seguridad o de sesgos para este artefacto.
- Sesgos: no disponibles en la informacion proporcionada; la model card del modelo base cita cobertura de 201 idiomas, pero el rendimiento por idioma no esta cuantificado en este repositorio.
- Licencia Apache 2.0 permite uso comercial y modificacion; no obstante, el modelo base Qwen3.5-9B-Base tambien es Apache 2.0 segun el repositorio.
- Precision: la cuantizacion 6-bit introduce una divergencia KL de 0,001747 frente a BF16; en tareas sensibles a la precision numerica conviene validar contra la referencia o usar la variante 8-bit.
- Repositorio con pocas descargas (515) y ningun "like" en el momento de la consulta; el artefacto es una conversion de terceros, no oficial de Qwen.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-6bit/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit/blob/main/BENCHMARKS.md
