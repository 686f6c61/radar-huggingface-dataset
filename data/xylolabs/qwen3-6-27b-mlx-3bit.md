# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen

Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3.6-27B de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 27.000 millones de parametros con arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion con compuerta (Gated Attention), disenado para cargas de trabajo agénticas y de codigo. Esta version cuantizada reduce el peso a 13,401 GB (3,99 bits efectivos por peso) frente a los aproximadamente 54 GB del modelo BF16, lo que permite ejecutarlo en equipos con memoria unificada limitada.

La cuantizacion emplea Full-Hessian Block-OBS con GPTQ intra-bloque y reconstruccion por bloques (group_size=64), dejando el encoder de vision y la cabeza MTP fuera del paquete. El resultado es un modelo solo de texto, orientado a generacion de texto y conversacion, que mantiene una fidelidad del 88,78% en top-1 sobre WikiText-2 respecto a la referencia BF16. Es relevante para desarrolladores que trabajan en macOS con Apple Silicon y necesitan un modelo de 27B en un espacio de almacenamiento y memoria reducido, aceptando una perdida de precision medible frente a las variantes de 4 y 6 bits del mismo autor.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El contexto nativo del modelo original es de 262.144 tokens, extensible hasta 1.010.000, aunque la cuantizacion no altera esa capacidad de ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 bloques de (3 x Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit affine con group_size=64 (3,99 bits efectivos/peso); capas embed_tokens y lm_head en 8-bit; v_proj e in_proj_{a,b} en 6-bit; normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards |
| Tamano del repo | 13,4 GB |
| Libreria | mlx-lm |
| Modelo base | Qwen/Qwen3.6-27B (commit 1cda14dd71a3) |
| Dimension oculta | 5.120 |
| Capas | 64 |
| Cabezas de atencion (Gated Attention) | 24 Q / 4 KV, head dim 256, RoPE dim 64 |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 V / 16 QK, head dim 128 |
| FFN intermedio | 17.408 |
| Embedding / salida | 248.320 (padded) |
| MTP | entrenado con multi-steps (cabeza excluida en esta cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida poco habitual: 64 capas organizadas en 16 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet (atencion lineal con estado recurrente) seguidas de una subcapa de Gated Attention clasica con 24 cabezas de consulta y 4 de clave-valor. Esta mezcla busca combinar la eficiencia de la atencion lineal en contextos largos con la precision de la atencion completa. El modelo incluye una cabeza MTP (multi-token prediction) entrenada con multiples pasos, lo que habilita decodificacion especulativa, aunque esta cuantizacion la excluye.

El entrenamiento del modelo base combina preentrenamiento y postentrenamiento; la model card menciona formacion en codigo agéntico, razonamiento a nivel de repositorio y preservacion de contexto de razonamiento entre mensajes historicos (thinking preservation). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se aplico RLHF o DPO. La cuantizacion de Xylolabs se calibro con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, con un esquema de precision mixta por modulo (8-bit para embeddings y cabeza, 6-bit para proyecciones de atencion lineal y v_proj, 3-bit para el resto de atencion y MLP).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y codigo: el modelo base esta optimizado para flujos de trabajo agénticos de codigo, incluyendo razonamiento a nivel de repositorio y frontend.
- Modo thinking con preservacion de contexto de razonamiento entre mensajes historicos (etiquetas think).
- Soporte de tool calling y function calling (heredado del modelo base Qwen3.6).
- Capacidades agénticas multi-paso.
- Capacidades multilingues: no disponible en detalle; el modelo base Qwen es multilingue, pero esta ficha no dispone de la lista concreta de idiomas.
- Vision: el encoder de vision del modelo base queda excluido de esta cuantizacion, por lo que esta version es solo de texto.
- Decodificacion especulativa via MTP: la cabeza MTP no se incluye en este paquete, por lo que esta capacidad no esta disponible en la variante cuantizada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: con 13,4 GB el modelo cabe en equipos con 16 GB de memoria unificada, permitiendo autocompletado y generacion de funciones sin conexion a la nube, aprovechando el enfasis del modelo base en codigo agéntico.
- Razonamiento sobre repositorios: la ventana de 262.144 tokens permite cargar varios ficheros de un proyecto y hacer preguntas de arquitectura o refactorizacion, aunque la cuantizacion de 3 bits degrada la fidelidad respecto a 4 o 6 bits.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo gracias a los 262.144 tokens, desplegables en portatiles con memoria unificada para prototipado o entornos de baja concurrencia.
- Procesamiento de documentos extensos: resumen y extraccion de informacion de contratos o informes que superan los 100.000 tokens, usando la ventana extendida del modelo base.
- Agentes de automatizacion con tool calling: integracion en pipelines que requieren llamadas a funciones y razonamiento multi-paso, siempre que la perdida de precision del 3-bit sea aceptable para la tarea.
- Prototipado rapido en macOS: validacion de prompts y flujos agénticos antes de migrar a la variante de 4 bits (15,495 GB) o al modelo BF16 en servidores, gracias a la API de mlx-lm.
- Generacion de codigo en entornos con restricciones de memoria: cuando no hay GPU dedicada y se dispone de un Mac con 16-24 GB, esta variante es la unica forma de ejecutar un 27B con contexto largo.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente a la referencia BF16 (step=1024), publicados por el autor:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| MLX 6-bit | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| MLX 4-bit | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| MLX 3-bit (esta ficha) | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. La model card del modelo base incluye una tabla comparativa con Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B, pero los valores numericos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: 13,4 GB para los pesos en 3-bit; con overhead de mlx-lm y cache KV para contexto largo, se recomienda al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1 Pro/Max, M2 Pro/Max/Ultra, M3/M4 Pro/Max/Ultra) con memoria unificada de 16 GB o superior. No es compatible con CUDA de forma nativa; requiere mlx-lm.
- Cabe en GPU consumer: si, en Mac con 16 GB o mas. En GPUs NVIDIA consumer no es desplegable directamente por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria nativa), con el comando `mlx_lm.generate`. No compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs Qwen3.6-27B-MLX-3bit | ~26,9B | 262.144 | 13,4 GB | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.6-27B-MLX-4bit | ~26,9B | 262.144 | 15,5 GB | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3.6-27B-MLX-6bit | ~26,9B | 262.144 | 21,9 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.6-27B (BF16) | ~27B | 262.144 | ~54 GB (estimado) | Apache 2.0 | safetensors HF |

La comparativa se limita a las variantes del mismo autor porque no se dispone de datos de otros modelos cuantizados en MLX de tamano similar en la informacion proporcionada. La diferencia clave entre variantes es la fidelidad: el 3-bit pierde aproximadamente 5 puntos de top-1 frente al 4-bit (88,78% vs 93,56% en WikiText-2) y falla 1 de 7 comprobaciones de respuesta, mientras que el 4-bit acierta 7 de 7.

## Limitaciones y advertencias

- Perdida de fidelidad medible: 88,78% de top-1 en WikiText-2 y 6/7 en answer check, frente al 7/7 de las variantes de 4, 6 y 8 bits. El autor la recomienda solo para uso con memoria limitada.
- Solo texto: el encoder de vision del modelo base queda excluido, por lo que no procesa imagenes.
- Sin cabeza MTP: no se puede usar decodificacion especulativa con esta variante.
- Compatibilidad restringida: formato MLX, solo ejecutable con mlx-lm en Apple Silicon. No desplegable en vLLM, SGLang, TGI, llama.cpp ni Ollama.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva de 3 bits en las proyecciones de atencion y MLP.
- Idiomas: la lista concreta no esta disponible; el rendimiento multilingue puede degradarse mas que en ingles con cuantizacion de 3 bits.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base Qwen3.6-27B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.6-27B por si imponen restricciones adicionales.
- Contexto extendido a 1.010.000 tokens: la extension requiere configuracion adicional y el rendimiento en contextos muy largos no esta validado para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, dentro del repo del modelo)
