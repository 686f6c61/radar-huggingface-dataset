# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Qwen3.6-27B-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen3.6-27B de Alibaba Qwen, publicada por Xylolabs para su uso con la libreria MLX en hardware Apple Silicon. El modelo base es un transformer causal multimodal (texto y vision) de 27.000 millones de parametros con una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Esta version cuantizada elimina el codificador de vision y la cabeza MTP, por lo que es estrictamente texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en equipos Apple con memoria unificada, manteniendo una fidelidad alta respecto al BF16 de referencia: 97,56 % de coincidencia top-1 en WikiText-2 y 98,25 % en el conjunto de chat, con un tamano de 21,856 GB. La cuantizacion se ha realizado con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques con group_size=64, alcanzando 6,51 bits efectivos por peso.

El modelo base prioriza la utilidad en programacion agentica y la preservacion del razonamiento entre turnos, lo que lo hace adecuado para flujos de desarrollo iterativos. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) y Gated Attention, con FFN; 64 capas en patron 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 6 bits (afin g64) en linears; 8 bits (g64) en embed_tokens y lm_head; bfloat16 en norms. 6,51 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B emplea una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuerta (Gated Attention). La configuracion concreta es de 64 capas organizadas en 16 bloques, cada uno con tres sub-bloques de Gated DeltaNet seguidos de FFN y un sub-bloque de Gated Attention seguido de FFN. La dimension oculta es 5120, el FFN tiene dimension intermedia 17408 y el vocabulario esta rellenado a 248.320 tokens. Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de 64 dimensiones.

El entrenamiento incluye preentrenamiento y postentrenamiento, con una cabeza MTP (multi-token prediction) entrenada con multiples pasos, lo que habilita decodificacion especulativa. La model card del modelo base no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO. Esta version cuantizada omite el codificador de vision y la cabeza MTP; la cuantizacion se calibro con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Programacion agentica: razonamiento a nivel de repositorio y flujos de trabajo de frontend.
- Preservacion del razonamiento: opcion de retener contexto de razonamiento de mensajes historicos para desarrollo iterativo.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision: el modelo base incluye codificador de vision, pero esta version cuantizada lo omite; por tanto, no soporta imagenes.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking: el modelo base menciona preservacion de razonamiento; no se detalla el formato de etiquetas think en la informacion disponible.
- Decodificacion especulativa via MTP: presente en el modelo base, omitida en esta cuantizacion.

## Casos de uso

- Asistencia de programacion en local: ejecutar el modelo en un Mac con memoria unificada para autocompletado, refactorizacion y explicacion de codigo, aprovechando su enfoque en razonamiento de repositorio y su contexto de 262.144 tokens.
- Desarrollo agentico iterativo: usar la preservacion de razonamiento entre mensajes para mantener contexto de decisiones tecnicas a lo largo de sesiones largas de depuracion.
- Procesamiento de documentos extensos: analizar contratos, informes o bases de codigo completas dentro de la ventana de contexto nativa sin truncamiento.
- Generacion de codigo de frontend: crear y modificar componentes y flujos de interfaz, area en la que el modelo base declara mejoras de fluidez y precision.
- Chatbot de atencion al cliente en local: desplegar conversaciones multi-turno con contexto largo en infraestructura Apple, sin depender de la nube.
- Prototipado e investigacion: evaluar el comportamiento de un modelo de 27B en hardware de consumo antes de escalar a despliegues mayores.
- Generacion de documentacion tecnica: redactar y mantener documentacion a partir de codigo y especificaciones dentro de un contexto amplio.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad frente al BF16 de referencia (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,580 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 21,856 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,495 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,401 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion. La model card del modelo base incluye una tabla comparativa con Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B, pero los valores numericos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: 21,856 GB de pesos en 6 bits; se recomienda al menos 24-32 GB de memoria unificada para margen de activaciones y cache KV.
- Hardware objetivo: Apple Silicon con MLX (M1/M2/M3/M4 Pro, Max o Ultra). No esta pensado para GPU NVIDIA.
- Cabe en consumer hardware Apple: si, en configuraciones con 32 GB o mas de memoria unificada; en 24 GB puede ser ajustado segun la longitud de contexto.
- Despliegue: mlx-lm (comando `mlx_lm.generate`); no compatible directamente con vLLM, TGI, llama.cpp ni Ollama, que requieren otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-27B-MLX-6bit | ~27B (26,9B reales) | 262.144 nativos | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.6-27B-MLX-8bit | ~27B | 262.144 nativos | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (BF16) | ~27B | 262.144 nativos | safetensors BF16 | Apache 2.0 | Hugging Face |
| Xylolabs Qwen3.6-27B-MLX-4bit | ~27B | 262.144 nativos | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |

Las variantes 4 y 8 bits del mismo autor ofrecen un compromiso entre tamano y fidelidad: la de 4 bits ocupa 15,495 GB con 93,56 % top-1 en WikiText-2, mientras que la de 8 bits ocupa 28,580 GB con 98,00 %. La de 6 bits se situa en un punto intermedio con 97,56 %. No se dispone de comparativas con cuantizaciones GGUF de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: el codificador de vision del modelo base se ha eliminado, por lo que no procesa imagenes.
- Sin cabeza MTP: no se puede usar decodificacion especulativa multi-token con esta cuantizacion.
- Perdida de fidelidad respecto a BF16: 2,44 % de discrepancia top-1 en WikiText-2 y 1,75 % en chat; aceptable para la mayoria de usos, pero a considerar en tareas de alta precision.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas: no se detalla la cobertura linguistica; verificar antes de desplegar en produccion multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.6-27B y las dependencias de MLX.
- Compatibilidad limitada: solo MLX; no funciona con vLLM, TGI, llama.cpp ni Ollama sin conversion.
- Contexto extensible: la extension hasta 1.010.000 tokens puede degradar la calidad y aumentar el consumo de memoria; no verificada en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit/blob/main/BENCHMARKS.md
- mlx-lm: https://github.com/ml-explore/mlx-lm
