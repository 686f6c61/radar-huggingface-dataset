# pamohlyakov-work/bench-qwen35-4b-fork

## Resumen

`pamohlyakov-work/bench-qwen35-4b-fork` es un fork de benchmarking del modelo multimodal Qwen3.5-4B, desarrollado por el usuario pamohlyakov-work a partir de los pesos base de Qwen/Qwen3.5-4B-Base. Se trata de un modelo causal de lenguaje con codificador de visión, orientado a tareas image-text-to-text, que hereda la arquitectura híbrida de Qwen3.5 y su entrenamiento multimodal de fusión temprana. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto de evaluación interna más que un modelo listo para producción.

El modelo base Qwen3.5-4B integra una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con Gated Attention clásica, organizada en 32 capas con un layout de 8 bloques de 3 capas DeltaNet más 1 capa de atención gated. Cuenta con 4.659.865.088 parámetros totales según los safetensors, una dimensión oculta de 2560 y un contexto nativo de 262.144 tokens, extensible hasta 1.010.000. La licencia es Apache 2.0.

La relevancia de este fork radica en que permite reproducir y auditar los resultados del Qwen3.5-4B en un entorno controlado, con compatibilidad declarada con transformers, vLLM, SGLang y KTransformers. Al ser un fork de benchmark, no debe confundirse con el modelo oficial: no hay garantías de que los pesos hayan sido modificados respecto al original ni de que el autor haya publicado metodología de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet + Gated Attention, 32 capas |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se declara MoE en la model card del fork; la model card heredada menciona "sparse Mixture-of-Experts" de forma genérica para la familia) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos según la model card heredada; lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos tipos de capas intercaladas: Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). El layout es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con FFN de dimensión intermedia 9216. La dimensión oculta es 2560 y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida LM. Incluye entrenamiento con multi-token prediction (MTP) en varios pasos.

El modelo base fue preentrenado y postentrenado con fusión temprana de tokens multimodales, lo que según la model card heredada logra paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, superando a Qwen3-VL. El postentrenamiento incluye RL escalado en entornos multiagente y un marco de RL asíncrono. No se dispone de datos concretos sobre número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO en la información proporcionada. El fork en sí no documenta ningún proceso de entrenamiento adicional: se limita a alojar pesos y configuración.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con codificador de visión integrado.
- Comprensión de imágenes y respuesta a preguntas visuales, heredada del entrenamiento de fusión temprana del base.
- Razonamiento, código y matemáticas: la model card heredada reporta resultados en MMLU-Pro y MMLU-Redux comparables a modelos de mayor tamaño.
- Soporte multilingüe amplio (201 idiomas y dialectos según la model card heredada).
- Compatibilidad declarada con tool calling y function calling a través de los stacks de despliegue (vLLM, SGLang, KTransformers), aunque la model card del fork no detalla el formato.
- Capacidad de agentes y razonamiento multi-paso, según las notas de RL escalado del modelo base.
- Modo thinking: la model card heredada menciona variantes Thinking en la familia; no se confirma para este fork concreto.
- Contexto largo de hasta 262.144 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno.

## Casos de uso

- Evaluación comparativa de modelos multimodales: el fork sirve como artefacto reproducible para medir el rendimiento del Qwen3.5-4B frente a otros modelos en pipelines de benchmark internos, gracias a que los pesos están en safetensors y son compatibles con transformers.
- Análisis de documentos con imágenes: con 262.144 tokens de contexto, se puede procesar un informe escaneado completo junto con su texto y hacer preguntas cruzadas sobre tablas, gráficos y prosa.
- Asistencia en atención al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de producto y mantener conversaciones multi-turno con contexto largo, adecuado para tickets que incluyen imágenes.
- Generación de código asistida por diagramas: al ser image-text-to-text, puede recibir un diagrama de arquitectura o un wireframe y generar esqueletos de código o documentación técnica.
- Prototipado de agentes multimodales: su compatibilidad con vLLM y SGLang permite desplegarlo como backend de agentes que alternan razonamiento textual y percepción visual en entornos de investigación.
- Extracción de información estructurada de imágenes: facturas, formularios o capturas de pantalla convertidas a JSON mediante prompting, aprovechando la ventana de contexto para lotes grandes.
- Investigación en eficiencia de inferencia: la arquitectura híbrida DeltaNet + atención gated permite estudiar el equilibrio entre latencia y calidad en GPUs de gama media, con el fork como base controlada.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card heredada del Qwen3.5-4B y comparan con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B. No hay benchmarks específicos del fork.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,4 | no disponible en el extracto |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks para este fork.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 16 GB.
- En cuantización de 8 bits: en torno a 5 GB de pesos; en 4 bits, unos 2,5-3 GB, aunque no se confirman formatos GGUF en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens y despliegue con vLLM/SGLang; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 y contexto recortado, o en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (declarados en la model card heredada); llama.cpp y Ollama no están confirmados para este fork.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base del fork) | 4,66 B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | no disponible | no disponible | 82,5 | Apache 2.0 (presumible) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30 B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | 74,8 | no disponible | no disponible |

El fork se posiciona como una alternativa de 4,66 B con contexto muy largo y capacidades multimodales, compitiendo por eficiencia más que por precisión bruta frente a modelos de 20-30 B.

## Limitaciones y advertencias

- Es un fork de benchmark sin documentación de metodología, sin descargas ni validación comunitaria; no debe tratarse como el modelo oficial Qwen3.5-4B.
- No se confirma que los pesos hayan sido modificados respecto al base; el valor del fork es reproducibilidad, no una mejora declarada.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas visuales con imágenes de baja calidad o dominios especializados.
- Sesgos conocidos: no documentados en la información disponible; la cobertura de 201 idiomas no garantiza calidad uniforme.
- La licencia Apache 2.0 permite uso comercial, pero el autor del fork no ofrece garantías ni soporte; para producción conviene partir del modelo oficial Qwen/Qwen3.5-4B.
- La model card heredada menciona "sparse Mixture-of-Experts" de forma genérica para la familia, pero la arquitectura declarada del 4B es híbrida DeltaNet + atención gated sin confirmación de MoE; verificar antes de asumir parámetros activos reducidos.
- El contexto extensible a 1.010.000 tokens requiere técnicas adicionales y no está garantizado en todos los stacks de despliegue.

## Enlaces

- Hugging Face del fork: https://huggingface.co/pamohlyakov-work/bench-qwen35-4b-fork
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo oficial postentrenado: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
