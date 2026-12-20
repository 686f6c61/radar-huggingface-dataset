# OSMIA/OSM-IA-gemma-4-E4B-it

## Resumen

OSM-IA-gemma-4-E4B-it es una réplica (re-upload) del modelo google/gemma-4-E4B-it publicado por el usuario OSMIA en Hugging Face. Se trata de un modelo multimodal de Google DeepMind, de la familia Gemma 4, capaz de procesar texto, imagen y audio, y de generar texto. El modelo base pertenece a la gama de modelos "E" (effective) disenados para despliegue en dispositivos locales como portátiles y móviles, con un total de 8.000 millones de parámetros contando embeddings y 4.500 millones efectivos.

El modelo emplea una arquitectura transformer densa con atención híbrida (ventana deslizante local combinada con atención global), ventana de contexto de 128.000 tokens y un vocabulario de 262.000 tokens. Incorpora codificadores dedicados de visión (~150M parámetros) y audio (~300M parámetros), y soporta más de 140 idiomas. La relevancia de esta ficha radica en que documenta una variante de la familia Gemma 4 orientada a inferencia local con capacidades multimodales y de razonamiento configurables.

La licencia declarada en el Hub es Apache 2.0, aunque la model card enlaza a la licencia específica de Gemma 4. El repositorio ocupa 16 GB y se distribuye en formato safetensors para la librería transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + global) y Per-Layer Embeddings (PLE) |
| Parámetros totales | 8.000 millones (4.500 millones efectivos) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 (con enlace a licencia Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 42 capas con atención híbrida que intercala atención de ventana deslizante local (512 tokens) con atención global completa, garantizando que la capa final sea siempre global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. Los modelos "E" incorporan Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings pequeña por token, lo que reduce el número de parámetros efectivos frente al total.

El modelo integra un codificador de visión de aproximadamente 150 millones de parámetros y un codificador de audio de aproximadamente 300 millones de parámetros. Soporta las modalidades de texto, imagen (con soporte de relación de aspecto y resolución variable) y audio. La model card menciona modos de razonamiento configurables (etiquetas think), soporte nativo del rol system y function calling nativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en más de 140 idiomas.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variable.
- Comprensión de audio de forma nativa (codificador de audio de ~300M parámetros).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y capacidades de agente con function calling nativo.
- Soporte nativo del rol system para conversaciones estructuradas.
- Procesamiento de contextos largos de hasta 128.000 tokens.
- Flujos de trabajo agénticos multi-paso.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128.000 tokens de contexto, lo que permite mantener el historial completo de una interacción larga sin truncar información.
- Asistentes de accesibilidad en dispositivos móviles: al ser un modelo "E" optimizado para ejecución local, puede desplegarse en portátiles y móviles para transcribir y describir audio e imágenes en tiempo real.
- Análisis de documentos con imágenes: la combinación de visión y contexto largo permite procesar informes con gráficos, capturas o diagramas y responder preguntas sobre ellos.
- Generación de código en producción: el soporte de function calling nativo y las mejoras en benchmarks de código lo hacen adecuado para integrarse en pipelines de CI/CD como asistente de revisión o generación de tests.
- Agentes autónomos multi-paso: el razonamiento configurable y el soporte de system prompt permiten construir agentes que planifiquen y ejecuten tareas con llamadas a herramientas.
- Procesamiento de audio en local: el codificador de audio nativo permite transcribir o resumir reuniones y notas de voz sin enviar datos a servicios externos.
- Traducción y atención multilingüe: con más de 140 idiomas soportados, es adecuado para sistemas de soporte o moderación de contenido en entornos internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16 GB en safetensors (probablemente en precisión bf16/fp16). En cuantización de 8 bits se estiman ~8-9 GB y en 4 bits ~4-5 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en precisión completa o cuantizado, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y GPUs con 16 GB o más en cuantización; en 4 bits podría caber en GPUs de 8 GB.
- Opciones de despliegue: transformers (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| OSM-IA-gemma-4-E4B-it | 8B totales / 4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 5,1B totales / 2,3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | No disponible en el extracto | Apache 2.0 |

La comparativa se limita a variantes de la misma familia Gemma 4, ya que no se dispone de información sobre modelos de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica en la model card; como todo LLM, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: el contexto máximo es de 128.000 tokens (frente a 256.000 en los modelos medianos de la familia); el soporte de 140 idiomas no garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: el Hub declara Apache 2.0, pero la model card enlaza a la licencia específica de Gemma 4; conviene verificar los términos aplicables antes de uso comercial.
- Es un re-upload de terceros (OSMIA) del modelo original de Google; no hay garantía de que los pesos sean idénticos a los oficiales ni de mantenimiento.
- El modelo está etiquetado como any-to-any, pero la generación es únicamente de texto según la model card.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el proceso de entrenamiento, lo que dificulta evaluar su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Discord: https://discord.gg/hKrYsatX9X
