# Samuel667/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde al repositorio publicado por el usuario Samuel667, que redistribuye los pesos del modelo post-entrenado Qwen3.5-4B en formato Hugging Face Transformers. El modelo parte del checkpoint base Qwen/Qwen3.5-4B-Base y se presenta como un modelo causal de lenguaje con codificador de visión, orientado a tareas de razonamiento, código, agentes y comprensión visual.

La relevancia del modelo radica en su arquitectura híbrida eficiente: combina capas de Gated DeltaNet (atención lineal) con capas de Gated Attention clásica y una red feed-forward de tipo Mixture-of-Experts dispersa, lo que permite una inferencia de alto rendimiento con baja latencia. Con 4.659.865.088 parámetros totales y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, se posiciona como una opción compacta para despliegues con requisitos de contexto largo.

El modelo declara soporte para 201 idiomas y dialectos, y está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. Su pipeline declarado es image-text-to-text, por lo que integra capacidades de visión junto con generación de texto, razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrida Gated DeltaNet + Gated Attention + FFN (MoE dispersa) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. La dimensión oculta es 2560, la dimensión intermedia de la FFN es 9216 y el embedding de tokens es 248320 (con padding), atado a la salida LM. El modelo incorpora un módulo MTP (multi-token prediction) entrenado con múltiples pasos.

Según la model card, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. Se menciona escalado de RL en entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multilingüe en 201 idiomas y dialectos.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, con vision encoder).
- Razonamiento, código y matemáticas, con paridad declarada frente a Qwen3 y mejora frente a Qwen3-VL.
- Soporte de tool calling / function calling (integraciones compatibles con vLLM, SGLang, KTransformers).
- Capacidades de agente y razonamiento multi-paso, con entrenamiento RL en entornos multi-agente.
- Modo de pensamiento (thinking mode) mediante etiquetas think, según la model card.
- Multi-token prediction (MTP) para decodificación más eficiente.
- Contexto largo nativo de 262.144 tokens, extensible hasta 1.010.000.

## Casos de uso

- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, adecuada para tickets largos y bases de conocimiento incrustadas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas y documentos escaneados junto con el texto asociado.
- Agentes autónomos multi-paso: su entrenamiento con RL en entornos multi-agente y el soporte de function calling lo hacen apto para orquestación de tareas con herramientas externas.
- Asistente de investigación multilingüe: cobertura de 201 idiomas para resumen, traducción y respuesta a preguntas sobre corpus extensos.
- Procesamiento de contexto largo: análisis de contratos, expedientes o logs de gran tamaño sin truncamiento, aprovechando la extensión hasta 1.010.000 tokens.
- Despliegue en infraestructura modesta: con 4B parámetros, puede servirse en GPUs de consumo con cuantización, para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card (categoría Knowledge & STEM):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | 91.4 | no disponible |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.659.865.088 parámetros, en fp16 requeriría aproximadamente 9,3 GB; en cuantización de 8 bits, en torno a 4,7 GB; en 4 bits, alrededor de 2,4 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la model card. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en fp16 y en GPUs de gama media con cuantización.
- Compatibilidad con consumer GPU: probable en RTX 4090 y superiores; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers (según la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | 4,66B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | no disponible | no disponible | 82,5 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | no disponible | no disponible | 74,8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | no disponible | no disponible | 80,9 | no disponible | no disponible |

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información proporcionada; al ser un modelo multilingüe de 201 idiomas, es previsible un rendimiento desigual entre idiomas de bajos recursos.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan tasas de alucinación medidas.
- La model card no especifica la composición del dataset ni los datos de RLHF/DPO, lo que limita la evaluación de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia del modelo base original.
- Este repositorio es una redistribución por parte de Samuel667 (0 descargas, 0 likes); no es el repositorio oficial de Qwen, por lo que conviene verificar la integridad de los pesos frente al original.
- No se han publicado resultados de benchmarks para HumanEval, GSM8K ni tareas de visión en la información disponible.
- El contexto extensible hasta 1.010.000 tokens puede degradar la calidad si no se gestiona adecuadamente; no hay datos sobre el rendimiento en esa longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Samuel667/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
