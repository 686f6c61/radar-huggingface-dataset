# sci4ai/Qwen3.5-4B-Dxtile-Ablit

## Resumen

Qwen3.5-4B-Dxtile-Ablit es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario sci4ai en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuerta y una red de avance (FFN) de tipo MoE disperso, según la model card heredada del modelo base Qwen3.5-4B. El repositorio contiene pesos en formato safetensors compatibles con transformers y con motores de inferencia como vLLM, SGLang y KTransformers.

El modelo base Qwen3.5-4B, desarrollado por el equipo Qwen (Alibaba), integra un codificador de visión con fusión temprana de tokens multimodales, un contexto nativo de 262.144 tokens extensible hasta 1.010.000, y soporte declarado para 201 idiomas y dialectos. El ajuste Dxtile-Ablit de sci4ai no aporta documentación propia sobre el proceso de entrenamiento, los datos utilizados ni los objetivos del ajuste, por lo que las capacidades descritas corresponden al modelo base.

La relevancia de este modelo radica en su tamaño compacto (4B parámetros) combinado con una ventana de contexto muy extensa y capacidades multimodales, lo que lo hace adecuado para despliegues en hardware consumer y para tareas de agentes con contexto largo. Sin embargo, al tratarse de un fine-tune sin métricas publicadas ni documentación del ajuste, su evaluación en producción requiere validación empírica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida: Gated DeltaNet (atención lineal) + Gated Attention + FFN (MoE disperso según model card del base) |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF/AWQ/GPTQ no documentada en el repo) |
| Idiomas soportados | no disponible en el repo del fine-tune; el modelo base declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-4B se describe en la model card como un modelo de lenguaje causal con codificador de visión. El layout oculto es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con dimensión oculta de 2560, 32 capas, embedding de tokens de 248.320 (con padding) y salida LM atada al embedding. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. La FFN tiene dimensión intermedia de 9216. El modelo se entrenó con MTP (multi-token prediction) multi-paso.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales y RL escalado en entornos de agentes. La model card menciona eficiencia de entrenamiento multimodal cercana al 100 % respecto a texto solo y frameworks de RL asíncronos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el ajuste Dxtile-Ablit aplicó RLHF, DPO u otra técnica. El ajuste de sci4ai no documenta su proceso de entrenamiento.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Razonamiento matemático y de conocimiento STEM (según benchmarks del modelo base).
- Generación de código y tareas de agentes, según la model card del base.
- Soporte de contexto largo: 262.144 tokens nativos, extensible a 1.010.000.
- Capacidades multilingües declaradas en el modelo base (201 idiomas y dialectos).
- Compatibilidad con tool calling y function calling: no documentado explícitamente en el repo del fine-tune.
- Modo de razonamiento con etiquetas think: no documentado en el repo del fine-tune.
- Capacidades de visión: sí, por el pipeline image-text-to-text y el codificador de visión del base.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana nativa, lo que permite mantener el historial completo de un cliente sin truncar.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, facturas o capturas de pantalla junto con texto largo, útil en flujos de extracción de datos.
- Generación de código en pipelines de CI/CD: el modelo base declara capacidades de código y agentes; puede integrarse vía vLLM o SGLang para sugerencias y revisión automatizada, aunque el fine-tune requiere validación previa.
- Asistentes de investigación con contexto largo: la ventana extensible a 1.010.000 tokens permite resumir y responder preguntas sobre corpus extensos en una sola pasada.
- Despliegue en hardware consumer: con 4B parámetros y cuantización adecuada, puede ejecutarse en GPUs de consumo para prototipos y demos locales.
- Procesamiento multimodal en edge: el tamaño compacto y la arquitectura híbrida de atención lineal reducen el coste de inferencia en contextos largos, adecuado para despliegues con recursos limitados.
- Traducción y atención multilingüe: el modelo base declara 201 idiomas, útil para aplicaciones de soporte global, aunque el fine-tune no documenta el impacto en idiomas.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base Qwen3.5-4B según la model card. No hay benchmarks publicados para el fine-tune Dxtile-Ablit.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible | no disponible |

La model card del base incluye más resultados en una imagen (qwen3.5_small_size_score.png) no transcrita en el texto disponible. No se han publicado resultados de benchmarks del fine-tune Dxtile-Ablit en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del repo. Como referencia orientativa para un modelo de 4B parámetros en safetensors (9,3 GB en el repo), la inferencia en fp16 requeriría aproximadamente 9-10 GB de VRAM; en cuantización de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: no documentadas en el repo. Por tamaño, cabría en GPUs consumer como RTX 4090 (24 GB) en fp16 y en GPUs de gama media con cuantización.
- Compatibilidad con consumer GPU: previsiblemente sí en RTX 4090 y GPUs con 8-12 GB en cuantización; no confirmado por el autor.
- Opciones de despliegue: la model card del base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. No se documenta soporte GGUF, Ollama ni llama.cpp en el repo del fine-tune.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Dxtile-Ablit (este) | 4,66B | 262.144 (ext. 1.010.000) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | apache-2.0 | Hugging Face (modelo oficial) |
| Qwen3.5-9B | 9B | no disponible en el extracto | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible |

El fine-tune comparte arquitectura, contexto y licencia con el modelo base Qwen3.5-4B; la diferencia principal es el ajuste de sci4ai, sin documentación ni métricas. Frente a Qwen3.5-9B, el modelo de 4B tiene menor tamaño y menor puntuación en MMLU-Pro (79,1 frente a 82,5), pero menor coste de inferencia. No se dispone de datos de benchmarks del fine-tune para comparar su rendimiento real frente al base.

## Limitaciones y advertencias

- El fine-tune no documenta su proceso de entrenamiento, datos ni objetivos, por lo que su comportamiento puede diferir del modelo base de forma no caracterizada.
- No hay benchmarks publicados del fine-tune; el rendimiento en producción debe validarse empíricamente.
- Riesgo de alucinación: no cuantificado en el repo; aplicable como en cualquier LLM.
- Sesgos conocidos: no documentados en el repo del fine-tune; el modelo base declara cobertura de 201 idiomas, pero no se detallan sesgos.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y avisos; verificar el enlace de licencia del base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- Soporte de cuantización GGUF/AWQ/GPTQ no documentado; el despliegue en herramientas como Ollama o llama.cpp no está confirmado.
- El pipeline declarado es image-text-to-text; no se detalla el codificador de visión ni los formatos de imagen soportados en el repo del fine-tune.
- La fecha de creación del repo (2026-12-25) y la ausencia de documentación propia sugieren un artefacto experimental sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sci4ai/Qwen3.5-4B-Dxtile-Ablit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
