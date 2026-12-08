# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

Gemma 4 E4B IT es un modelo multimodal de Google DeepMind, aquí distribuido en su variante cuantizada a 6 bits en formato MLX por Xylolabs. Se trata de un modelo denso de 4.500 millones de parámetros efectivos (7.463.013.376 parámetros reales según los pesos safetensors, incluyendo embeddings) que procesa texto e imagen como entrada y genera texto como salida, con soporte nativo de audio en la familia E2B/E4B/12B. Forma parte de la familia Gemma 4, publicada en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) bajo licencia Apache 2.0.

El modelo está disenado para ejecución local eficiente en portátiles y dispositivos móviles, con una ventana de contexto de 128K tokens para los modelos pequenos de la familia y soporte de más de 140 idiomas. Incorpora modos de razonamiento configurables, soporte nativo de function calling, soporte del rol `system` y una arquitectura de atención híbrida que intercala atención local de ventana deslizante con atención global completa.

Esta release concreta de Xylolabs es relevante porque ofrece los pesos originales de Google convertidos y cuantizados a 6 bits para el runtime MLX de Apple, con métricas de fidelidad frente a la referencia BF16 en GPU completa. El resultado es un paquete de 6,28 GB que mantiene un 95,60% de acuerdo top-1 en WikiText-2 y un 96,78% en el conjunto de chat, lo que lo hace práctico para despliegue en hardware Apple Silicon con pérdida de calidad muy contenida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (ventana deslizante local + global completa), p-RoPE y Keys/Values unificadas en capas globales |
| Parámetros totales | 7.463.013.376 (4,5B efectivos según la model card del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantización | 6 bits (esta release); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base); no se detalla lista en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante y capas de atención global completa, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales utilizan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). Esta combinación busca el coste computacional y de memoria de un modelo ligero sin renunciar a la capacidad de modelar dependencias de largo alcance.

La familia Gemma 4 se distribuye en variantes preentrenadas e instruidas (IT). La model card del modelo base menciona modos de razonamiento configurables, soporte nativo de function calling y del rol `system`, así como mejoras notables en benchmarks de código y capacidades agénticas. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Esta release concreta de Xylolabs no modifica la arquitectura: solo convierte los pesos a MLX y los cuantiza a 6 bits, midiendo la divergencia KL frente a la referencia BF16 en GPU completa (control de auto-KL de 0,000000).

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (thinking) configurables.
- Procesamiento de imagen con soporte de relación de aspecto y resolución variables.
- Procesamiento de vídeo y audio (el audio está soportado de forma nativa en E2B, E4B y 12B).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Ejecución eficiente en dispositivo (laptops y móviles) gracias al tamano reducido del modelo.

## Casos de uso

- Asistente local en portátil Apple Silicon: con 6,28 GB de pesos en MLX, el modelo cabe en la memoria unificada de un MacBook con 16 GB y permite conversaciones multi-turno con contexto de hasta 128K tokens sin conexión a la nube.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en local.
- Automatización de atención al cliente: el soporte nativo del rol `system` y de function calling permite definir políticas de respuesta y conectar el modelo a APIs internas para resolver consultas de primer nivel.
- Generación de código en pipelines de desarrollo: sus capacidades de código y tool calling permiten integrarlo en asistentes de IDE o scripts de CI/CD que generan, revisan o completan fragmentos de código.
- Transcripción y comprensión de audio en local: la familia E4B soporta audio de forma nativa, lo que habilita resúmenes de reuniones o notas de voz procesadas en el dispositivo.
- Agentes autónomos de investigación: el razonamiento multi-paso y los modos de pensamiento configurables permiten encadenar búsquedas, llamadas a herramientas y síntesis de resultados en flujos agénticos.
- Prototipado multimodal en investigación: al ser Apache 2.0 y ejecutable en MLX, sirve para experimentar con modelos multimodales sin costes de API ni restricciones de uso comercial.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por Xylolabs, medidas frente a la referencia BF16 en GPU completa:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 6,28 GB | 0,012042 | 95,60% | 0,006540 | 96,78% | 0,009959 | 95,45% | 7/7 |
| MLX 8-bit | 7,93 GB | 0,007859 | 96,41% | 0,007557 | 97,24% | 0,006249 | 96,75% | no disponible |
| MLX 4-bit | 5,28 GB | 0,040110 | 91,70% | 0,029162 | 93,96% | 0,036326 | 91,98% | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: 6,28 GB de pesos en 6 bits; con overhead de runtime MLX, se recomienda al menos 8-10 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y superiores) por el uso del runtime MLX; no es compatible directamente con CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada. En el ecosistema NVIDIA requeriría conversión a otro formato (GGUF, safetensors estándar).
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm) es el runtime nativo de esta release. Para otros entornos habría que usar los pesos originales de google/gemma-4-E4B-it con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B IT MLX 6-bit (esta) | 7,46B reales (4,5B efectivos) | 128K | Apache 2.0 | MLX safetensors | Cuantización 6-bit para Apple Silicon |
| Gemma 4 E4B IT MLX 8-bit | 7,46B reales | 128K | Apache 2.0 | MLX safetensors | Mayor fidelidad (96,41% top-1 WikiText-2), 7,93 GB |
| Gemma 4 E4B IT MLX 4-bit | 7,46B reales | 128K | Apache 2.0 | MLX safetensors | Menor tamano (5,28 GB), menor fidelidad (91,70% top-1) |
| google/gemma-4-E4B-it (original) | 7,46B reales | 128K | Apache 2.0 | safetensors | Pesos BF16 de referencia, requiere más memoria |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Esta release está atada al runtime MLX; no es portable directamente a ecosistemas CUDA o ROCm sin conversión de formato.
- La cuantización a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,012042 en WikiText-2), aceptable pero no nula; para aplicaciones sensibles a la fidelidad exacta conviene evaluar la variante 8-bit.
- No se detallan en la información disponible los sesgos conocidos del modelo base ni las evaluaciones de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas específicas para esta variante.
- El soporte de audio se menciona para la familia E2B/E4B/12B, pero no se confirma explícitamente su disponibilidad en esta cuantización concreta.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base de Google y las notas de licencia de Gemma para uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una release reciente (diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
