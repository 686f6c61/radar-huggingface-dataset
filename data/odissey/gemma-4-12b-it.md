# odissey/gemma-4-12B-it

## Resumen

Gemma 4 12B Unified es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, distribuido en Hugging Face a través del repositorio `odissey/gemma-4-12B-it`. Se trata de un fine-tune de instrucciones del modelo base `google/gemma-4-12B`, con 11.959.730.224 parámetros reales (11,95B) y un tamaño de repositorio de 24 GB en formato safetensors. Forma parte de la familia Gemma 4, que incluye variantes densas (E2B, E4B, 12B, 31B) y una variante MoE (26B A4B).

La característica diferencial del 12B Unified es su arquitectura sin codificadores (encoder-free): a diferencia de otros modelos de la familia que emplean codificadores dedicados de visión y audio, este proyecta directamente parches de imagen y formas de onda de audio al espacio de embeddings del LLM mediante capas lineales ligeras. Esto reduce la latencia multimodal y permite afinar todo el modelo en una sola pasada, con un tamaño de despliegue adecuado para GPUs de consumo y ejecución local.

El modelo maneja entradas de texto, imagen, audio y vídeo, genera salida de texto, soporta una ventana de contexto de 256K tokens y mantiene soporte multilingüe en más de 140 idiomas. Incorpora modos de razonamiento configurables (thinking), soporte nativo del rol `system`, function calling y capacidades agénticas mejoradas, lo que lo posiciona como una opción relevante para despliegues locales con requisitos multimodales y de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, encoder-free, con atención híbrida (sliding window local + atención global) |
| Parametros totales | 11.959.730.224 (11,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; se asume compatibilidad con cuantización estándar vía transformers, pero no se detalla) |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 48 |
| Ventana deslizante | 1024 tokens |
| Vocabulario | 262K tokens |
| Modalidades de entrada | Texto, imagen, audio, vídeo |
| Modalidad de salida | Texto |
| Codificadores multimodales | Ninguno (encoder-free; proyección lineal directa al espacio de embeddings) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only densa de 48 capas con atención híbrida: intercala capas de atención local con ventana deslizante de 1024 tokens y capas de atención global, garantizando que la capa final sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan claves y valores unificados (unified Keys and Values) y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens.

La innovación central es la arquitectura encoder-free: en lugar de usar codificadores separados de visión (~550M en el 31B) y audio (~300M en E2B/E4B), el 12B Unified proyecta parches de imagen en bruto y formas de onda de audio directamente al espacio de embeddings del LLM mediante capas lineales ligeras. Esto permite que todas las modalidades fluyan por un único transformer decoder-only, reduciendo la latencia multimodal y habilitando el fine-tuning completo del modelo en una sola pasada. El modelo base es `google/gemma-4-12B`, y este repositorio corresponde a la variante instruction-tuned. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (thinking) configurables.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa (sin codificador separado) y de vídeo.
- Generación de código y capacidades agénticas mejoradas según la model card.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Procesamiento de contexto largo de hasta 256K tokens.
- Pipeline `any-to-any` (entrada multimodal, salida de texto).

## Casos de uso

- Asistencia multimodal local: el modelo procesa imagen, audio y texto en un único decoder sin codificadores externos, lo que permite desplegar un asistente que interpreta capturas de pantalla, notas de voz y texto en una sola GPU de consumo, con menor latencia al eliminar las etapas de codificación separadas.
- Atención al cliente automatizada: con 256K tokens de contexto puede gestionar conversaciones multi-turno extensas y mantener el hilo de historiales largos, además de usar el rol `system` para imponer políticas de respuesta y tono.
- Agentes autónomos con tool calling: la combinación de function calling nativo, razonamiento multi-paso y contexto largo permite construir agentes que encadenan llamadas a APIs, consultan documentación y ejecutan tareas de varios pasos.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y explicación de errores, con soporte de tool calling para invocar linters o ejecutores de tests.
- Análisis de documentos y vídeo: al aceptar imagen y vídeo con resolución variable, es adecuado para extraer información de capturas, diagramas y fotogramas de vídeo dentro de flujos de trabajo documentales.
- Transcripción y análisis de audio: el soporte nativo de audio permite construir pipelines de resumen de reuniones o análisis de notas de voz sin un modelo ASR separado, reduciendo la complejidad del sistema.
- Despliegue en el borde y estaciones de trabajo: con 11,95B parámetros y arquitectura encoder-free, encaja en estaciones de trabajo con una sola GPU de gama alta o en portátiles con GPU de consumo mediante cuantización.
- Razonamiento con contexto largo: tareas de análisis de repositorios completos o corpus extensos gracias a la ventana de 256K tokens y a la atención híbrida que controla el coste de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para los pesos (11,95B parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 12-13 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: en torno a 7-8 GB para pesos, más overhead; el contexto de 256K puede incrementar notablemente la memoria de la caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 con cuantización; en GPUs de 16 GB o menos probablemente requiera cuantización de 4 bits y contextos reducidos.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este) | 11,95B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | Encoder-free, 48 capas, ventana deslizante 1024 |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | 60 capas, codificador de visión ~550M, sin audio |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | 42 capas, codificadores de visión y audio, orientado a dispositivo |
| Gemma 4 26B A4B MoE | 26B (MoE) | No disponible | No disponible | Apache 2.0 | Variante MoE de la familia |

La información proporcionada no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparativa se limita a parámetros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks en la información disponible, por lo que el rendimiento real frente a modelos de tamaño similar no está verificado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; se recomienda evaluar sesgos por idioma y modalidad antes de producción.
- El contexto de 256K tokens implica un coste elevado de memoria de caché KV; en GPUs de consumo puede obligar a reducir la ventana efectiva.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 (`gemma_4_license`); conviene verificar los términos exactos para uso comercial.
- El repositorio pertenece a un autor tercero (`odissey`) y no a la organización oficial de Google; es un fine-tune de instrucciones, no el modelo base oficial, y cuenta con 0 descargas y 0 likes en el momento de la consulta, lo que dificulta validar su calidad.
- No se dispone de información sobre el dataset de fine-tuning ni sobre el proceso de alineación (RLHF/DPO) empleado en este repositorio concreto.
- La arquitectura encoder-free puede limitar el rendimiento en tareas multimodales muy especializadas frente a modelos con codificadores dedicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/odissey/gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
