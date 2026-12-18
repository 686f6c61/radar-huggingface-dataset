# rananeko999/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje causal multilingue con codificador de vision, desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto (`rananeko999/Qwen3.5-9B`) es un fine-tuning del modelo base `Qwen/Qwen3.5-9B-Base` publicado bajo licencia Apache 2.0, con pipeline `image-text-to-text` y pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y KTransformers.

La propuesta tecnica de Qwen3.5 combina una arquitectura hibrida que alterna Gated DeltaNet (atencion lineal) con Gated Attention clasica, junto con capas de mezcla dispersa (MoE) y entrenamiento multi-etapa con MTP (multi-token prediction). El modelo declara una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, y cobertura de 201 idiomas y dialectos, lo que lo situa en la gama de modelos de 9B con contexto largo y capacidades multimodales.

El interes practico de esta ficha radica en que el modelo base Qwen3.5-9B compite con modelos de mayor tamano (GPT-OSS-20B/120B, Qwen3-Next-80B-A3B) en benchmarks de conocimiento y STEM, manteniendo un coste de inferencia propio de un modelo de 9B. No obstante, al tratarse de un fine-tuning de un tercero con 0 descargas y 0 likes, conviene verificar la fidelidad del checkpoint frente al modelo oficial antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; layout hibrido 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 9.653.104.368 (9B segun model card) |
| Parametros activos | no disponible (la model card menciona sparse Mixture-of-Experts pero no detalla parametros activos) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de atencion: por cada bloque de 4 subcapas, tres usan Gated DeltaNet (atencion lineal con 32 cabezas para V, 16 para QK y dimension de cabeza 128) y una usa Gated Attention clasica (16 cabezas Q, 4 KV, dimension 256, RoPE de dimension 64). La dimension oculta es 4096, con 32 capas, FFN de dimension intermedia 12288 y embeddings de 248.320 tokens (padded). Incluye un modulo de MTP (multi-token prediction) entrenado con multiples pasos, lo que habilita decodificacion especulativa nativa.

Segun la model card, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales (vision-lenguaje unificado), RL escalado a entornos de millones de agentes y una infraestructura que declara cerca del 100% de eficiencia en entrenamiento multimodal respecto a texto puro. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset, ni si se uso RLHF, DPO u otra tecnica de alineacion concreta.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun la model card.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`).
- Generacion de codigo y resolucion de problemas matematicos y de STEM.
- Soporte multilingue amplio (201 idiomas y dialectos declarados).
- Capacidades de agente y orquestacion multi-turno, con RL entrenado en entornos de agentes.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Decodificacion especulativa via MTP multi-step.

## Casos de uso

- Atencion al cliente multilingue: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones largas con historial completo y documentacion adjunta, atendiendo usuarios en cualquiera de los 201 idiomas declarados sin cambiar de modelo.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de capturas, formularios o graficos combinados con texto, util para back-office financiero o legal.
- Asistentes de codigo en IDE: el modelo puede integrarse en pipelines de autocompletado y revision de PRs, aprovechando el contexto largo para incluir varios ficheros del repositorio en la ventana.
- Agentes autonomos multi-paso: el entrenamiento con RL en entornos de agentes y el soporte de MTP lo hacen adecuado para tareas que requieren planificacion y ejecucion iterativa con herramientas.
- Razonamiento STEM en educacion: los resultados en MMLU-Pro (82,5) y MMLU-Redux (91,4) lo situan como candidato para tutoria automatica de matematicas y ciencias.
- Generacion de codigo en produccion: desplegado con vLLM o SGLang, puede servir peticiones de generacion de codigo con baja latencia gracias a la atencion lineal Gated DeltaNet.
- Traduccion y localizacion: la cobertura de 201 idiomas permite usarlo como motor de traduccion en productos con mercados diversos.

## Benchmarks y rendimiento

La model card incluye resultados parciales de la seccion de lenguaje. Los datos disponibles son:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

El extracto de la model card se corta en la fila de MMLU-Redux, por lo que no se han podido recuperar el resto de benchmarks (HumanEval, GSM8K, vision, agentes, etc.). No se deben asumir valores no presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB de pesos (tamano del repo), por lo que se necesitan al menos 24 GB de VRAM para cargar el modelo completo en precision nativa.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para BF16 ajustado; para contexto muy largo (262k+) se recomienda A100/H100 por el coste de la KV cache.
- Cabe en consumer GPU: si en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar a 8 bits o 4 bits, aunque el repo no publica cuantizaciones oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers segun la model card. No se menciona soporte explicito de llama.cpp u Ollama, aunque al ser safetensors es probable que existan conversiones comunitarias no listadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (este repo) | 9B | 262.144 (ext. 1.010.000) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | 79,1 | Apache 2.0 (presumible) | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |

Qwen3.5-9B supera en MMLU-Pro a GPT-OSS-20B (82,5 frente a 74,8) con menos de la mitad de parametros, y se acerca a Qwen3-Next-80B-A3B-Thinking (82,7) con un modelo de 9B. La comparativa de contexto y licencia de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de terceros: `rananeko999/Qwen3.5-9B` es un fine-tuning del modelo oficial `Qwen/Qwen3.5-9B-Base`, con 0 descargas y 0 likes. No hay evidencia publicada de la calidad del fine-tuning ni de que los pesos coincidan con el modelo oficial; conviene verificar checksums y evaluar antes de usar en produccion.
- Riesgo de alucinacion: como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contextos muy largos o en idiomas de baja representacion dentro de los 201 declarados.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; la model card no incluye seccion de limitaciones ni de evaluacion de sesgos.
- Idiomas: se declaran 201 idiomas y dialectos, pero no se especifica el rendimiento por idioma; el espanol esta presumiblemente cubierto pero sin datos concretos.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un fine-tuning de terceros sobre un modelo base, es responsabilidad del usuario verificar que el fine-tuning cumple las condiciones del modelo base.
- Contexto extendido: la extension hasta 1.010.000 tokens requiere tecnicas adicionales (RoPE scaling, etc.) no detalladas en la informacion disponible; el rendimiento en contextos muy largos no esta verificado.
- Capacidades multimodales: el pipeline es `image-text-to-text`, pero no se detallan resoluciones de imagen soportadas ni benchmarks de vision en el extracto disponible.
- Tool calling: no confirmado explicitamente en la model card; si se requiere function calling en produccion, debe validarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rananeko999/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog oficial Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia (referencia): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
