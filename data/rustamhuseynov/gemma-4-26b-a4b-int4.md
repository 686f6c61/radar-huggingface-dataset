# RustamHuseynov/gemma-4-26B-A4B-int4

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind perteneciente a la cuarta generación de la familia Gemma, publicada bajo licencia Apache 2.0. Esta ficha concreta corresponde a la versión cuantizada a int4 publicada por el usuario RustamHuseynov, derivada del checkpoint instruction-tuned `google/gemma-4-26B-A4B-it`. El modelo acepta entrada de texto e imagen y genera texto, con una arquitectura Mixture-of-Experts (MoE) de 25.805.936.206 parámetros totales y aproximadamente 4B parámetros activos por token, según la nomenclatura "A4B" del nombre.

La relevancia de esta variante reside en el proceso de Quantization-Aware Training (QAT) aplicado por Google antes de la cuantización: el objetivo es preservar una calidad cercana a bfloat16 reduciendo de forma drástica los requisitos de memoria. El repositorio ocupa 16,5 GB, lo que permite cargar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM, algo inviable con los pesos en bf16 (que rondarían los 50 GB).

El modelo forma parte de una familia de cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) que combina arquitecturas densas y MoE. Gemma 4 introduce ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables y soporte nativo de function calling, lo que lo sitúa como una opción orientada a despliegues agénticos y de codigo en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global; Mixture-of-Experts (MoE) en la variante 26B A4B |
| Parametros totales | 25.805.936.206 (dato de safetensors) |
| Parametros activos | ~4B (según nomenclatura A4B; no confirmado numéricamente en la información disponible) |
| Longitud de contexto | 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | int4 (esta versión); la familia QAT ofrece además Q4_0 sin cuantizar, GGUF Q4_0, wNa8o8 para móvil y compressed-tensors w4a16 |
| Idiomas soportados | Más de 140 idiomas (según model card de la familia); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors int4) |

## Arquitectura y entrenamiento

Gemma 4 26B A4B emplea una arquitectura transformer con atención híbrida: capas de atención local con ventana deslizante intercaladas con capas de atención global, garantizando que la capa final sea siempre global. Para optimizar memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). La variante 26B A4B es Mixture-of-Experts, con 25.805.936.206 parámetros totales de los que se activan aproximadamente 4B por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad del modelo completo.

El checkpoint base `google/gemma-4-26B-A4B-it` es la versión instruction-tuned, entrenada por Google DeepMind con datos no detallados en la información disponible (número de tokens, composición del dataset y uso de RLHF/DPO no se especifican). La innovación clave de esta publicación es el pipeline de Quantization-Aware Training: los pesos se entrenan simulando la cuantización para que, al convertirlos a int4, la degradación de calidad sea mínima respecto a bfloat16. El autor de esta ficha (RustamHuseynov) redistribuye el checkpoint en formato compressed-tensors int4, orientado a inferencia optimizada con vLLM. La model card advierte que, al usar decodificación especulativa con un modelo asistente, este debe ser también un checkpoint QAT de la misma precisión para garantizar compatibilidad.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Soporte de vídeo como modalidad de entrada en la familia Gemma 4 (audio nativo solo en E2B, E4B y 12B; no confirmado para 26B A4B).
- Generación de código y tareas de programación, con mejoras notables en benchmarks de coding según la model card.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas para flujos autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Decodificación especulativa mediante modelos drafter compatibles (requieren misma precisión QAT).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Generación de código en producción: el soporte de function calling y las mejoras en benchmarks de coding permiten integrarlo en pipelines de CI/CD para revisión, generación de tests o autocompletado contextualizado.
- Agentes autónomos multi-paso: la combinación de razonamiento configurable, tool calling y contexto largo lo hace adecuado para orquestar tareas que requieren planificación y ejecución de acciones encadenadas.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede procesar facturas, capturas o diagramas junto con texto para extracción de información estructurada.
- Asistente de investigación multilingüe: con más de 140 idiomas, sirve para resumir y traducir documentación técnica manteniendo terminología especializada.
- Despliegue en estación de trabajo con GPU de consumo: los 16,5 GB del repositorio int4 permiten ejecutar el modelo en una RTX 4090 (24 GB) para prototipado y desarrollo local sin depender de servidores.
- RAG sobre corpus extensos: la ventana de 256K tokens reduce la necesidad de trocear documentos y facilita la recuperación aumentada con contexto amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,5 GB solo para pesos en int4; añadir overhead de KV cache y activaciones, que crece con la longitud de contexto. Para contextos largos (decenas de miles de tokens) se recomienda reservar 24-48 GB adicionales según configuración.
- GPU recomendadas: A100 (40/80 GB) y H100 para producción con contexto largo y concurrencia; L40S o RTX 6000 Ada para despliegues de gama profesional.
- GPU de consumo: cabe en RTX 4090 (24 GB) para contextos moderados; en RTX 3090 (24 GB) también es viable con menor throughput. No cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: vLLM es la opción nativa indicada por el formato compressed-tensors; también transformers con los pesos safetensors. Para GGUF existe la variante Q4_0 de la familia, compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B A4B int4 (esta ficha) | 25,8B totales / ~4B activos | 256K | Apache 2.0 | Hugging Face, 16,5 GB | Multimodal texto+imagen, QAT int4 |
| Gemma 4 31B Dense | 30,7B | 256K | Apache 2.0 | Hugging Face | Denso, texto+imagen, sin audio |
| Gemma 4 12B Unified | 11,95B | 256K | Apache 2.0 | Hugging Face | Denso, texto+imagen+audio |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Hugging Face | Orientado a dispositivo, texto+imagen+audio |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos habituales de modelos entrenados con datos web a gran escala.
- Riesgo de alucinación: inherente a modelos generativos; no se han publicado evaluaciones específicas para esta variante cuantizada.
- Cuantización int4: aunque el QAT mitiga la pérdida de calidad, puede haber degradación en tareas sensibles a precisión numérica (matemáticas, código de baja tolerancia) respecto a bfloat16.
- Compatibilidad de decodificación especulativa: el modelo asistente debe ser un checkpoint QAT de la misma precisión; usar un drafter en otra precisión puede romper la inferencia.
- Idiomas: aunque se declaran más de 140, el rendimiento por idioma no está cuantificado; el castellano probablemente esté bien cubierto, pero idiomas de bajos recursos pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), que conviene revisar por posibles términos adicionales de uso aceptable.
- Repositorio de terceros: esta publicación la mantiene un usuario individual (RustamHuseynov), no Google; conviene verificar integridad de pesos frente al checkpoint oficial.
- Contexto largo: la ventana de 256K exige gestión cuidadosa de KV cache; en GPUs de consumo el contexto efectivo será mucho menor que el máximo teórico.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/RustamHuseynov/gemma-4-26B-A4B-int4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección QAT Q4_0 de Google: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento QAT: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
