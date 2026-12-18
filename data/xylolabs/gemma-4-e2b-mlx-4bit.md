# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-4bit` es una cuantización en 4 bits, en formato MLX, del modelo `google/gemma-4-E2B` de Google DeepMind. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts y está diseñada para despliegue en dispositivos locales, desde móviles hasta estaciones de trabajo. La variante E2B es el modelo más pequeño de la familia, con 2,3B parámetros efectivos (5,1B incluyendo embeddings) y una ventana de contexto de 128K tokens.

Esta conversión concreta está pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon. A diferencia del modelo original, que es multimodal (texto, imagen y audio), esta versión elimina las torres de visión y audio y conserva únicamente los pesos de texto. El repositorio ocupa 3,2 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones locales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en un portátil o un Mac con memoria unificada, manteniendo una calidad cercana al modelo en BF16 según las métricas publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + atención global) |
| Parametros totales | 2,3B efectivos (5,1B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponible en la ficha del repositorio; el modelo base declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura transformer densa con 35 capas y un mecanismo de atención híbrido que intercala atención local con ventana deslizante de 512 tokens y atención global completa, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario tiene 262.000 tokens.

El modelo original es multimodal (texto, imagen y audio), pero esta conversión MLX omite las torres de visión y audio, conservando solo los pesos de texto. La cuantización a 4 bits se realizó con herramientas de MLX y el autor publica métricas de degradación frente a los pesos BF16 del modelo base. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo conversacional y de completado.
- Razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Generación de código y soporte para tareas de programación.
- Soporte nativo de function calling y de rol `system` en el prompt.
- Capacidades agénticas y de razonamiento multi-paso.
- Multilingüe (más de 140 idiomas según el modelo base).
- Sin capacidades de visión ni audio en esta conversión concreta (las torres fueron eliminadas).

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse con `mlx-lm` en un Mac con Apple Silicon para generar respuestas conversacionales sin conexión, aprovechando la ventana de 128K tokens para mantener contexto de conversaciones largas.
- Generación de código en el editor: integrado en flujos de autocompletado o revisión de código local, con soporte de function calling para invocar herramientas del entorno de desarrollo.
- Agentes autónomos de escritorio: el soporte de rol `system` y de razonamiento multi-paso permite construir agentes que planifican y ejecutan tareas locales con llamadas a funciones.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer información de contratos, informes o transcripciones extensas sin dividir el texto en fragmentos.
- Chatbot de atención al cliente en dispositivos: al ejecutarse localmente, se puede desplegar en entornos con requisitos de privacidad elevados, manteniendo conversaciones multi-turno con contexto extenso.
- Prototipado rápido de aplicaciones MLX: sirve como modelo de referencia para desarrolladores que quieren validar pipelines de inferencia en Apple Silicon antes de escalar a modelos mayores de la familia Gemma 4.
- Traducción y tareas multilingües: el soporte de más de 140 idiomas del modelo base permite tareas de traducción o generación multilingüe en local.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente a los pesos MLX BF16 del modelo base, usando WikiText-2 y un conjunto held-out:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,160 GB | 0,027355 | 92,676% | 0,025299 | 93,069% | 6/7 |
| Xylolabs MLX 8-bit | 4,918266 GB | 0,002446 | 97,441% | 0,002459 | 97,902% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,2 GB en disco; en inferencia se necesita aproximadamente esa cantidad más el overhead de KV cache, que crece con la longitud de contexto.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No está pensado para GPUs NVIDIA, ya que el formato MLX es específico de Apple.
- Cabe en consumer hardware: sí, en Mac con al menos 8 GB de memoria unificada para contextos cortos; se recomienda 16 GB o más para contextos largos.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 o superior según la model card), con el comando `mlx_lm.generate`. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren otros formatos de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | MLX 4-bit | Hugging Face |
| Xylolabs/gemma-4-E2B-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | MLX 8-bit | Hugging Face |
| google/gemma-4-E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | BF16 (original) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Esta conversión elimina las torres de visión y audio: no puede procesar imágenes ni audio, solo texto.
- La cuantización a 4 bits introduce una degradación medible frente a BF16 (KL de 0,027 en WikiText-2 y top-1 del 92,676%), superior a la de la variante 8-bit.
- El formato MLX es específico de Apple Silicon; no es portable a GPUs NVIDIA ni a otros runtimes sin reconversión.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se han publicado análisis específicos de sesgos para esta cuantización.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del uso de modelos derivados en producción.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; el dato de 2,3B efectivos proviene de la model card del modelo base.
- No se dispone de información sobre el rendimiento en tareas específicas (código, matemáticas, razonamiento) para esta cuantización concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
