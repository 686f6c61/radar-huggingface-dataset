# pbezerra/Gemma-4-26B-A4B-Full-NVFP4

## Resumen

Gemma-4-26B-A4B-Full-NVFP4 es una cuantización en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Gemma 4 26B A4B de Google DeepMind, publicada por el usuario pbezerra en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) multimodal de 25,2B parámetros totales con 3,8B parámetros activos, diseñado para tareas de razonamiento, generación de código y comprensión de imagen y texto, con una ventana de contexto de 256K tokens.

Esta versión cuantizada empaqueta los pesos en formato NVFP4 con la herramienta ModelOpt de NVIDIA, reduciendo el tamaño del repositorio a 16,5 GB frente a los pesos de precisión completa del modelo original. La cuantización a 4 bits hace viable el despliegue en GPUs de consumo y estaciones de trabajo con menos memoria, manteniendo la arquitectura MoE del modelo base.

El modelo se distribuye bajo licencia Apache 2.0 según la model card, con soporte para `transformers` y pipelines de `image-text-to-text`. Es relevante para desarrolladores que necesitan ejecutar un modelo multimodal de 26B parámetros en hardware restringido sin recurrir a infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture-of-Experts (MoE) con atención híbrida (sliding window local + atención global) |
| Parametros totales | 25,2B (modelo base) |
| Parametros activos | 3,8B (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, punto flotante) vía NVIDIA ModelOpt |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, 8-bit tags en el repositorio) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B emplea una arquitectura Mixture-of-Experts con 30 capas, 8 expertos activos de 128 totales más un experto compartido, y una ventana de atención deslizante de 1024 tokens combinada con capas de atención global. Las capas globales utilizan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. Incluye un codificador de visión de aproximadamente 550M de parámetros para el procesamiento de imágenes junto con texto. El vocabulario es de 262K tokens.

La model card del modelo base indica que Gemma 4 está entrenado con modos de razonamiento configurables (etiquetas think), soporte nativo de rol `system`, y capacidades mejoradas de codificación y agentes con function calling nativo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta versión concreta publicada por pbezerra es una cuantización NVFP4 realizada con ModelOpt sobre los pesos del modelo base; no se documentan detalles adicionales sobre el proceso de cuantización, como calibración o capas excluidas.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes junto con texto (pipeline `image-text-to-text`), con soporte de relación de aspecto y resolución variable.
- Generación de código con mejoras notables en benchmarks de programación según la model card.
- Function calling y tool calling nativos para flujos agénticos.
- Soporte de agentes autónomos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas.
- Contexto extendido de 256K tokens para tareas de documentos largos.

Nota: el modelo base 26B A4B soporta texto e imagen; el audio está disponible únicamente en los modelos E2B, E4B y 12B de la familia.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo de hasta 256K tokens, manteniendo el historial completo de interacciones sin truncamiento.
- Generación de código en producción: con function calling nativo y mejoras en benchmarks de coding, puede integrarse en pipelines de CI/CD para revisión, autocompletado y refactorización de código.
- Agentes autónomos con razonamiento multi-paso: el soporte nativo de tool calling y modos de pensamiento configurables permite construir agentes que planifican, ejecutan herramientas y verifican resultados.
- Análisis de documentos extensos con imágenes: la ventana de 256K tokens y el codificador de visión permiten procesar informes largos con gráficos, tablas o capturas de pantalla en una sola pasada.
- Asistentes de investigación y extracción de información: el modelo puede leer artículos, informes técnicos o contratos largos y extraer datos estructurados mediante salidas controladas.
- Despliegue en estaciones de trabajo con VRAM limitada: al ser una cuantización NVFP4 de un MoE con 3,8B parámetros activos, permite ejecutar un modelo de 26B parámetros en GPUs de consumo o workstations sin infraestructura de servidor.
- Automatización de flujos con imágenes médicas o industriales: el pipeline image-text-to-text permite clasificar y describir imágenes con texto asociado en entornos donde no se requiere audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,5 GB en NVFP4, por lo que se necesita aproximadamente 16-18 GB de VRAM para cargar los pesos, más memoria adicional para la caché KV (que crece con el contexto hasta 256K tokens).
- GPUs recomendadas: GPUs NVIDIA compatibles con FP4, como las de la arquitectura Blackwell (B200, RTX 5090) y, según soporte de NVFP4, GPUs Hopper (H100, H200) y Ada (RTX 4090, L40S) con kernels adecuados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y RTX 5090 (32 GB) si el runtime soporta NVFP4; en GPUs con menos de 16 GB no cabe sin offloading.
- Opciones de despliegue: `transformers` (formato nativo del repositorio), y potencialmente vLLM o TensorRT-LLM si soportan NVFP4 y la arquitectura Gemma 4 MoE; llama.cpp/Ollama no soportan NVFP4 de forma nativa salvo conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Full-NVFP4 (este) | 25,2B | 3,8B | 256K | Apache 2.0 | NVFP4 safetensors |
| google/gemma-4-26B-A4B (base) | 25,2B | 3,8B | 256K | Apache 2.0 | safetensors (precisión completa) |
| Gemma 4 31B Dense | 30,7B | 30,7B | 256K | Apache 2.0 | safetensors |
| Gemma 4 12B Unified | 11,95B | 11,95B | 256K | Apache 2.0 | safetensors |

La ventaja principal de esta versión NVFP4 frente al modelo base es la reducción del tamaño de pesos a 16,5 GB, lo que permite su despliegue en GPUs de consumo. Comparado con el 31B Dense, ofrece contexto idéntico con menos parámetros activos y menor huella de memoria en inferencia. Frente al 12B Unified, sacrifica la arquitectura sin encoders y el soporte de audio a cambio de mayor capacidad total de parámetros.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones del impacto en calidad.
- El autor es un usuario individual (pbezerra), no Google; la model card replica la del modelo base sin documentar el proceso de cuantización ni las capas excluidas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación comunitaria.
- Alucinación: comportamiento esperable en modelos de este tipo; no se han publicado tasas de alucinación para esta cuantización.
- Idiomas: la model card del base indica más de 140 idiomas, pero no se especifican cuáles ni su nivel de calidad; esta versión no aporta datos propios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card base enlaza a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`), lo que puede generar ambigüedad sobre los términos exactos aplicables.
- Compatibilidad de hardware: NVFP4 requiere kernels específicos (NVIDIA ModelOpt/TensorRT-LLM); sin soporte en el runtime elegido, el modelo no será utilizable directamente.
- No se han publicado benchmarks de esta versión ni del impacto de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/pbezerra/Gemma-4-26B-A4B-Full-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
