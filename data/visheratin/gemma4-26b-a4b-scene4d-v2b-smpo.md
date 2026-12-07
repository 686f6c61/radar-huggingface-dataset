# visheratin/gemma4-26b-a4b-scene4d-v2b-smpo

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, diseñado para entrada de texto e imagen con salida de texto. Emplea una arquitectura Mixture-of-Experts (MoE) con 25.200 millones de parámetros totales y 3.800 millones de parámetros activos, lo que permite un despliegue eficiente en GPUs de consumo y estaciones de trabajo manteniendo un contexto de hasta 256.000 tokens. La variante aquí descrita es un ajuste fino realizado por el usuario visheratin bajo el identificador `gemma4-26b-a4b-scene4d-v2b-smpo`, orientado a tareas de descripción y comprensión de escenas (pipeline `image-text-to-text`).

El modelo base incorpora atención híbrida que intercala ventanas deslizantes locales de 1024 tokens con atención global completa, garantizando que la capa final sea siempre global. Esta combinación reduce el consumo de memoria en contextos largos sin sacrificar la capacidad de razonamiento sobre documentos extensos. Además, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el uso de memoria.

Este ajuste fino concreto (prefijo `scene4d-v2b-smpo`, probablemente Scene Description 4D con optimización SM-PO) está especializado en la descripción estructurada de escenas visuales. Es relevante para desarrolladores que necesitan un modelo multimodal de tamaño medio, con licencia permisiva y capacidad de ejecución local, sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida local/global y vision encoder |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | 3,8B (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4 (idiomas específicos del ajuste no disponibles) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer decoder-only con arquitectura MoE: 30 capas, 8 expertos activos de 128 totales más un experto compartido, ventana deslizante de 1024 tokens y vocabulario de 262.000 tokens. Incorpora un codificador visual de aproximadamente 550 millones de parámetros para procesar imágenes con relación de aspecto y resolución variables. La atención híbrida intercala capas de atención local con capas de atención global (siempre la última), y las capas globales emplean claves y valores unificados junto con Proportional RoPE para contener el coste de memoria en contextos de 256K tokens.

Los detalles de entrenamiento del ajuste fino (`scene4d-v2b-smpo`) no están disponibles en la información proporcionada. El sufijo "smpo" sugiere una optimización de preferencias (posiblemente una variante de DPO o similar), y "scene4d" apunta a un corpus de descripción de escenas, pero no se confirma el volumen de tokens, la composición del dataset ni el proceso de alineación. El modelo base de Google DeepMind se distribuye en variantes preentrenada e instruida, con soporte nativo del rol `system` y modos de razonamiento configurables.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Descripción estructurada de escenas visuales (especialidad de este ajuste fino).
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas (según la familia base).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Procesamiento de contexto largo de hasta 256.000 tokens.
- No se confirma soporte de audio ni vídeo en esta variante de 26B A4B (el modelo base de este tamaño solo cubre texto e imagen).

## Casos de uso

- Descripción automatizada de escenas para accesibilidad: el modelo genera descripciones detalladas de imágenes para lectores de pantalla, aprovechando su especialización en scene description y su codificador visual de 550M de parámetros.
- Etiquetado y anotación de datasets visuales: procesa lotes de imágenes y produce descripciones estructuradas que sirven como metadatos para pipelines de entrenamiento de otros modelos.
- Moderación de contenido visual: analiza imágenes y genera informes textuales sobre el contenido, integrable en flujos de revisión con contexto largo para mantener historial de decisiones.
- Asistentes multimodales en local: al tener 3,8B parámetros activos, puede desplegarse en estaciones de trabajo con GPU de consumo para asistentes que combinan imagen y texto sin enviar datos a la nube.
- Análisis de documentos con figuras: con 256K tokens de contexto, procesa documentos extensos que mezclan texto e imágenes, resumiendo y extrayendo información de tablas y diagramas.
- Agentes autónomos con percepción visual: gracias al soporte de tool calling y capacidades agénticas, puede encadenar llamadas a herramientas basándose en la interpretación de capturas de pantalla o imágenes de entrada.
- Generación de informes técnicos a partir de imágenes: describe diagramas, esquemas o fotografías de producto con terminología precisa para documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 52 GB, correspondiente al tamaño del repo (51,6 GB).
- VRAM estimada en cuantización de 8 bits: alrededor de 26-28 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 14-16 GB (estimación basada en el recuento de parámetros; cuantizaciones oficiales no confirmadas).
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o múltiples RTX 4090 (24GB cada una) con tensor parallelism.
- GPU de consumo: una RTX 4090 (24GB) podría alojar el modelo en cuantización de 4-8 bits; en 4 bits cabría también en GPUs de 16GB como la RTX 4080, aunque con margen ajustado para el contexto largo.
- Opciones de despliegue: transformers (soporte nativo declarado), y previsiblemente vLLM, TGI y llama.cpp/Ollama si se publican conversiones GGUF (no confirmadas).
- Latencia y throughput estimados: no disponibles. Con 3,8B parámetros activos, el coste por token debería ser comparable a un modelo denso de ese tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Modalidades |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (este ajuste) | 25,8B | 3,8B | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 31B Dense | 30,7B | 30,7B (denso) | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 12B Unified | 11,95B | 11,95B (denso) | 256K | Apache 2.0 | Texto, imagen, audio |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | denso | 128K | Apache 2.0 | Texto, imagen, audio |

La comparativa se limita a la propia familia Gemma 4, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. Frente al 31B denso, este MoE activa solo 3,8B parámetros por token, lo que reduce el coste de inferencia a cambio de una menor capacidad total. Frente al 12B Unified, ofrece más parámetros totales pero pierde el soporte nativo de audio y la arquitectura sin codificadores.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, evaluación de seguridad ni análisis de alucinación para este ajuste fino concreto.
- Al ser un ajuste fino especializado en descripción de escenas, su rendimiento en tareas generales de texto o código puede degradarse respecto al modelo base.
- El soporte de audio y vídeo no está confirmado en esta variante de 26B A4B (el modelo base de este tamaño solo cubre texto e imagen).
- La licencia Apache 2.0 se acompaña de un enlace a la licencia específica de Gemma 4 de Google; conviene revisar los términos de uso comercial y las políticas de uso aceptable antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que carece de validación comunitaria.
- Los pesos en safetensors ocupan 51,6 GB, lo que exige hardware con suficiente VRAM o cuantización para un despliegue práctico.
- No se dispone de información sobre la composición del dataset de ajuste fino, lo que dificulta evaluar posibles sesgos en la descripción de escenas (por ejemplo, sesgos culturales o de representación).
- El contexto de 256K tokens requiere técnicas de gestión de memoria (atención híbrida, p-RoPE) y puede degradar la calidad en los extremos de la ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
