# Xylolabs/Qwen3.6-35B-A3B-MLX-6bit

## Resumen

Qwen3.6-35B-A3B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Qwen3.6-35B-A3B desarrollado por el equipo Qwen (Alibaba). El modelo base es un transformer causal de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activados por token, disenado para generacion de texto, razonamiento y programacion agentica. Esta version concreta la publica Xylolabs, que aplica tecnicas de cuantizacion post-entrenamiento (Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques) para reducir el peso de 28,8 GB manteniendo una fidelidad alta respecto al modelo BF16 de referencia.

La relevancia de esta ficha radica en que ofrece pesos optimizados para Apple Silicon via MLX, lo que permite ejecutar un modelo de 35B con activacion de 3B en hardware de consumo con memoria unificada. El modelo base incorpora una arquitectura hibrida con capas Gated DeltaNet (atencion lineal) y capas Gated Attention, ademas de una cabeza MTP (multi-token prediction) en el modelo original. Esta cuantizacion omite el codificador de vision y la cabeza MTP, por lo que es estrictamente texto.

El contexto nativo del modelo base es de 262.144 tokens, extensible hasta 1.010.000 tokens, y la licencia es Apache 2.0 tanto en el modelo base como en la cuantizacion. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion muy reciente (creada el 5 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Gated Attention) |
| Parametros totales | 34.660.608.768 (aprox. 35B) |
| Parametros activos | Aprox. 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6 bits afin (group_size=64, 6,65 bits efectivos/peso); repo de 28,8 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura hibrida de 40 capas con un patron de 10 bloques compuestos por 3 sub-bloques (Gated DeltaNet -> MoE) seguidos de 1 sub-bloque (Gated Attention -> MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de 64 dimensiones. La capa MoE tiene 256 expertos con 8 enrutados + 1 compartido activados por token, con dimension intermedia de experto 512. La dimension oculta es 2048 y el embedding de tokens es de 248.320 (con padding). El modelo fue entrenado con multi-token prediction (MTP) en varias etapas.

Esta cuantizacion concreta de Xylolabs aplica Full-Hessian Block-OBS con GPTQ intra-bloque y reconstruccion por bloques sobre el modelo BF16 de referencia. El mapa de precision es: `embed_tokens` y `lm_head` en 8 bits afin (g64); `linear_attn`, `self_attn`, `shared_expert` y `routed switch_mlp` (40 capas) en 6 bits afin (g64, OBS MoE en 2 pasadas); normas y compuertas del router MoE en bfloat16. Se omite el codificador de vision y la cabeza MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de larga longitud con contexto nativo de 262.144 tokens.
- Razonamiento y codificacion agentica: el modelo base destaca en flujos de frontend y razonamiento a nivel de repositorio segun la model card de Qwen.
- Preservacion de razonamiento (thinking preservation): opcion del modelo base para retener contexto de razonamiento de mensajes historicos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: mencionado en la model card del modelo base (agentic coding).
- Vision y audio: no soportados en esta cuantizacion (codificador de vision omitido).
- Etiquetas think: el modelo base emplea modo de razonamiento con etiquetas think, aunque esta cuantizacion no documenta su comportamiento especifico.

## Casos de uso

- Desarrollo de codigo agentico en local: el modelo base esta optimizado para flujos de frontend y razonamiento a nivel de repositorio; con 262.144 tokens de contexto se puede cargar un repositorio mediano completo y trabajar sobre el con MLX en un Mac con memoria unificada suficiente.
- Asistente de programacion en Apple Silicon: al estar cuantizado para MLX, se integra con `mlx-lm` y permite ejecutar un modelo de 35B/3B activos en un Mac Studio o MacBook Pro con 32-64 GB de memoria unificada, sin GPU dedicada.
- Procesamiento de documentos largos: con contexto nativo de 262.144 tokens se pueden analizar contratos, informes o libros completos en una sola pasada, siempre que la memoria lo permita.
- Generacion de texto y resumen a gran escala en local: la cuantizacion a 6 bits reduce el peso a 28,8 GB, lo que permite desplegar el modelo en entornos con memoria limitada manteniendo una fidelidad del 97,17 % top-1 en WikiText-2 respecto al BF16.
- Prototipado e investigacion en MLX: util para investigadores que quieran evaluar el comportamiento del modelo Qwen3.6-35B-A3B en el ecosistema MLX sin necesidad de infraestructura CUDA.
- Chat conversacional multi-turno: el modelo base esta orientado a conversacion y el contexto largo permite mantener historiales extensos; la cuantizacion mantiene un 98,02 % top-1 en el conjunto Chat segun la tabla de precision.
- Experimentacion con cuantizacion: el repo incluye comparativas de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

La model card de la cuantizacion incluye una tabla de fidelidad respecto al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval). Se reproduce a continuacion:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,828 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 28,795 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 20,722 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 16,530 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion. La model card del modelo base incluye una figura de benchmarks comparativos con Qwen3.5-27B, Gemma4-31B y Qwen3.5-35BA3B, pero los valores numericos no se detallan en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 28,8 GB para los pesos en 6 bits; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen a la KV cache y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra). Para contexto largo (262.144 tokens) se necesita memoria adicional significativa; con 64 GB o mas se puede trabajar con contextos extensos.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior. No esta pensado para GPUs NVIDIA consumer, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (libreria nativa del repo), con el comando `mlx_lm.generate --model Xylolabs/Qwen3.6-35B-A3B-MLX-6bit --prompt "..."`. No compatible directamente con vLLM, llama.cpp u Ollama al ser pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 34,66B | ~3B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors MLX 6-bit |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B | ~3B | 262.144 (ext. 1.010.000) | Apache 2.0 | safetensors BF16 |
| Qwen3.5-35BA3B (referencia en model card) | 35B | ~3B | no disponible | no disponible | no disponible |
| Gemma4-31B (referencia en model card) | 31B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card del modelo base. No se dispone de datos de rendimiento de tareas para establecer una comparacion cuantitativa con alternativas. Para usuarios de MLX, la alternativa directa es la cuantizacion de 8 bits del mismo autor (36,8 GB) o la de 4 bits (20,7 GB), con el trade-off de fidelidad reflejado en la tabla de benchmarks.

## Limitaciones y advertencias

- Esta cuantizacion elimina el codificador de vision y la cabeza MTP del modelo base, por lo que no soporta entrada de imagenes ni decodificacion especulativa con MTP.
- Es exclusiva para MLX; no se puede cargar directamente en vLLM, TGI, llama.cpp u Ollama sin conversion.
- La cuantizacion a 6 bits introduce perdida de fidelidad respecto al BF16 (KL de 0,005390 en WikiText-2 y 0,008581 en held-out), aunque menor que en 4 y 3 bits.
- El "answer check" es de 6/7 en 6 bits, lo que indica que al menos una respuesta de la evaluacion no coincide con la referencia BF16.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni composicion del dataset de entrenamiento del modelo base en la informacion proporcionada.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar un rendimiento multilingue sin evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3.6-35B-A3B en su repositorio original.
- El repo tiene 0 descargas y 0 likes, y fue creado el 5 de diciembre de 2026; es una publicacion muy reciente sin validacion comunitaria amplia.
- Para contexto largo (262.144 tokens) la memoria necesaria crece de forma significativa; 32 GB pueden ser insuficientes para contextos muy extensos.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks de la cuantizacion (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
