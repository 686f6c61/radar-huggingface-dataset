# xdthc1323/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje causal multimodal desarrollado por el equipo Qwen (Alibaba) y publicado en este repositorio por el usuario xdthc1323 como un espejo del modelo base Qwen/Qwen3.5-4B-Base. Se trata de un modelo de 4.659.865.088 parámetros (~4,66 mil millones) que combina un codificador de visión con un transformer híbrido, diseñado para tareas de generación de texto, razonamiento, código y comprensión de imágenes.

La arquitectura destaca por su enfoque híbrido: alterna capas de Gated DeltaNet (atención lineal) con capas de Gated Attention (atención tradicional), lo que reduce el coste computacional en secuencias largas. Incorpora además un esquema de entrenamiento con múltiples pasos de predicción (MTP) y un contexto nativo de 262.144 tokens, extensible hasta 1.010.000 tokens, lo que lo sitúa en la gama alta de ventanas de contexto para su tamaño.

El modelo es relevante porque ofrece capacidades multimodales y de agente en un formato compacto de 4B, con licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados y su integración en pipelines de producción sin restricciones comerciales. Su compatibilidad con Transformers, vLLM, SGLang y KTransformers amplía las opciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se especifica si es MoE en la información del repositorio; la model card menciona "sparse Mixture-of-Experts" a nivel de familia, pero no detalla activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según la model card de la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 32 capas con un layout de 8 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, todas con su correspondiente FFN. La dimensión oculta es de 2560, con una dimensión intermedia de FFN de 9216. El Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de 64 dimensiones. El embedding de tokens tiene 248.320 entradas (padded) y está atado a la salida del LM. Se entrenó con multi-step MTP (multi-token prediction).

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (early fusion), lo que permite paridad con Qwen3 en texto y superación de Qwen3-VL en razonamiento, código, agentes y comprensión visual. La familia Qwen3.5 se entrenó con RL a escala en entornos multi-agente y con una infraestructura que alcanza cerca del 100% de eficiencia en entrenamiento multimodal respecto a texto. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento multistep.
- Comprensión de imágenes y texto (image-text-to-text): el modelo acepta entradas visuales y genera respuestas textuales.
- Generación de código y matemáticas.
- Soporte de tool calling / function calling (compatible con endpoints y despliegue en vLLM/SGLang).
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe: 201 idiomas y dialectos según la model card.
- Modo de pensamiento (thinking mode) implícito en la familia Qwen3.5, aunque no se detalla explícitamente para esta variante.
- Compatibilidad con Transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana nativa, manteniendo el hilo de la conversación y recuperando información de interacciones previas sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar código, generar tests o revisar parches, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar facturas, capturas de pantalla o diagramas y extraer información estructurada, útil en tareas de digitalización y auditoría.
- Asistentes de investigación: con contexto extensible hasta 1.010.000 tokens, puede resumir y responder preguntas sobre corpus largos de papers o documentación técnica.
- Agentes autónomos multi-paso: su entrenamiento con RL en entornos multi-agente y su soporte de tool calling lo hacen adecuado para orquestar tareas que requieren planificación y ejecución de herramientas.
- Despliegue en edge o entornos con recursos limitados: con ~4,66B de parámetros, puede ejecutarse en GPUs de consumo con cuantización adecuada, lo que facilita prototipos y demos locales.
- Traducción y atención multilingüe: con 201 idiomas soportados, puede usarse en sistemas de soporte global o localización de contenido.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de la familia Qwen3.5. Los datos disponibles para Qwen3.5-4B son los siguientes (comparados con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | 91.4 | no disponible en el fragmento |

No se han publicado en la información disponible resultados completos de benchmarks para todas las categorías (código, matemáticas, visión) de esta variante concreta. Los datos mostrados corresponden a la tabla de la model card de la familia y solo se dispone de MMLU-Pro y MMLU-Redux para el 4B en el fragmento proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~4,66B en FP16 requiere aproximadamente 9,3 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría los 5 GB y en 4 bits unos 3 GB (estimaciones no confirmadas por el autor).
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4060 Ti (16 GB) en cuantizaciones bajas; para FP16 completo se recomienda al menos 16-24 GB de VRAM.
- Cabe en consumer GPU: sí, previsiblemente en RTX 4090/3090 con cuantización, y en GPUs de 16 GB en 8 bits o 4 bits (estimación no oficial).
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (según la model card). No se menciona soporte explícito de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | ~4,66B | 262.144 (ext. 1.010.000) | 79.1 | Apache 2.0 | Hugging Face (espejo) |
| Qwen3.5-9B | ~9B (no confirmado) | no disponible | 82.5 | Apache 2.0 (presumible) | Hugging Face |
| GPT-OSS-20B | ~20B | no disponible | 74.8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | ~30B (A3B) | no disponible | 80.9 | no disponible | no disponible |

La comparativa se limita a los datos de la tabla de la model card; no se dispone de información sobre contextos, licencias o disponibilidad de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; como modelo entrenado con datos web a gran escala, es probable que herede sesgos sociales y culturales, pero no hay confirmación oficial.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado tasas de alucinación específicas.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas, no se especifica la calidad por idioma; el contexto extensible a 1.010.000 tokens puede degradar el rendimiento si no se gestiona adecuadamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia original del modelo base (Qwen/Qwen3.5-4B) por si hubiera condiciones adicionales.
- Caveat importante: este repositorio es un espejo publicado por un tercero (xdthc1323) con 0 descargas y 0 likes; no es el repositorio oficial de Qwen. Se recomienda verificar la integridad de los pesos y comparar con el modelo base oficial antes de usarlo en producción.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el rendimiento en tareas de visión para esta variante concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xdthc1323/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Logo Qwen3.5: https://qianwen-res.oss-accelerate.aliyuncs.com/logo_qwen3.5.png
- Figura de benchmarks: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
