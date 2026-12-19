# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

`Xylolabs/Qwen3.6-35B-A3B-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo base `Qwen/Qwen3.6-35B-A3B`, un modelo de lenguaje causal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El modelo original cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, con una longitud de contexto nativa de 262.144 tokens extensible hasta 1.010.000. La version cuantizada, publicada por Xylolabs, pesa 16,530 GB y esta calibrada con OBS, GPTQ y reconstruccion por bloques (`group_size=64`, 3,82 bits efectivos por peso), lo que la hace util para entornos con memoria limitada como Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo con memoria unificada, a costa de una degradacion medible en calidad (KL de 0,049861 en WikiText-2 frente a 0,004650 del 8-bit). El modelo base destaca por su enfoque en programacion agentica, preservacion del razonamiento entre turnos y una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con Gated Attention.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido: 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)), 40 capas, con MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 3-bit (3,82 bits efectivos/peso, group_size=64); precisiones mixtas: 8-bit en embeddings/lm_head, 6-bit en atencion/GDN/expertos compartidos, 3-bit en expertos enrutados, bfloat16 en normas y router gates |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards: `model-00001-of-00004.safetensors` a `model-00004-of-00004.safetensors` |
| Tamano del repo | 16,6 GB |
| Dimension oculta | 2048 |
| Capas | 40 |
| Embedding de tokens | 248.320 (padded) |
| Expertos | 256 totales, 8 enrutados + 1 compartido, dimension intermedia 512 |
| Cabezas de atencion | Gated Attention: 16 Q, 2 KV, dim 256; Gated DeltaNet: 32 V, 16 QK, dim 128 |

## Arquitectura y entrenamiento

El modelo base `Qwen3.6-35B-A3B` emplea una arquitectura hibrida de transformer con dos mecanismos de atencion intercalados: Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y Gated Attention (16 cabezas Q, 2 KV, dimension 256, RoPE de 64 dimensiones). El layout es 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)`, lo que reduce el coste cuadratico de la atencion en contextos largos. La capa MoE tiene 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El modelo fue entrenado con multi-step MTP (multi-token prediction).

El modelo original fue preentrenado y postentrenado por Qwen, con enfasis declarado en "Agentic Coding" (flujos de frontend y razonamiento a nivel de repositorio) y "Thinking Preservation" (retencion del contexto de razonamiento entre mensajes historicos). No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion de Xylolabs se realizo con calibracion OBS (Optimal Brain Surgeon), GPTQ y reconstruccion por bloques, con dos pasadas para los expertos MoE; el encoder de vision y la cabeza MTP fueron excluidos de la cuantizacion.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y programacion agentica, con soporte declarado para flujos de frontend y razonamiento a nivel de repositorio.
- Preservacion del contexto de razonamiento entre turnos (Thinking Preservation), que permite retener el razonamiento de mensajes historicos.
- Capacidad multimodal en el modelo base (Vision Encoder), aunque la version cuantizada MLX 3-bit excluye el encoder de vision y es solo texto.
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado como enfoque principal del modelo base, sin detalles tecnicos concretos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Programacion agentica en local: el modelo esta disenado para razonamiento a nivel de repositorio y flujos de frontend; con 262.144 tokens de contexto puede cargar varios ficheros de un proyecto y mantener conversaciones iterativas con preservacion del razonamiento.
- Asistente de codigo en Apple Silicon: al ser una cuantizacion MLX de 16,5 GB, puede ejecutarse en Mac con memoria unificada de 32 GB o superior mediante `mlx-lm`, sirviendo como asistente de desarrollo offline.
- Analisis de documentos largos: la ventana de contexto extensible hasta 1.010.000 tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Prototipado rapido de agentes: la combinacion de MoE con 3B parametros activos reduce el coste por token frente a un modelo denso de 35B, adecuado para iterar en pipelines de agentes antes de pasar a produccion.
- Generacion de codigo en entornos con memoria limitada: la precision mixta (8-bit en embeddings, 6-bit en atencion, 3-bit en expertos) mantiene la calidad en las capas sensibles mientras reduce el peso total a 16,5 GB.
- Chat conversacional multi-turno: el modelo base esta etiquetado como `conversational` y `text-generation`, y la preservacion del razonamiento entre turnos facilita dialogos tecnicos largos.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usarlo como referencia para estudiar el impacto de la cuantizacion a 3 bits en modelos MoE.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, chat y texto reservado (held-out). No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

La cuantizacion de 3 bits multiplica por aproximadamente 10 el KL de WikiText-2 respecto a la de 8 bits y reduce el top-1 en unos 6,5 puntos, pero mantiene un 7/7 en la comprobacion de respuestas. El autor recomienda comparar con la version de 4 bits (20,722 GB) cuando la memoria lo permita.

## Requisitos de hardware

- VRAM/memoria estimada: 16,530 GB de pesos en 3 bits; con overhead de MLX y KV cache para contextos largos, se recomienda al menos 24-32 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon con memoria unificada (M2/M3/M4 Max o Ultra, 32 GB o mas) por el formato MLX; el autor midio la fidelidad en NVIDIA H200, pero la ejecucion nativa es MLX.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas; en GPUs NVIDIA de consumo no es el formato nativo (habria que convertir o usar otra cuantizacion).
- Opciones de despliegue: `mlx-lm` (libreria declarada); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, aunque esta cuantizacion concreta esta en formato MLX.
- Latencia y throughput: no disponible. Con 3B parametros activos por token, el coste de computo por token es bajo en relacion con el tamano total, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B MLX 3-bit | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors, 16,5 GB | Cuantizacion 3,82 bits efectivos, solo texto |
| Xylolabs Qwen3.6-35B-A3B MLX 4-bit | 35B / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | MLX safetensors, 20,7 GB | Mayor fidelidad (KL 0,018223 en WikiText-2) |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B / 3B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | Transformers safetensors | Modelo base, incluye encoder de vision y MTP |
| Qwen3.5-35BA3B | 35B / 3B activos | no disponible | Apache 2.0 | Transformers | Generacion anterior de la serie, citada en la tabla de benchmarks del autor |
| Gemma4-26BA4B | 26B / 4B activos | no disponible | no disponible | Transformers | Alternativa MoE citada en la tabla de benchmarks del autor |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma apreciable: KL de 0,049861 en WikiText-2 frente a 0,004650 en 8-bit, y top-1 de 90,91 % frente a 97,48 %. El propio autor recomienda la version de 4 bits cuando la memoria lo permita.
- La version cuantizada excluye el encoder de vision y la cabeza MTP, por lo que no soporta entrada multimodal ni decodificacion especulativa con MTP.
- El modelo es solo texto en esta version; las capacidades de vision del modelo base no estan disponibles.
- Riesgo de alucinacion: no se publican evaluaciones especificas de factualidad; como todo modelo de lenguaje, puede generar contenido incorrecto.
- Sesgos: no se proporciona informacion sobre sesgos conocidos en la documentacion disponible.
- Idiomas soportados: no disponible; no se puede confirmar el soporte multilingue de esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene verificar los terminos del modelo base Qwen3.6-35B-A3B.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El formato MLX limita el despliegue nativo a Apple Silicon; en otros entornos requiere conversion o el uso de otra cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
