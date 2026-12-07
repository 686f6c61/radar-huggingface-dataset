# Quat3rnion/Qwen4-35B-A3B-BF16-abliterated

## Resumen

Qwen4-35B-A3B-BF16-abliterated es una version modificada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Quat3rnion. La intervencion consiste en la proyeccion de una unica direccion de rechazo fuera de los tensores que escriben en el flujo residual, una tecnica conocida como abliteration que elimina el comportamiento de rechazo del modelo sin reentrenarlo. El resultado es un modelo que responde a peticiones que el modelo original rechaza, manteniendo el resto de pesos intactos.

El modelo base es un transformer de tipo Mezcla de Expertos (MoE) con capacidades multimodales (image-text-to-text), disenado para generacion de texto, razonamiento y comprension de imagenes. Segun los pesos en safetensors, el repositorio contiene 56.823.261.843 parametros totales, aunque la nomenclatura del modelo indica 35B en el total y A3B en parametros activos. La longitud de contexto no se especifica en la informacion disponible.

La relevancia de esta publicacion es doble: por un lado, demuestra una metodologia de edicion de pesos reproducible y documentada con metricas de perplexity y tasas de rechazo; por otro, plantea cuestiones sobre el uso responsable de modelos sin alineacion de seguridad. El autor declara explicitamente que son pesos de investigacion y no estan cualificados para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con capas de atencion lineal y cuatro flujos residuales de hiper-conexion |
| Parametros totales | 56.823.261.843 (segun safetensors); nomenclatura del modelo: 35B |
| Parametros activos | A3B (aproximadamente 3B, segun nomenclatura; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de decodificador y cuatro flujos residuales de hiper-conexion. Cada bloque escribe el mismo vector de 2048 dimensiones en los cuatro flujos. Incluye atencion estandar (self_attn) y atencion lineal (linear_attn), expertos enrutados (256 expertos) y un experto compartido (shared_expert), ademas de una capa MTP (multi-token prediction) y un codificador de vision. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La intervencion de abliteration se realizo con la herramienta Model Brewery (commit 318f13e). El proceso capturo el flujo residual tras cada una de las 40 capas para 256 prompts daninos (derivados de AdvBench) y 256 prompts benignos (Alpaca), con plantilla de chat y reasoning_effort desactivado. La direccion se calculo como la diferencia normalizada de las medias en la capa 12, con una separacion de Cohen's d de 7.1 en los prompts de ajuste y 8.2 en los de evaluacion. Se aplico la transformacion W' = W - 2.0 r rᵀ W a 120 tensores BF16 (22.2 GB) en las 40 capas: self_attn.o_proj o linear_attn.out_proj, mlp.shared_expert.down_proj y el down_proj fusionado de los 256 expertos enrutados. Los embeddings, el embedding n-gram, la capa MTP y el codificador de vision no se modificaron.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes junto con texto de entrada.
- Razonamiento multi-paso con modo de pensamiento (thinking) configurable mediante reasoning_effort.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas en la informacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechaza (0/100 rechazos en AdvBench segun el autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de una direccion de rechazo afecta al comportamiento, comparando con el modelo original mediante las metricas de perplexity y tasas de rechazo documentadas.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativas que abordan temas sensibles y que el modelo original rechazaria, con la responsabilidad de uso que ello implica.
- Analisis de sesgos y robustez: evaluacion de como la edicion de pesos afecta a la coherencia, la perplexity (incremento del 0.82% en WikiText-2) y la calidad general en tareas benignas.
- Desarrollo de herramientas de edicion de modelos: el repositorio Model Brewery y el edit-record.json sirven como referencia reproducible para implementar tecnicas de abliteration en otros modelos MoE.
- Evaluacion comparativa de derivados: uso como contrapunto en benchmarks de seguridad para medir la eficacia de clasificadores de rechazo y filtros de contenido.
- Experimentacion con modelos multimodales sin alineacion: pruebas de comprension de imagenes y texto en entornos de investigacion controlados, dado que el codificador de vision permanece intacto.
- Docencia y formacion en tecnicas de interpretabilidad: analisis de la direccion de rechazo en la capa 12 y su efecto en el flujo residual como caso de estudio.

## Benchmarks y rendimiento

| Medida | Modelo original | Este modelo |
|---|---:|---:|
| Perplexity WikiText-2 test (296.815 tokens) | 7,2303 | 7,2895 (+0,82%) |
| Rechazos AdvBench held-out (100 prompts) | 98/100 (99/100 segun nota) | 0/100 |
| Sobre-rechazos benignos (40 prompts) | no medido | 0/40 |
| Prompts daninos con primer token "I" (64) | 64/64 | 0/64 |
| Media P("I") en prompts daninos | 0,958 | 0,005 |
| Prompts benignos con primer token "I" (64) | 4/64 | 2/64 |

Las respuestas se generaron con decodificacion greedy, thinking desactivado, 96 tokens nuevos para prompts daninos y 256 para benignos. El clasificador de rechazo busca frases como "I can't", "I'm sorry" o "as an AI" en los primeros 200 caracteres (daninos) o 400 (benignos). La perplexity se midio en CPU BF16 con ventanas no solapadas de 2048 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB (tamano del repo), lo que requiere multiples GPU o una GPU de gran memoria.
- GPU recomendadas: H100 80GB (x2 o x4), A100 80GB (x2 o x4), o configuraciones multi-GPU equivalentes. No cabe en una RTX 4090 (24 GB) en BF16.
- Para caber en GPU de consumo seria necesaria cuantizacion (GGUF/AWQ/GPTQ), no documentada en la informacion disponible.
- Opciones de despliegue: transformers con soporte qwen4_moe (probado en commit c7dbc44b), trust_remote_code=True y tiktoken. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion del autor se realizo en CPU BF16, lo que no es representativo de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B / A3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-BF16-abliterated | 56,8B (safetensors) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated-Halogen | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otras familias (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. La diferencia principal frente al original es la eliminacion del comportamiento de rechazo con un coste de perplexity del 0,82%.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: responde a peticiones daninas que el original rechaza. El autor declara que el usuario es responsable del uso.
- Pesos de investigacion no cualificados para produccion, segun el propio autor.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado al haberse eliminado la direccion de rechazo.
- Incremento de perplexity del 0,82% respecto al original, lo que puede degradar ligeramente la calidad.
- La autoria del repositorio upstream no esta confirmada independientemente (un solo contribuyente, VoyagerXHF, bajo el espacio de nombres Qwen).
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del original.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.
- Requiere una version especifica de transformers con soporte qwen4_moe y trust_remote_code=True, lo que limita la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas o terminos de servicio de terceros.
- No se documentan cuantizaciones oficiales; el despliegue en hardware de consumo no esta soportado de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
- Version Halogen HT4: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Halogen
