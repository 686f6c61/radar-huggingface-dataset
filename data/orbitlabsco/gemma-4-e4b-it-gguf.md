# OrbitLabsCo/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B-it es un modelo multimodal de Google DeepMind, cuarta generación de la familia Gemma, publicado con pesos abiertos bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantización GGUF publicada por OrbitLabsCo, derivada del modelo base `google/gemma-4-E4B-it` y generada con las herramientas de Unsloth (GGUF Dynamic 2.0 con imatrix). El modelo procesa texto, imagen y audio como entrada, y genera texto como salida.

El E4B es el segundo modelo más pequeño de la familia, con 4.500 millones de parámetros efectivos (7.518 millones reales contando embeddings, según los safetensors del repo) y una ventana de contexto de 128.000 tokens. Está diseñado para ejecución local en portátiles, GPUs de consumo y dispositivos móviles de gama alta, manteniendo soporte multilingüe en más de 140 idiomas y modos de razonamiento configurables.

Su relevancia actual radica en que combina capacidades multimodales nativas (incluido audio, exclusivo de los modelos E2B y E4B), razonamiento con thinking mode, function calling nativo y soporte del rol `system`, todo ello en un tamaño que cabe en GPUs de consumo. La versión GGUF de OrbitLabsCo facilita el despliegue en llama.cpp, Ollama y entornos compatibles con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), p-RoPE y K/V unificadas en capas globales |
| Parametros totales | 7.518.069.290 (4.5B efectivos, 8B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones dinámicas de Unsloth Dynamic 2.0, con imatrix); niveles concretos no disponibles en la información proporcionada |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (repo de 6,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa de 42 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante de 512 tokens con atención global completa, garantizando que la capa final sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262.000 tokens. Incorpora un codificador de visión de aproximadamente 150 millones de parámetros y un codificador de audio de aproximadamente 300 millones de parámetros.

La familia Gemma 4 se distribuye en variantes preentrenadas y ajustadas por instrucciones; esta es la variante instruct. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. Sí se documenta soporte nativo del rol `system`, function calling nativo y modos de razonamiento configurables (thinking modes). La cuantización GGUF de OrbitLabsCo se generó con Unsloth Dynamic 2.0 e imatrix, e incluye soporte MTP (multi-token prediction) añadido en la actualización de junio.

## Capacidades

- Generación de texto y razonamiento con thinking mode configurable.
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa (exclusiva de los modelos E2B y E4B dentro de la familia).
- Procesamiento de vídeo como modalidad de entrada.
- Generación de código y tareas de programación con mejoras notables frente a generaciones anteriores.
- Function calling / tool calling nativo, orientado a agentes autónomos.
- Razonamiento multi-paso y flujos agénticos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidad de ejecución en dispositivo (on-device) por su tamaño reducido.

## Casos de uso

- Asistencia multimodal en local: transcripción y comprensión de audio junto con texto e imágenes en un portátil, gracias al codificador de audio de ~300M y a la ventana de 128K tokens.
- Agentes autónomos con tool calling: integración en pipelines que requieren llamadas a funciones externas (APIs, bases de datos) aprovechando el function calling nativo y el razonamiento multi-paso.
- Generación de código en producción: asistencia en editores y revisión de código con contexto largo, adecuado para repositorios de tamaño medio al caber en GPUs de consumo.
- Análisis de documentos con imágenes: extracción de información de facturas, capturas o formularios combinando entrada de imagen y texto con contexto extendido.
- Atención al cliente multilingüe: conversaciones multi-turno en más de 140 idiomas con rol `system` para definir el comportamiento del asistente.
- Procesamiento de vídeo para moderación o resumen: análisis de fotogramas y audio en flujos de contenido generado por usuarios.
- Despliegue en el borde (edge): aplicaciones móviles o de escritorio que requieren inferencia sin conexión con el GGUF cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 6,8 GB; una cuantización de 4 bits debería situarse en torno a 5-6 GB de VRAM, aunque los niveles exactos no están disponibles en la información proporcionada.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 y GPUs con 8 GB o más de VRAM para cuantizaciones bajas; A100/H100 para despliegues de mayor throughput o precisión.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores; el diseño on-device apunta a portátiles y móviles de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, Unsloth Studio (con soporte de tool calling), y entornos compatibles con endpoints; vLLM y TGI no están confirmados para este GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it (esta ficha, GGUF) | 4.5B efectivos (7.5B reales) | 128K | Texto, imagen, audio, vídeo | Apache 2.0 | GGUF en HF |
| Gemma 4 E2B-it | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 31B Dense | 30.7B | 256K | Texto, imagen | Apache 2.0 | Pesos abiertos en HF |
| Gemma 4 26B A4B (MoE) | No disponible en detalle | 256K | Texto, imagen | Apache 2.0 | Pesos abiertos en HF |

La comparación directa de rendimiento con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; los modelos entrenados con datos web suelen heredar sesgos, pero no se confirma para este modelo.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan tasas concretas.
- Limitaciones de contexto o idioma: la ventana es de 128K tokens (inferior a los 256K de los modelos medianos de la familia); aunque se declaran más de 140 idiomas, el rendimiento por idioma no está cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el enlace de licencia apunta a los términos específicos de Gemma 4 de Google; conviene revisar dichos términos antes de producción.
- La cuantización GGUF puede degradar ligeramente la calidad frente a los pesos de 16 bits; los niveles concretos de cuantización no están detallados.
- El repo tiene 696 descargas y 0 likes, lo que sugiere una validación comunitaria limitada.
- La model card menciona actualizaciones de plantilla de chat y correcciones de llama.cpp (11 de abril) y soporte MTP (9 de junio); es recomendable re-descargar la versión más reciente.
- El pipeline declarado es image-text-to-text; el soporte de audio requiere verificar la compatibilidad del runtime GGUF concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- Colección Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Guía de ejecución de Gemma 4 de Unsloth: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
