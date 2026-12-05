# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Qwen3-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo denso Qwen/Qwen3-4B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal denso de 4.022 millones de parametros (3,6B no-embedding) con 36 capas y atencion GQA (32 cabezas Q, 8 KV), disenado para generacion de texto, razonamiento, codigo y uso agentico con soporte de tool calling.

La relevancia de esta variante concreta esta en el compromiso entre tamano y fidelidad: el checkpoint ocupa 2,039 GB (4,05 bits por peso) y mantiene una divergencia KL de 0,157 frente a los pesos BF16 del modelo original en WikiText-2, con un 84,89 % de coincidencia top-1. Xylolabs aplica una mezcla de precisiones (MLP en 3 bits, atencion y capas sensibles en 4/3 bits, embeddings y LM head en 6 bits, RMSNorms en BF16) mediante OBS con Hessiano completo en dos pasadas y reconstruccion por bloques, una tecnica mas costosa que el redondeo simple (RTN) pero que reduce el dano en regimenes por debajo de 4,5 bits por peso.

El contexto nativo es de 32.768 tokens, ampliable a 131.072 con YaRN, y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El modelo hereda las capacidades del Qwen3-4B original, incluido el modo thinking con etiquetas think y el cambio entre razonamiento y dialogo directo dentro de un mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32 Q / 8 KV |
| Parametros totales | 4.022.468.096 (4,0B; 3,6B no-embedding) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine 3-bit con mezcla de precisiones (MLP 3-bit, atencion 4/3-bit, embeddings y LM head 6-bit, RMSNorm BF16), group size 64; disponibles variantes 8, 6 y 4 bits del mismo autor |
| Idiomas soportados | mas de 100 idiomas y dialectos segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,039 GB, 4,05 bits por peso |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso con 36 capas, normalizacion RMSNorm, atencion con query-key normalization y GQA (32 cabezas de query, 8 de key/value), entrenado por Qwen en dos fases: preentrenamiento y post-entrenamiento con alineacion de preferencias humanas. La model card del modelo base no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset; solo indica que el post-entrenamiento cubre razonamiento, seguimiento de instrucciones, capacidades agenticas y multilinguesimo.

La contribucion tecnica de esta variante es el proceso de cuantizacion. Xylolabs aplica OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques, en lugar del redondeo a la media mas cercana. La asignacion de precision es heterogenea: las proyecciones MLP (gate/up/down_proj) van a 3 bits, las capas de atencion y las capas tempranas/tardias sensibles a 4 o 3 bits, los embeddings y el LM head a 6 bits, y las RMSNorm se mantienen en BF16. El resultado son 4,05 bits por peso efectivos y una perdida de fidelidad notablemente menor que la de una cuantizacion uniforme de 3 bits, a costa de un formato que solo es interpretable por mlx-lm.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno con contexto largo (hasta 32K nativo, 131K con YaRN).
- Razonamiento complejo en modo thinking (matematicas, logica, codigo) y modo no-thinking para respuestas directas, conmutables dentro del mismo modelo mediante etiquetas think.
- Generacion de codigo, explicacion y depuracion en multiples lenguajes.
- Tool calling / function calling en ambos modos, orientado a integracion con APIs externas.
- Capacidades agenticas y razonamiento multi-paso para tareas que requieren planificacion.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones alineado con preferencias humanas.

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot privado en un MacBook con 8-16 GB de memoria unificada usando mlx-lm, sin enviar datos a la nube, gracias a los 2,04 GB del checkpoint y al contexto de 32K.
- Generacion de codigo en el editor: autocompletado y explicacion de fragmentos en un plugin local para Xcode o VS Code sobre Apple Silicon, donde la latencia de un modelo de 4B cuantizado a 3 bits es aceptable para sugerencias interactivas.
- Automatizacion de tareas con agentes: pipelines que combinan tool calling con razonamiento multi-paso (consulta de APIs, parseo de resultados, sintesis) en entornos de desarrollo con GPU integrada.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion de contratos o articulos de hasta 32K tokens, ampliable a 131K con YaRN cuando se necesita contexto extendido.
- Traduccion y atencion al cliente multilingue: respuestas en mas de 100 idiomas en un despliegue de escritorio, util para prototipos de soporte sin infraestructura cloud.
- Educacion y tutoria: explicaciones paso a paso en modo thinking para problemas de matematicas o fisica, con la posibilidad de cambiar a modo directo para respuestas breves.
- Prototipado rapido de aplicaciones LLM: banco de pruebas de bajo coste en hardware Apple para validar prompts y flujos antes de migrar a un modelo mayor en servidor.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no indicado |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no indicado |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,1-2,5 GB para los pesos mas overhead de inferencia; en la practica, un Mac con 8 GB de memoria unificada es suficiente para contextos moderados, y 16 GB deja margen para contextos largos y otras aplicaciones.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX; no esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: no en el sentido CUDA; en Apple Silicon cabe en cualquier Mac con 8 GB o mas, incluidos MacBook Air y Mac mini de gama base.
- Opciones de despliegue: mlx-lm (libreria oficial, comando `mlx_lm.generate`), mlx-lm.server para exponer una API compatible con OpenAI, y aplicaciones que integren MLX directamente. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del chip concreto (ancho de banda de memoria) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-MLX-3bit | 4,0B | 32K (131K YaRN) | MLX safetensors, 2,039 GB | Apache 2.0 | Hugging Face (este repo) |
| Xylolabs Qwen3-4B-MLX-4bit | 4,0B | 32K (131K YaRN) | MLX safetensors, 2,318 GB | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32K (131K YaRN) | safetensors, ~8 GB | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3-4B en GGUF (comunidad) | 4,0B | 32K (131K YaRN) | GGUF, ~2,5 GB en Q4_K_M | Apache 2.0 | Hugging Face (multiples autores) |

La comparativa directa con otras cuantizaciones de 3 bits del mismo modelo no esta disponible en la informacion proporcionada; la model card menciona una comparacion con "rivales de la comunidad" y lineas base RTN en su BENCHMARKS.md, pero no se incluyen los valores en el material disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: KL de 0,157 y 84,89 % de coincidencia top-1 en WikiText-2 frente a BF16. Para tareas sensibles a la fidelidad exacta (extraccion de datos, codigo critico) es preferible la variante de 4, 6 u 8 bits del mismo autor.
- El formato MLX solo funciona en Apple Silicon con mlx-lm; no se puede desplegar en servidores NVIDIA, TPU ni en la mayoria de plataformas cloud.
- Riesgo de alucinacion inherente al modelo base, agravado por la perdida de precision de la cuantizacion en regimenes de baja fidelidad.
- La model card advierte sobre repeticiones sin fin en el modelo base; recomienda ajustar los parametros de muestreo y fijar `presence_penalty` en 1,5.
- El contexto nativo es de 32.768 tokens; superarlo requiere configuracion YaRN, que puede alterar la calidad de las respuestas y no esta validada en esta variante cuantizada.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad especificas para esta cuantizacion; se heredan las del modelo base, no documentadas en el material disponible.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero se recomienda conservar el aviso de licencia y atribuir tanto a Qwen como a Xylolabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia sobre cuantizacion (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
