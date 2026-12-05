# openeurollm/Prelude-Marianna-midtrain-SFT-Excellent-v0.2

## Resumen

Prelude-Marianna-midtrain-SFT-Excellent-v0.2 es un ajuste fino supervisado (SFT) del modelo base marianna13/prelude-9b-midtrain-v1, un transformer de tipo Qwen3 con 9.094.607.872 parámetros (aproximadamente 9B). Lo publica la organización openeurollm dentro del proyecto OpenEuroLLM, una iniciativa europea orientada a construir modelos de lenguaje abiertos. El modelo parte de una fase de midtraining con contexto extendido y se afina sobre el dataset Propella-Excellent-SFT durante dos épocas, con el objetivo de obtener un asistente conversacional capaz de alternar entre razonamiento explícito y respuesta directa.

La innovación principal es el condicionamiento por modo de pensamiento: la plantilla de chat, de estilo Qwen, incorpora instrucciones que activan o desactivan el razonamiento paso a paso mediante marcadores textuales de control. Durante el entrenamiento, la mitad de los ejemplos de razonamiento reciben la instrucción de pensar y la otra mitad no, mientras que los ejemplos de respuesta directa reciben la instrucción de no pensar. Esto permite al usuario elegir en inferencia si quiere una cadena de razonamiento o una respuesta inmediata.

El modelo es relevante para quienes siguen el ecosistema de modelos abiertos europeos y para desarrolladores que necesitan un modelo de 9B con ventana de contexto de 32.768 tokens, entrenado sobre 32 GPU H100 en MareNostrum 5, y con pesos en safetensors listos para transformers y text-generation-inference. Su licencia no está definida de forma independiente, lo que supone una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo Qwen3 (según tag del repositorio) |
| Parametros totales | 9.094.607.872 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (no se ha asignado una licencia específica al checkpoint; se remite a las licencias del modelo base y del dataset) |
| Formato de pesos | safetensors (repositorio de 18,2 GB) |
| Tokenizer | openeurollm/tokenizer-256k (revisión 94bae05cf351c4feb435d6a73c2aa8edfd88ae04) |
| Plantilla de chat | Plantilla estilo Qwen condicionada por modo de pensamiento, incluida en el checkpoint |
| Precisión de entrenamiento | BF16 con FlashAttention 3 y kernels Liger |
| Descargas | 116 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con unos 9B parámetros y una ventana de contexto de 32.768 tokens. Se construye sobre marianna13/prelude-9b-midtrain-v1 (revisión 67b439831cd1c68b430830bf19cb8c6bae95d54f), un modelo que ya había pasado por una fase de midtraining con extensión de contexto. Sobre esa base se aplica un ajuste fino supervisado de dos épocas sobre el dataset openeurollm/Propella-Excellent-SFT (revisión c4ee55804f256c5f8cc4a6ef3fdecbe4a4ea95e0), usando el tokenizer propio openeurollm/tokenizer-256k de 256.000 entradas.

El entrenamiento procesó 58.365.718.851 tokens de entrada y 54.730.454.404 tokens objetivo supervisados a lo largo de las dos épocas, con empaquetado de secuencias (packing) activado y pérdida calculada solo sobre turnos del asistente. Se usó AdamW con β₁=0,9, β₂=0,95 y ε=1e-8, sin weight decay, learning rate de 8e-5 con decaimiento lineal y un 3% de warmup, batch efectivo de 32 secuencias empaquetadas, clipping de gradiente de 1,0, gradient checkpointing no reentrante y DeepSpeed ZeRO-2 sobre 32 GPU NVIDIA H100 distribuidas en 8 nodos de MareNostrum 5. Las semillas de entrenamiento y de datos fueron 42, y las respuestas supervisadas parcialmente truncadas se descartaron.

La innovación técnica destacable es el condicionamiento por modo de pensamiento. La plantilla de chat incluye un argumento `enable_thinking` que controla el prefijo de generación y un argumento opcional `thinking_instruction` que acepta los valores "think", "no_think" o None. Durante la preparación de datos, los ejemplos de razonamiento recibieron la instrucción de pensar en el 50% de los casos (probabilidad 0,5) y ninguna instrucción en el resto, mientras que los ejemplos de respuesta directa recibieron siempre la instrucción de no pensar. El detalle de implementación está documentado en el PR #68 del repositorio OpenEuroLLM/post-training.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida en el checkpoint.
- Razonamiento explícito paso a paso activable o desactivable mediante el modo de pensamiento (`enable_thinking` y `thinking_instruction`).
- Respuesta directa sin cadena de razonamiento cuando se selecciona el modo sin pensamiento.
- Procesamiento de contextos largos de hasta 32.768 tokens, útil para documentos extensos o historiales de conversación amplios.
- Ajuste por instrucciones (instruction tuning) sobre un dataset SFT curado, orientado a seguir indicaciones del usuario.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo de pensamiento puede emplearse en flujos de razonamiento encadenado.
- Visión, audio u otras modalidades: no disponibles (modelo solo de texto).

## Casos de uso

- Asistentes conversacionales con control de razonamiento: el desarrollador puede activar el modo de pensamiento para consultas complejas y desactivarlo para preguntas simples, reduciendo latencia y coste de tokens en el segundo caso gracias al argumento `enable_thinking`.
- Análisis de documentos largos: con 32.768 tokens de contexto, el modelo puede resumir contratos, informes técnicos o hilos de correo extensos en una sola pasada sin fragmentación.
- Generación de respuestas en atención al cliente: la plantilla de chat y el ajuste SFT permiten gestionar conversaciones multi-turno con instrucciones de estilo y tono, usando el modo sin pensamiento para respuestas rápidas.
- Prototipado de pipelines de razonamiento: investigadores pueden comparar el rendimiento del modelo con y sin cadena de razonamiento sobre el mismo prompt, ya que el modo se controla por argumento sin cambiar de checkpoint.
- Evaluación de modelos abiertos europeos: útil como referencia en estudios comparativos sobre modelos entrenados en infraestructura europea (MareNostrum 5) y con tokenizer propio de 256.000 entradas.
- Fine-tuning posterior y experimentación académica: al publicarse los pesos en safetensors y documentarse el proceso de entrenamiento con revisiones fijas de dataset, tokenizer y modelo base, sirve como punto de partida reproducible para nuevos ajustes.
- Despliegue en entornos de investigación con TGI: los tags de endpoints compatibles y text-generation-inference facilitan su integración en infraestructuras de servicio estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica se recomiendan 24 GB o más para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB para pesos; en 4 bits, alrededor de 5-6 GB, aunque no se publican variantes GGUF oficiales en el repositorio.
- GPU recomendadas para servicio: NVIDIA H100 o A100 para throughput alto y contextos de 32.768 tokens; también válidas L40S o RTX 6000 Ada.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 para contextos cortos o con cuantización para contextos largos; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del repositorio) y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento original: 32 GPU H100 en 8 nodos de MareNostrum 5, con DeepSpeed ZeRO-2, FlashAttention 3 y BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prelude-Marianna-midtrain-SFT-Excellent-v0.2 | 9,09B | 32.768 | No disponible | Hugging Face (safetensors) |
| Qwen3 8B (referencia de familia) | ~8B | No disponible en esta información | No disponible en esta información | No disponible en esta información |
| Modelos de ~9B de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia no definida: el repositorio indica explícitamente que no se ha asignado una licencia específica al checkpoint y remite a las licencias del modelo base y del dataset; esto bloquea o condiciona el uso comercial hasta que se aclare.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otras lenguas sin evaluación previa.
- Riesgo de alucinación: como todo modelo generativo ajustado por SFT, puede producir afirmaciones incorrectas con apariencia de veracidad, especialmente en modo de respuesta directa sin razonamiento.
- Sin datos de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que el rendimiento real debe medirse en el caso de uso concreto.
- Contexto limitado a 32.768 tokens: entradas más largas requerirán truncado o fragmentación.
- Sin variantes cuantizadas oficiales: el repositorio solo contiene safetensors; el despliegue en hardware limitado exige conversión propia a GGUF u otros formatos.
- Modelo derivado en fase de investigación: con 116 descargas y 0 likes, la validación comunitaria es escasa; conviene tratarlo como checkpoint experimental.
- El modo de pensamiento depende de marcadores textuales de control en la plantilla de chat; usar una plantilla distinta a la incluida puede degradar el comportamiento.
- No se documentan capacidades de tool calling ni de agentes; asumir su disponibilidad sin pruebas es arriesgado en producción.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/Prelude-Marianna-midtrain-SFT-Excellent-v0.2
- Modelo base: https://huggingface.co/marianna13/prelude-9b-midtrain-v1/tree/67b439831cd1c68b430830bf19cb8c6bae95d54f
- Dataset de entrenamiento: https://huggingface.co/datasets/openeurollm/Propella-Excellent-SFT/tree/c4ee55804f256c5f8cc4a6ef3fdecbe4a4ea95e0
- Tokenizer: https://huggingface.co/openeurollm/tokenizer-256k/tree/94bae05cf351c4feb435d6a73c2aa8edfd88ae04
- Repositorio de entrenamiento: https://github.com/OpenEuroLLM/post-training
- Pull request de implementación: https://github.com/OpenEuroLLM/post-training/pull/68
- Discusión de experimento y evaluación: https://github.com/OpenEuroLLM/Taskboard/issues/442
