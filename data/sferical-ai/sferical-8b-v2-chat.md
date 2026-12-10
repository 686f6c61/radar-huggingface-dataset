# sferical-ai/sferical-8B-v2-chat

## Resumen

sferical-8B-v2-chat es un modelo de lenguaje de 7.390.629.888 parámetros (7,39B) desarrollado por sferical-ai, un proyecto que entrena modelos desde cero con fines educativos. Se trata del fine-tune conversacional (SFT) del modelo base sferical-8B-v2, entrenado sobre conversaciones sintéticas ancladas en FineWeb-Edu. El modelo emplea una arquitectura transformer decoder-only de estilo Llama con 32 capas, anchura de 4.096 y atención con grouped-query attention (32 cabezas de consulta, 8 de clave/valor).

El modelo ha sido preentrenado con 1,2 billones de tokens procedentes de 15 fuentes preparadas, en 158.500 pasos sobre 44 GPU NVIDIA GB300 durante 271 horas. La ventana de contexto es de 4.096 tokens y el vocabulario de 100.352 entradas, basado en tiktoken cl100k_base más cuatro tokens de chat. Los pesos se distribuyen en bfloat16 bajo licencia CC BY-SA 4.0.

Su relevancia radica en ser un ejemplo de entrenamiento from scratch completamente documentado, con una mezcla de datos detallada (FineWeb-Edu, DCLM, Nemotron-CC, StarCoderData, FineMath, entre otras) y una fase de annealing con datos instructivos. Es un modelo orientado a investigación y experimentación más que a producción, dado su limitado contexto y su naturaleza educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 7.390.629.888 (7,39B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16, libreria pytorch) |
| Capas / anchura | 32 / 4.096 |
| Cabezas de atencion | 32 query, 8 key/value (GQA) |
| Anchura feed-forward | 14.336 (SwiGLU) |
| Vocabulario | 100.352 (tiktoken cl100k_base + 4 tokens de chat) |
| Embeddings | Atados (tied) |
| Precision en el repo | bfloat16 |
| Entrenamiento | 1,2T tokens, 158.500 pasos, 44 GPU GB300, 271 horas |
| Tamano del repo | 14,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de estilo Llama: 32 capas, anchura de 4.096, feed-forward de 14.336 con activación SwiGLU, grouped-query attention con 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El vocabulario de 100.352 tokens combina tiktoken cl100k_base con cuatro tokens de chat adicionales.

El preentrenamiento cubre 1,2 billones de tokens en dos fases. La fase principal abarca el 90% de los pasos (1,08T tokens) y se nutre principalmente de FineWeb-Edu (35%), DCLM-baseline (25,5%), Nemotron-CC v2 High-Quality (15%) y StarCoderData (10%), entre otras fuentes. La fase de annealing, el 10% final (120B tokens) con decaimiento de learning rate, incorpora datos de estilo instructivo, soluciones matemáticas y código educativo: FineWeb-Edu score >= 4 (25%), DCLM (10%), Nemotron-CC Diverse-QA (10%), Stack-Edu (10%), FineMath 4+ (10%), FLAN (10%), Cosmopedia v2 (10%), OpenCoder (5%), OpenMathInstruct-2 (5%) y MegaMath (3%). El fine-tune conversacional se realizó sobre conversaciones sintéticas ancladas en FineWeb-Edu. El autor advierte que no se ha comprobado el solapamiento con los conjuntos de test de benchmarks, por lo que los resultados deben interpretarse con cautela.

## Capacidades

- Generación de texto en inglés con foco en contenido educativo y conversacional.
- Razonamiento y matemáticas: la mezcla de annealing incluye FineMath, MegaMath y OpenMathInstruct-2, con problemas matemáticos y soluciones trabajadas.
- Generación de código: entrenado con StarCoderData (17 lenguajes: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, Ruby, Shell, SQL, HTML, CSS, Markdown y Jupyter) y Stack-Edu.
- Conversación multi-turno mediante cuatro tokens de chat dedicados y fine-tune SFT.
- Capacidad instructiva básica gracias a FLAN y Nemotron-CC Diverse-QA en la fase de annealing.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Experimentación educativa e investigación: el modelo sirve como referencia reproducible de entrenamiento from scratch con mezcla de datos documentada, útil para estudiar el efecto de cada fuente en el rendimiento final.
- Generación de contenido educativo en inglés: dado su entrenamiento sobre FineWeb-Edu y Cosmopedia v2, es adecuado para redactar explicaciones, resúmenes y material didáctico de temática general.
- Asistencia en tareas de código: con StarCoderData y Stack-Edu en la mezcla, puede completar y explicar fragmentos en los 17 lenguajes cubiertos, útil en entornos de aprendizaje.
- Resolución de problemas matemáticos de nivel educativo: la inclusión de FineMath 4+, MegaMath y OpenMathInstruct-2 permite abordar problemas de word problems y ejercicios con solución paso a paso.
- Chat conversacional de dominio general en inglés: el fine-tune SFT sobre conversaciones sintéticas permite mantener diálogos multi-turno dentro de la ventana de 4.096 tokens.
- Base para fine-tuning posterior: al ser un modelo pequeño (7,39B) y con pesos abiertos en bfloat16, sirve como punto de partida para ajustes específicos de dominio en investigación.
- Evaluación comparativa de metodologías de entrenamiento: útil para contrastar decisiones de mezcla de datos, annealing y tokenización frente a otros modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,8 GB solo para pesos, más overhead de KV cache y activaciones (del orden de 16-18 GB en total para contexto completo de 4.096 tokens).
- VRAM estimada en cuantización de 8 bits: en torno a 7,5-8 GB; en 4 bits: en torno a 4-5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 16-24 GB (RTX 4090, RTX 4080, RTX 3090) para bfloat16; GPUs con 8 GB o menos solo con cuantización agresiva.
- Cabe en GPU consumer: sí, en RTX 4090/3090 a bfloat16 con contexto reducido, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: Al ser un modelo estilo Llama con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama y transformers. No se han publicado configuraciones oficiales de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| sferical-8B-v2-chat | 7,39B | 4.096 | CC BY-SA 4.0 | Ingles | Entrenado from scratch, orientado a educación |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Multilingue | Referencia de la categoria, ampliamente desplegado |
| Mistral 7B Instruct | 7,3B | 32K | Apache 2.0 | Ingles/multilingue | Contexto mayor y licencia permisiva |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 (mayoria de variantes) | Multilingue | Mayor contexto y soporte de tool calling |

No se dispone de datos de rendimiento comparativo del modelo sferical-8B-v2-chat frente a estas alternativas, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés; no soporta castellano ni otros idiomas de forma fiable.
- Ventana de contexto de solo 4.096 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Riesgo de alucinación elevado: es un modelo pequeño entrenado con fines educativos, sin RLHF ni DPO documentados, y el fine-tune SFT se basa en conversaciones sintéticas.
- El autor advierte que no se ha comprobado el solapamiento entre los datos de annealing y los conjuntos de test de benchmarks (GSM8K, MMLU), por lo que cualquier resultado debe tratarse con cautela.
- Licencia CC BY-SA 4.0: impone obligaciones de ShareAlike sobre las obras derivadas; las implicaciones legales para pesos de modelos están jurídicamente sin resolver, según el propio autor.
- Posibles obligaciones heredadas de licencias de datos: Nemotron-CC v2 señala que los modelos entrenados con él pueden quedar sujetos a acuerdos de licencia de Qwen y DeepSeek; OpenMathInstruct-2 se generó con Llama 3.1 405B Instruct (Llama 3.1 Community License).
- Sin soporte documentado de tool calling, function calling ni razonamiento agéntico multi-paso.
- Sin datos públicos de benchmarks, por lo que su calidad real frente a alternativas establecidas no está verificada.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de usuarios y validación comunitaria inexistentes.
- No apto para producción crítica sin evaluación previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-8B-v2-chat
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Proyecto DCLM: https://datacomp.ai/dclm
- Nemotron-CC v2: https://huggingface.co/datasets/nvidia/Nemotron-CC-v2
- StarCoderData: https://huggingface.co/datasets/bigcode/starcoderdata
- The Stack: https://huggingface.co/datasets/bigcode/the-stack
- Stack-Edu (Common Pile): https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
- OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- MegaMath: https://huggingface.co/datasets/LLM360/MegaMath
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dolmino-mix-1124 (FLAN): https://huggingface.co/datasets/allenai/dolmino-mix-1124
- Cosmopedia v2 (SmolLM-Corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- English Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
