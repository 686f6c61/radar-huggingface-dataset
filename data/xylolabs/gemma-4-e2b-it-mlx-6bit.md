# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

Gemma 4 E2B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada bajo licencia Apache 2.0. Esta ficha concreta describe la versión cuantizada a 6 bits en formato MLX publicada por Xylolabs, que permite ejecutar el modelo de forma eficiente en hardware Apple Silicon mediante el framework MLX. El modelo base procesa entradas de texto, imagen, vídeo y audio (el audio está soportado nativamente en E2B, E4B y 12B) y genera texto como salida.

El modelo está disenado para despliegue en dispositivos de gama alta, portátiles y entornos de borde, con un tamano efectivo de 2.3B parámetros (5.1B incluyendo embeddings) y 35 capas. Incorpora una ventana de contexto de 128K tokens en los modelos pequenos de la familia, razonamiento configurable con modos de pensamiento y soporte nativo de function calling y rol de sistema. La cuantización de Xylolabs reduce el peso a 3.89 GB manteniendo una divergencia KL de 0.015259 frente a la referencia BF16 en WikiText-2, lo que la hace atractiva para inferencia local en Mac.

La relevancia de esta versión radica en que combina las capacidades multimodales y de razonamiento de Gemma 4 con un formato optimizado para Apple Silicon, permitiendo a desarrolladores e investigadores ejecutar un modelo de calidad frontier en portátiles sin GPU dedicada, con una pérdida de fidelidad medida y documentada respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante e atención global intercalada; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 2.3B efectivos (5.1B con embeddings) |
| Parametros activos | no aplica (variante densa; la familia incluye un MoE 26B A4B, pero E2B es denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 6 bits (esta versión); existen variantes MLX de 4 y 8 bits del mismo autor |
| Idiomas soportados | más de 140 idiomas (según la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Gemma 4 E2B emplea una arquitectura transformer densa con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la capa final sea siempre global. Para optimizar memoria en contextos largos, las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El modelo consta de 35 capas y procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio, generando únicamente texto.

La familia Gemma 4 se distribuye en variantes preentrenadas e instruidas (it). El modelo base google/gemma-4-E2B-it es la variante instruida, lo que implica un ajuste posterior a las instrucciones (probablemente con RLHF/DPO, aunque la información proporcionada no detalla la composición exacta del dataset ni el número de tokens de entrenamiento). La versión de Xylolabs es una conversión y cuantización a 6 bits del modelo base mediante MLX, con métricas de fidelidad medidas frente a la referencia BF16.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables.
- Procesamiento multimodal de entrada: texto, imagen (resolución y relación de aspecto variables), vídeo y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y matemáticas, con mejoras notables en benchmarks de coding según la familia.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y de razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol de sistema (system prompt) para conversaciones estructuradas.
- Modo de pensamiento (thinking mode) configurable.
- Conversación multi-turno con contexto de 128K tokens.

## Casos de uso

- Asistente local en portátiles Apple Silicon: el formato MLX de 6 bits (3.89 GB) permite ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada, sin GPU dedicada, ideal para prototipado y demos offline.
- Atención al cliente automatizada: con 128K tokens de contexto, el modelo puede gestionar conversaciones multi-turno extensas y mantener el hilo de casos complejos sin perder información previa.
- Análisis de documentos con imágenes: al aceptar entrada de imagen con resolución y relación de aspecto variables, puede extraer información de capturas, diagramas o formularios en flujos de digitalización.
- Procesamiento de audio en el borde: el soporte nativo de audio en E2B permite transcribir o interpretar notas de voz en aplicaciones locales sin enviar datos a la nube.
- Agentes autónomos con tool calling: la integración nativa de function calling y razonamiento multi-paso lo hace adecuado para orquestar herramientas en pipelines de automatización.
- Generación de código asistida en el editor: con contexto de 128K y mejoras en coding, puede integrarse en asistentes de programación que necesiten ver varios ficheros a la vez.
- Investigación en multimodalidad: investigadores pueden reproducir experimentos con un modelo Apache 2.0 de 2.3B efectivos en hardware de consumo, comparando la versión cuantizada con la referencia BF16.

## Benchmarks y rendimiento

La model card de Xylolabs reporta métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3.89 GB | 0.015259 | 95.86% | 0.013337 | 96.27% | 0.014224 | 95.51% | 6/7 |
| Xylolabs MLX 8-bit | 4.92 GB | 0.011198 | 96.35% | 0.007131 | 97.20% | 0.008520 | 96.82% | no disponible |
| Xylolabs MLX 4-bit | 3.16 GB | 0.074310 | 89.26% | 0.062272 | 91.67% | 0.071292 | 89.96% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3.9 GB solo para los pesos en 6 bits; se recomienda al menos 8 GB de memoria unificada para margen de contexto y overhead.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el formato MLX está optimizado para estos chips. No está pensado para GPU NVIDIA/AMD en este formato.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 8 GB o más; en el ecosistema NVIDIA requeriría conversión a otro formato (GGUF, etc.).
- Opciones de despliegue: MLX (`mlx_lm.generate`), y potencialmente conversión a llama.cpp/Ollama si se generan pesos GGUF, aunque esta versión concreta es MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Gemma 4 E2B (esta versión MLX 6-bit) | 2.3B efectivos (5.1B con embeddings) | 128K | Apache 2.0 | safetensors MLX | Multimodal (texto, imagen, vídeo, audio) |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Apache 2.0 | safetensors | Misma familia, mayor tamano y capacidades |
| Gemma 4 12B Unified | 11.95B | 256K | Apache 2.0 | safetensors | Contexto mayor, sin audio nativo según la tabla |
| Xylolabs MLX 4-bit (misma familia) | 2.3B efectivos | 128K | Apache 2.0 | safetensors MLX | Menor tamano (3.16 GB) pero mayor pérdida de fidelidad (KL 0.074) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como modelo entrenado con datos web, es probable que herede sesgos, pero no se detallan.
- Riesgo de alucinación: inherente a los modelos generativos; no se reportan medidas específicas de mitigación en la información disponible.
- Limitaciones de contexto o idioma: el contexto es de 128K tokens, menor que los 256K de los modelos medianos de la familia; aunque soporta más de 140 idiomas, el rendimiento por idioma no está cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de la licencia de Gemma 4 de Google y la licencia del modelo base.
- Caveat para producción: esta es una cuantización de 6 bits; la fidelidad medida (KL 0.015 en WikiText-2, top-1 95.86%) implica una pérdida no nula respecto a BF16, aceptable para muchas aplicaciones pero a validar en tareas críticas.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos habría que usar el modelo base o generar otras cuantizaciones.
- El recuento de parámetros no está verificado según la información de Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
