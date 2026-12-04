# OwnZoneBD/gemma-4-E4B-it

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada bajo licencia Apache 2.0. Esta variante concreta, `OwnZoneBD/gemma-4-E4B-it`, es un fine-tune del checkpoint instruction-tuned oficial `google/gemma-4-E4B`, orientado a tareas any-to-any (entrada de texto, imagen y audio; salida de texto). El modelo emplea una arquitectura transformer densa con atención híbrida (sliding window local intercalada con atención global) y Per-Layer Embeddings (PLE) para maximizar la eficiencia en despliegues on-device.

El modelo tiene 4.500 millones de parámetros efectivos y 8.000 millones incluyendo las tablas de embeddings (7.996.156.490 parámetros reales según safetensors). Soporta una ventana de contexto de 128.000 tokens, un vocabulario de 262.000 tokens y mantiene soporte multilingüe en más de 140 idiomas según la documentación de la familia. Incorpora un codificador visual de aproximadamente 150 millones de parámetros y un codificador de audio de aproximadamente 300 millones.

Es relevante porque combina capacidades de razonamiento con modo thinking configurable, comprensión multimodal nativa (texto, imagen y audio) y function calling, en un tamaño que cabe en GPUs de consumo y dispositivos de borde. El fine-tune de OwnZoneBD no aporta información adicional sobre su proceso de entrenamiento ni sobre modificaciones respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window de 512 tokens + atención global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (8B con embeddings; 4,5B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Más de 140 idiomas (según documentación de la familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Capas | 42 |
| Vocabulario | 262.000 tokens |
| Modalidades de entrada | Texto, imagen, audio |
| Modalidad de salida | Texto |
| Codificador visual | ~150M parámetros |
| Codificador de audio | ~300M parámetros |
| Modelo base | google/gemma-4-E4B |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 42 capas con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la capa final sea siempre global. Para optimizar el uso de memoria en contextos largos, las capas globales emplean claves y valores unificados y aplican Proportional RoPE (p-RoPE). Los modelos pequeños de la familia incorporan Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings por token, lo que reduce el coste computacional efectivo aunque incremente el recuento total de parámetros.

El modelo procesa modalidades mediante codificadores dedicados: un codificador visual de aproximadamente 150 millones de parámetros y un codificador de audio de aproximadamente 300 millones, cuyas representaciones se proyectan al espacio de embeddings del LLM. Según la documentación de la familia, los modelos Gemma 4 se entrenan con soporte de razonamiento y modos thinking configurables, pero no se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documenta el proceso específico de fine-tuning realizado por OwnZoneBD sobre el checkpoint base.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa (según la familia, soportada en E2B, E4B y 12B).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores.
- Function calling nativo (tool calling) para agentes autónomos.
- Soporte nativo del rol `system` en conversaciones, lo que permite prompts de sistema estructurados.
- Capacidades multilingües en más de 140 idiomas.
- Procesamiento de contexto largo de hasta 128.000 tokens.
- Soporte de vídeo como modalidad de entrada (según la documentación de la familia).

## Casos de uso

- Asistente multimodal en dispositivo: el modelo puede ejecutarse en portátiles o móviles de gama alta gracias a sus 4,5B parámetros efectivos, procesando entradas de texto, imagen y audio en una sola pasada para aplicaciones de accesibilidad o asistentes personales.
- Análisis de documentos con imágenes y audio: extracción de información de capturas, gráficos o grabaciones combinada con contexto textual largo de hasta 128K tokens, útil en herramientas de investigación y legal tech.
- Agente autónomo con tool calling: integración en pipelines donde el modelo decide qué funciones invocar (APIs, bases de datos) y encadena varios pasos de razonamiento, apoyándose en el soporte nativo de function calling y del rol `system`.
- Generación de código asistida: el modelo puede integrarse en IDE o pipelines de CI/CD para autocompletado, revisión de código y generación de tests, con la ventaja de aceptar capturas de pantalla de errores o diagramas como entrada.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta imágenes o notas de voz, con contexto largo para mantener el historial de la sesión.
- Transcripción y resumen de reuniones: al procesar audio de forma nativa, puede combinarse con un pipeline ASR ligero o usarse directamente para resumir y extraer acciones a partir de grabaciones.
- Moderación de contenido visual: clasificación y descripción de imágenes en flujos de revisión, aprovechando el codificador visual y el contexto largo para aplicar políticas detalladas.
- Despliegue en el borde para privacidad: al caber en hardware de consumo y ejecutarse localmente, permite procesar datos sensibles (audio médico, documentos internos) sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16 GB para los 8B parámetros totales, más overhead de contexto KV cache.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 5-6 GB de VRAM, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para BF16 con contexto largo; RTX 4080/4070 Ti (16 GB) para 8 bits; RTX 4060 Ti (16 GB) o GPUs con 8 GB para cuantización 4 bits.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 4 y 8 bits; también está diseñado para ejecución on-device en portátiles y móviles de gama alta.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, llama.cpp, Ollama y TGI son opciones habituales para modelos de este tamaño, aunque la información proporcionada solo confirma compatibilidad con transformers y endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (este modelo) | 4,5B efectivos / 8B totales | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 E2B | 2,3B efectivos / 5,1B totales | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B (MoE) | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Como alternativas de otros fabricantes en la misma franja (modelos multimodales pequeños de 4-8B), podrían considerarse Qwen2.5-VL o Llama 3.2 Vision, pero no se han proporcionado especificaciones verificadas para incluirlas en la tabla.

## Limitaciones y advertencias

- El fine-tune de OwnZoneBD no documenta su proceso de entrenamiento, datos utilizados ni modificaciones respecto al modelo base, lo que dificulta evaluar su comportamiento real frente a `google/gemma-4-E4B`.
- El modelo tiene solo 25 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de razonamiento multimodal donde la información visual o auditiva es ambigua.
- La lista concreta de idiomas soportados no está disponible; aunque la familia declara más de 140 idiomas, el rendimiento por idioma puede variar y no está verificado para este fine-tune.
- Aunque la licencia declarada es Apache 2.0, el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene verificar la compatibilidad de la licencia del modelo base con el uso comercial previsto.
- El contexto de 128K tokens requiere gestión cuidadosa de la memoria KV, especialmente en cuantizaciones bajas y en hardware de consumo.
- El modelo está diseñado para generación de texto únicamente como salida; no genera imágenes ni audio.
- No se dispone de información sobre sesgos específicos ni sobre evaluaciones de seguridad del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OwnZoneBD/gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
