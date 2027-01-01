# pbezerra/gemma-4-E2B-it-NVFP4

## Resumen

pbezerra/gemma-4-E2B-it-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 de NVIDIA, vía ModelOpt) del modelo Gemma 4 E2B en su variante instruction-tuned, desarrollado originalmente por Google DeepMind. Se trata de una conversión de pesos publicada por un tercero (pbezerra) sobre el checkpoint oficial google/gemma-4-E2B, orientada a reducir la huella de memoria para despliegue en GPUs NVIDIA con soporte de FP4.

Gemma 4 E2B es un modelo multimodal de tipo "any-to-any" que acepta texto, imagen y audio y genera texto. Emplea una arquitectura híbrida de atención con ventana deslizante local intercalada con atención global, e incorpora Per-Layer Embeddings (PLE) para lograr un recuento efectivo de 2.3B parámetros (5.1B contando embeddings). Su ventana de contexto es de 128K tokens y soporta más de 140 idiomas según la documentación oficial del modelo base.

La relevancia de esta ficha radica en que combina el modelo pequeno multilingüe y multimodal de Gemma 4 con una cuantización de 4 bits nativa de hardware NVIDIA, lo que permite evaluar su despliegue en entornos con restricciones de VRAM. El repositorio pesa 7.1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local con ventana deslizante + atención global, con p-RoPE y claves/valores unificados en capas globales); decodificador multimodal con encoders de visión y audio |
| Parametros totales | 5.1B (incluyendo embeddings); 2.3B efectivos (modelo base E2B) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA vía ModelOpt) |
| Idiomas soportados | Más de 140 según la documentación de Gemma 4 (la ficha indica "no disponibles") |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Libreria | transformers |
| Tamano del repositorio | 7.1 GB |
| Modelo base | google/gemma-4-E2B |
| Encoder de vision | ~150M parámetros (E2B) |
| Encoder de audio | ~300M parámetros (E2B) |
| Capas | 35 |
| Vocabulario | 262K tokens |
| Ventana deslizante | 512 tokens |

## Arquitectura y entrenamiento

Gemma 4 E2B es un transformer decodificador multimodal que combina atención local de ventana deslizante (512 tokens) con atención global intercalada, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo integra Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings por token; estas tablas son grandes pero solo se consultan por búsqueda, de ahí la diferencia entre 2.3B parámetros efectivos y 5.1B totales.

El modelo base incorpora un encoder de visión de ~150M parámetros y un encoder de audio de ~300M parámetros, lo que le permite procesar texto, imagen (con soporte de relación de aspecto y resolución variables), vídeo y audio. Según la documentación de Gemma 4, todos los modelos de la familia están disenados con modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en el prompt. Los detalles concretos del dataset de entrenamiento, número de tokens y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

Esta variante concreta es una cuantización NVFP4 generada con ModelOpt sobre el checkpoint instruction-tuned, por lo que las innovaciones de entrenamiento del modelo original no se modifican; únicamente se reduce la precisión de los pesos a 4 bits en formato FP4.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: entrada de texto, imagen, vídeo y audio; salida únicamente de texto.
- Soporte nativo de función/llamada a herramientas (function calling) y flujos agénticos autónomos.
- Capacidad de razonamiento multi-paso y planificación para agentes.
- Soporte nativo del rol `system` en el prompt para conversaciones estructuradas.
- Multilingüe: más de 140 idiomas según la documentación de Gemma 4.
- Generación y razonamiento de código, con mejoras específicas en rendimiento de programación respecto a Gemma 3.
- Procesamiento de audio de forma nativa (los modelos E2B, E4B y 12B incluyen encoder de audio; los demás no).
- Conversión de imagen a texto y de audio a texto en tareas de comprensión multimodal.
- Contexto de 128K tokens, adecuado para documentos largos y conversaciones extensas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con memoria de 128K tokens, mantener el rol de sistema e integrar llamadas a herramientas para consultar APIs de pedidos o soporte.
- Asistente local en portátil o dispositivo de escritorio: al ser un modelo de 2.3B parámetros efectivos en 4 bits, cabe en GPUs consumer y permite inferencia local sin conexión.
- Comprensión de documentos con imágenes: transcripción y análisis de facturas, recibos o formularios escaneados usando el encoder de visión.
- Análisis de audio: transcripción de notas de voz, resúmenes de grabaciones o respuestas sobre contenido audio en aplicaciones de asistencia.
- Generación de código asistida en IDE: autocompletado y refactorización con contexto de hasta 128K tokens y soporte de function calling para integrarse en agentes de programación.
- Agentes autónomos en pipelines de CI/CD: el soporte de llamada a herramientas y rol de sistema permite construir agentes que ejecutan pasos multi-paso en herramientas de despliegue.
- Resumen de vídeo: al procesar vídeo de entrada, el modelo puede resumir contenido de reuniones o tutoriales.
- Fine-tuning ligero sobre dataset propio: el checkpoint instruction-tuned con pesos cuantizados en NVFP4 puede servir como punto de partida para ajustes o evaluaciones sobre dominio específico en GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7.1 GB, por lo que el checkpoint completo requiere del orden de 7-8 GB de VRAM; con KV cache y contexto largo, la VRAM efectiva puede superar los 12 GB, aunque la ventana de 128K no está cuantificada en la información disponible.
- GPU recomendadas para NVFP4: GPUs NVIDIA con soporte de FP4 nativo (arquitecturas Blackwell y equivalentes). No se especifican en la información disponible cuáles son las GPUs compatibles exactas ni su rendimiento.
- GPU consumer: el tamano del checkpoint (~7 GB) cabe en GPUs consumer de 8 GB o más, aunque el soporte NVFP4 depende de la arquitectura del hardware.
- Opciones de despliegue: transformers (librería declarada), ModelOpt para la conversión; vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles.
- El aviso del propietario de la ficha indica que el recuento de parámetros no está verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B (google/gemma-4-E2B) | 2.3B efectivos / 5.1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | 4.5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B MoE | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 | Hugging Face |
| pbezerra/gemma-4-E2B-it-NVFP4 | 2.3B efectivos / 5.1B con embeddings (cuantizado NVFP4) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

Comparativa centrada en la familia Gemma 4; no se dispone de datos de benchmarks para comparar empíricamente el rendimiento de esta cuantización frente a alternativas.

## Limitaciones y advertencias

- Es una cuantización NVFP4 de terceros (pbezerra), no un checkpoint oficial de Google DeepMind; la calidad puede degradarse respecto al modelo en precisión completa.
- La cuantización NVFP4 depende de hardware NVIDIA con soporte FP4; puede no ejecutarse en GPUs consumer o en plataformas sin ese soporte.
- Riesgo de alucinación en tareas de razonamiento y generación de código, común a modelos de este tamano.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Idiomas: aunque el modelo base soporta más de 140 idiomas, la información de la ficha indica "no disponibles" como campo explícito; conviene verificar en la model card oficial.
- El aviso del propietario indica que el recuento de parámetros no está verificado; no debe usarse para estimar VRAM ni tamano de pesos.
- Licencia: Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; revisar términos de uso comercial antes de producción.
- No se han publicado resultados de benchmarks para esta variante cuantizada.
- El respiratorio tiene 0 descargas y 0 likes, lo que sugiere falta de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pbezerra/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
