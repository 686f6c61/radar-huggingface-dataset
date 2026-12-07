# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta NVFP4 del modelo Qwen4-35B-A3B, desarrollada por Xylolabs. El modelo base es un transformer MoE (mixture of experts) de la familia Qwen4 de Alibaba, disenado para inferencia eficiente con atencion hibrida (linear attention combinada con atencion clasica) y capacidades multimodales de imagen-texto. Esta version cuantizada reduce el peso a 46,88 GB en 11 shards de safetensors, manteniendo en BF16 las capas sensibles (atencion, expertos compartidos, embeddings, torre visual y cabeza de salida).

La relevancia de esta ficha radica en que ofrece un formato NVFP4 (FP4 E2M1 con escalas de grupo FP8 E4M3 y escalas tensoriales FP32) optimizado para GPUs Blackwell (SM100) y Hopper (SM90), con metricas de divergencia KL publicadas frente al modelo base en BF16. El autor reporta una reduccion del 61,67% en el error cuadratico medio (MSE) de la Hessiana completa respecto a la cuantizacion RTN de ModelOpt, lo que la posiciona como una alternativa de alta fidelidad para despliegue en produccion con vLLM, SGLang o TensorRT-LLM.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: 40 capas con 256 expertos enrutados por capa (30.720 proyecciones de expertos en total), atencion hibrida y torre visual. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion disponible no detalla la longitud de contexto ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear attention + atencion clasica), torre visual y capas MTP |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 + escalas de grupo FP8 E4M3 cada 16 + escalas tensoriales FP32); PLE n-gram embedding en FP8 E4M3; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,88 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando atencion lineal con atencion clasica (hibrida), hiper-conexiones y una torre visual para entrada de imagen. Incluye ademas capas MTP (multi-token prediction) y un mecanismo de embedding n-gram PLE dividido en 128 shards. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion de Xylolabs aplica ModelOpt en modo MIXED_PRECISION: las 30.720 proyecciones de expertos enrutados se calibran con Full-Hessian Block-OBS, GPTQ intra-bloque de 16 columnas, reajuste de escalas FP8 E4M3 y descenso de coordenadas E2M1 con complemento de Schur. Los 128 shards del embedding PLE usan FP8 E4M3 con escala escalar global de 0,005127. Permanecen en BF16 la atencion, la atencion lineal, los expertos compartidos, las normas, las hiper-conexiones, `embed_tokens`, `lm_head`, la torre visual (`model.visual.*`) y `mtp.*`. El autor reporta una reduccion del 61,67% en el MSE de la Hessiana completa frente a la cuantizacion RTN de ModelOpt.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre visual conservada en BF16.
- Generacion de codigo y matematicas (el autor incluye evaluaciones en dominios de codigo y prosa en coreano).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base se sirve via Qwen Cloud con herramientas integradas.
- Razonamiento agentico multi-paso: el modelo base Qwen4-Max esta disenado para aplicaciones agenticas de largo horizonte; se desconoce si esta variante conserva esas capacidades completas.
- Capacidades multilingues: no disponibles; la evaluacion del autor incluye coreano, pero no se especifica la lista de idiomas.
- Modo thinking: no confirmado en la informacion disponible.
- Decodificacion especulativa via capas MTP (`mtp.*` en BF16).

## Casos de uso

- Despliegue de inferencia multimodal en produccion: el modelo acepta imagen y texto, por lo que puede usarse en pipelines de analisis de documentos, capturas o graficos donde se requiera extraer informacion y generar respuestas en lenguaje natural.
- Servicio de chat multi-turno a gran escala: con vLLM o SGLang y cuantizacion NVFP4, el peso de 46,88 GB permite servir el modelo en una unica GPU Blackwell o Hopper de 80 GB, reduciendo costes frente al BF16.
- Generacion de codigo asistida: el modelo base conserva capacidades de codigo (el autor evalua en dominio de codigo) y puede integrarse en entornos de desarrollo con tool calling si el modelo base lo soporta.
- Razonamiento sobre documentos largos: aunque la longitud de contexto no se especifica, la arquitectura Qwen4 esta orientada a contextos extensos; conviene validar el limite real antes de usarlo en produccion.
- Evaluacion y benchmarking de cuantizaciones: las metricas KL publicadas (WikiText-2, chat, coreano/codigo/prosa) permiten comparar esta variante NVFP4 con las versiones GGUF Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo autor.
- Investigacion en tecnicas de cuantizacion: el uso de Full-Hessian Block-OBS, GPTQ intra-bloque y descenso de coordenadas E2M1 con complemento de Schur sirve como referencia para estudiar el impacto de NVFP4 en modelos MoE.
- Despliegue en GPUs Blackwell con W4A4: la variante W4A4 aplica cuantizacion dinamica NVFP4 a las activaciones de `gate_up` y `down`, adecuada para maximizar throughput en SM100 a costa de mayor divergencia KL.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL y acuerdo top-1 frente al modelo base en BF16, evaluadas sobre WikiText-2 (80 chunks), chat (40 chunks) y un conjunto held-out de coreano/codigo/prosa (40 chunks).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 46,88 GB | 0,065372 | 90,19% | 0,027413 | 0,074712 | 90,84% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,108185 | 87,09% | 0,052129 | 0,123247 | 87,70% | - |
| Xylolabs Q8_0 | 59,08 GB | 0,029014 | 93,21% | 0,014375 | 0,031739 | 93,90% | 7/7 |
| Xylolabs Q6_K | 51,75 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,74% | 7/7 |
| Xylolabs Q5_K_M | 42,37 GB | 0,034533 | 92,40% | 0,018050 | 0,039316 | 93,39% | 7/7 |
| Xylolabs Q4_K_M | 35,17 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 46,88 GB de pesos en NVFP4; con overhead de activaciones y cache KV, se recomienda al menos 60-70 GB para W4A16 y algo mas para W4A4.
- GPU recomendadas: Blackwell (SM100) para la ruta W4A4 con cuantizacion dinamica de activaciones; Hopper (SM90) para W4A16 con dequantizacion a BF16. Una H100 de 80 GB o una B200 son adecuadas.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 de 24 GB no es suficiente para los 46,88 GB de pesos. Se requeriria multi-GPU consumer o una GPU profesional de 48 GB o mas.
- Opciones de despliegue: vLLM (`--quantization modelopt`), SGLang (`--quantization modelopt_fp4`), TensorRT-LLM. Requiere soporte de Qwen4 y ModelOpt MIXED_PRECISION NVFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-NVFP4 | 56,8 B totales | no disponible | NVFP4 (safetensors) | 46,88 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-GGUF Q8_0 | 56,8 B totales | no disponible | GGUF | 59,08 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-GGUF Q4_K_M | 56,8 B totales | no disponible | GGUF | 35,17 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | BF16 safetensors | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos alternativos de otros desarrolladores con caracteristicas equivalentes.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto al BF16: KL de 0,065 en WikiText-2 y top-1 del 90,19%, inferior al Q8_0 (93,21%) y al Q6_K (92,77%). Para tareas sensibles a la fidelidad, valorar formatos de mayor precision.
- La variante W4A4 degrada aun mas la fidelidad (top-1 87,09% en WikiText-2) y no supera el answer check (7/7) que si pasan las variantes W4A16 y GGUF.
- Requiere versiones de vLLM, SGLang o TensorRT-LLM con soporte de Qwen4 y ModelOpt MIXED_PRECISION NVFP4; no funciona con llama.cpp ni Ollama en este formato.
- La longitud de contexto y los idiomas soportados no se detallan en la informacion disponible; es imprescindible validarlos contra la model card del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o toxicidad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B y las dependencias de ModelOpt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (7 de diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF del mismo autor: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
