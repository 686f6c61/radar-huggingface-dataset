# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Gemma 4 31B IT MLX 6-bit es una conversión cuantizada a 6 bits del modelo instructivo google/gemma-4-31B-it, publicada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo base forma parte de la familia Gemma 4 de Google DeepMind, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto e imagen y ventanas de contexto de hasta 256K tokens en los modelos medios.

Este repositorio concreto contiene pesos solo de texto convertidos y cuantizados, con un tamaño de 24,94 GB y una pérdida de fidelidad medida frente a BF16 de KL 0,007726 y una concordancia top-1 del 97,676%. Está pensado para ejecutar el modelo en Mac con memoria unificada de 48 GB (por ejemplo, Mac Studio M5 Max de 40 núcleos GPU), ofreciendo un equilibrio entre precisión y huella de memoria.

Su relevancia radica en que permite desplegar localmente un modelo de 31B con capacidades de razonamiento configurable, soporte de llamadas a funciones y contexto de 96K en este formato de 6 bits, sin depender de GPUs dedicadas. La licencia Apache 2.0 facilita su uso comercial y su integración en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 31B (denso o MoE no especificado para esta variante); conversión MLX solo de texto |
| Parametros totales | 31B (según la nomenclatura de google/gemma-4-31B-it; no verificado en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 96K tokens en la configuración recomendada para 48 GB de memoria unificada; hasta 128K-256K según hardware con la variante 8-bit |
| Tipos de cuantizacion | 6 bits por peso (con OBS y reconstrucción por bloques); también existen versiones de 3, 4 y 8 bits de Xylolabs |
| Idiomas soportados | Más de 140 idiomas según la documentación de Gemma 4; no se detallan en esta tarjeta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos y está optimizada para tareas de generación de texto, código y razonamiento. Los modelos de esta familia incorporan modos de pensamiento configurables, soporte nativo del rol de sistema y capacidades multimodales (texto, imagen, vídeo y audio en las variantes E2B, E4B y 12B). El modelo base se entrenó con datos no detallados en la información disponible, y se publica en variantes preentrenada e instructiva.

Esta conversión de Xylolabs aplica cuantización a 6 bits mediante OBS (Optimal Brain Surgeon) y reconstrucción por bloques, partiendo de los pesos de google/gemma-4-31B-it en la revisión @842da3794eaa. El proceso produce pesos solo de texto para mlx-lm, manteniendo una concordancia top-1 del 97,676% frente a BF16. No se detallan datos de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Soporte de código y capacidades agénticas mejoradas según la documentación de Gemma 4.
- Llamada a funciones (function calling) nativa y soporte de agentes autónomos, según la descripción de la familia.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas (según la documentación de Gemma 4).
- En el modelo base, entrada multimodal de texto e imagen (con vídeo y audio en otras variantes); esta conversión concreta es solo de texto.
- Longitud de contexto de hasta 256K tokens en el modelo base; en esta versión de 6 bits se recomienda hasta 96K tokens con 48 GB de memoria unificada.

## Casos de uso

- Asistente de código local para desarrolladores en Mac: el modelo puede generar y revisar código con un contexto de hasta 96K tokens en esta cuantización, integrándose mediante mlx-lm en editores y terminales sin enviar datos a la nube.
- Atención al cliente automatizada en entornos privados: gracias al soporte nativo del rol `system` y a conversaciones multi-turno con contexto extenso, se puede desplegar en equipos Apple sin GPU dedicada.
- Agentes autónomos con llamada a funciones: el soporte nativo de function calling del modelo base permite construir flujos multi-paso que invocan herramientas locales (scripts, APIs) desde un Mac Studio.
- Análisis de documentos extensos: con ventana de 96K tokens en este formato y hasta 256K en el modelo base, es adecuado para resumir, extraer información y responder preguntas sobre contratos, informes o código de gran tamaño.
- Razonamiento matemático y técnico en local: los modos de pensamiento configurables permiten activar cadenas de razonamiento más largas para problemas complejos cuando la latencia no es crítica.
- Prototipado de aplicaciones multilingües: el soporte de más de 140 idiomas facilita pruebas de chatbots y traductores en escritorio antes de escalar a servidores.
- Investigación offline con privacidad de datos: la ejecución local con MLX y licencia Apache 2.0 permite experimentar con un modelo de 31B sin costes de API y sin salida de datos.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantización frente a BF16, medidos en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado:

| Variante | Tamaño | KL de plantilla de chat | Concordancia top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| Xylolabs MLX 6-bit (esta) | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 24,9 GB de pesos en 6 bits; la tarjeta recomienda 48 GB de memoria unificada para contexto de hasta 96K tokens.
- GPU recomendadas: Mac Studio M5 Max con GPU de 40 núcleos (48 GB unificados) para la variante de 6 bits; las mediciones de fidelidad se realizaron en NVIDIA H200, aunque esta conversión está orientada a MLX en Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; para 24 GB se recomienda la variante de 3 bits (14,7 GB, contexto de 32K) y para 36 GB la de 4 bits (18,0 GB, 73K).
- Opciones de despliegue: mlx-lm (versión 0.32.2 recomendada por la tarjeta) con `mlx_lm.generate` y `mlx_lm.chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 6-bit | 31B (base) | Hasta 96K en 48 GB (base: 256K) | Apache 2.0 | MLX safetensors | Hugging Face, 578 descargas |
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B (base) | 73K en 36 GB | Apache 2.0 | MLX safetensors | Hugging Face |
| Xylolabs gemma-4-31B-it MLX 8-bit | 31B (base) | 128K-256K en 64-512 GB | Apache 2.0 | MLX safetensors | Hugging Face |
| google/gemma-4-31B-it (BF16) | 31B | Hasta 256K | Apache 2.0 | safetensors | Hugging Face |

No se dispone de datos de otros modelos comparables de 31B en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia frente a BF16 con KL 0,007726 y concordancia top-1 del 97,676%, lo que puede afectar a tareas sensibles a la precisión.
- Esta conversión es solo de texto: no incluye las capacidades de imagen, vídeo o audio del modelo base.
- El contexto práctico recomendado en 6 bits es de 96K tokens con 48 GB de memoria unificada, inferior a los 256K del modelo base.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- Requiere hardware Apple Silicon; no es ejecutable directamente con vLLM, llama.cpp u otros motores estándar sin conversión adicional.
- Aunque la licencia es Apache 2.0, se deben respetar las noticias legales (NOTICE) y las condiciones de la licencia de Gemma referenciadas por Google.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 31B proviene de la nomenclatura del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-6bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
