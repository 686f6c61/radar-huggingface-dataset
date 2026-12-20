# tsjsy/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba) y publicado en el Hub bajo el identificador tsjsy/Qwen3.5-9B, con pesos derivados del modelo base Qwen/Qwen3.5-9B-Base. Se trata de un modelo de lenguaje causal con codificador de visión, de aproximadamente 9.653 millones de parámetros, que combina una arquitectura híbrida de Gated DeltaNet (atención lineal) y Gated Attention con una red feed-forward de tipo Mixture-of-Experts dispersa.

El modelo destaca por su contexto nativo de 262.144 tokens, extensible hasta 1.010.000 tokens, y por una cobertura lingüística ampliada a 201 idiomas y dialectos. Su entrenamiento incluye fusión temprana de tokens multimodales, lo que le permite alcanzar paridad con Qwen3 en tareas de razonamiento, código, agentes y comprensión visual, superando a los modelos Qwen3-VL en varios benchmarks.

Es relevante ahora porque representa la generación Qwen3.5 con arquitectura eficiente de alto rendimiento y bajo coste de inferencia, licencia Apache 2.0 y compatibilidad con Transformers, vLLM, SGLang y KTransformers, lo que facilita su despliegue en producción tanto en entornos de investigación como empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention con FFN MoE dispersa |
| Parametros totales | 9.653.104.368 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout híbrido de 8 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, cada una con su correspondiente FFN. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention emplea 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. La dimensión oculta es 4096, con 32 capas, dimensión intermedia de 12288 y embeddings de 248.320 tokens (padded). Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento abarca pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, lo que permite eficiencia cercana al 100% en entrenamiento multimodal respecto al entrenamiento solo de texto. El ajuste por refuerzo (RL) se escala en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, y se emplean frameworks asíncronos de RL para orquestación de entornos a gran escala. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Comprensión visual y respuesta a partir de imágenes.
- Razonamiento, código, matemáticas y agentes con paridad respecto a Qwen3.
- Soporte de tool calling y function calling (implícito en su orientación a agentes).
- Razonamiento multi-paso y uso en entornos de agentes.
- Capacidades multilingües en 201 idiomas y dialectos.
- Contexto largo de hasta 262.144 tokens nativos, extensible a 1.010.000.
- Modo de pensamiento (thinking) según la línea Qwen3.5, con etiquetas think en la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens, manteniendo coherencia en hilos extensos y multilingües.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generación, revisión y corrección de código con razonamiento multi-paso.
- Análisis de documentos e imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Agentes autónomos y orquestación: su entrenamiento con RL a escala de millones de agentes lo hace adecuado para flujos multi-paso con llamadas a herramientas y entornos complejos.
- Asistentes de investigación multilingües: la cobertura de 201 idiomas y dialectos facilita despliegues globales con matices culturales y regionales.
- Procesamiento de contexto extenso: resumen y análisis de libros, expedientes o repositorios completos gracias a la extensión hasta 1.010.000 tokens.
- Sistemas de búsqueda y RAG multimodal: combinación de recuperación de texto e imágenes con razonamiento sobre las fuentes recuperadas.

## Benchmarks y rendimiento

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible | no disponible |

Los datos disponibles en la información proporcionada solo cubren MMLU-Pro y MMLU-Redux; el resto de resultados de la figura de benchmarks no están transcritos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~9,65B parámetros, en FP16 rondaría ~19,3 GB (tamaño del repo), y en cuantizaciones de 8 bits o 4 bits se reduciría aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: no disponible en la información; por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en cuantización, y en A100/H100 para FP16 con contexto largo.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) con cuantización; no confirmado en la información.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (citados en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | ~9B | 262.144 (ext. 1.010.000) | 82.5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | 79.1 | no disponible | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B) | no disponible | 80.9 | no disponible | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking | 80B (A3B) | no disponible | 82.7 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74.8 | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 80.8 | no disponible | no disponible |

Qwen3.5-9B iguala o supera en MMLU-Pro a modelos de mayor tamaño como Qwen3-30BA3B-Thinking-2507 (82.5 frente a 80.9) y GPT-OSS-120B (82.5 frente a 80.8), quedando solo por detrás de Qwen3-Next-80B-A3B-Thinking (82.7).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como modelo generativo de lenguaje, es susceptible de alucinación, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: aunque soporta 201 idiomas, no se detalla el rendimiento por idioma ni posibles degradaciones en idiomas de bajos recursos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia del modelo base (Qwen/Qwen3.5-9B) para condiciones adicionales.
- Caveats para producción: el repositorio tsjsy/Qwen3.5-9B tiene 0 descargas y 0 likes, lo que sugiere que es una réplica o espejo de terceros del modelo oficial Qwen/Qwen3.5-9B; para producción se recomienda verificar la procedencia y usar el repositorio oficial.
- No se especifican tipos de cuantización oficiales ni requisitos de hardware validados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tsjsy/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia (modelo base): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
