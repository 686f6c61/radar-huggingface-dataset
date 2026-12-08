# Xylolabs/gemma-4-12B-MLX-6bit

## Resumen

Gemma 4 12B es un modelo multimodal de Google DeepMind que forma parte de la familia Gemma 4, publicada bajo licencia Apache 2.0. El modelo original procesa texto, imagen, video y audio de forma nativa sin necesidad de encoders separados (arquitectura encoder-free), y genera salida de texto. Esta ficha concreta describe la cuantización de 6 bits en formato MLX publicada por Xylolabs, pensada para ejecución local en hardware Apple Silicon mediante la librería MLX.

El modelo base cuenta con 11.907.350.272 parámetros (aproximadamente 11,9 mil millones) en una arquitectura densa, con una ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. Incorpora modos de razonamiento configurables, soporte nativo de function calling y rol de sistema, lo que lo sitúa como una opción orientada a agentes autónomos y flujos de trabajo con herramientas.

La relevancia de esta versión cuantizada radica en que reduce el peso a 10,11 GB manteniendo una divergencia KL de 0,005160 frente a la referencia BF16 en WikiText-2 y un 96,69% de acuerdo top-1, lo que permite desplegar un modelo multimodal de 12B en equipos de consumo con memoria unificada. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (encoder-free), familia Gemma 4 |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según model card del modelo base) |
| Tipos de cuantizacion | 6 bits (MLX); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | más de 140 (según model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer densa con capacidades multimodales unificadas: procesa texto, imagen (con soporte de relación de aspecto y resolución variables), video y audio de forma nativa, sin encoders externos. La familia Gemma 4 combina variantes densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B); el 12B aquí tratado es la variante densa de tamaño medio. Incorpora modos de pensamiento configurables y soporte nativo del rol de sistema.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. Esta publicación concreta es una conversión y cuantización a 6 bits realizada por Xylolabs sobre el checkpoint `google/gemma-4-12B` (revisión `1a2c77293925`), sin reentrenamiento. Las métricas de fidelidad se midieron contra la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con relación de aspecto y resolución variables.
- Comprensión de video y audio de forma nativa (sin encoders separados).
- Generación de código y capacidades mejoradas en benchmarks de programación según la model card del modelo base.
- Soporte nativo de function calling / tool calling.
- Flujos agénticos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Rol de sistema nativo para conversaciones estructuradas y controlables.
- Salida exclusivamente de texto (la entrada es multimodal).

## Casos de uso

- Asistentes locales multimodales en Mac: el modelo puede procesar capturas de pantalla, imágenes o audio junto con texto en un equipo Apple Silicon, gracias a la cuantización MLX de 6 bits (10,11 GB) y a la ventana de 256K tokens.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con contexto largo y soporte de más de 140 idiomas, adecuado para despliegues multirregionales.
- Generación de código en producción: el soporte nativo de function calling permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias.
- Agentes autónomos con herramientas: el razonamiento multi-paso y el rol de sistema nativo facilitan orquestar agentes que invocan APIs y ejecutan tareas encadenadas.
- Análisis de documentos con imágenes y audio: extracción de información de material mixto (texto, capturas, grabaciones) en flujos de investigación o auditoría.
- Transcripción y resumen de reuniones: al aceptar audio de forma nativa, puede resumir o extraer acciones de grabaciones sin un pipeline separado de ASR.
- Prototipado e investigación en local: la variante de 6 bits permite experimentar con un modelo multimodal de 12B en portátiles sin GPU dedicada, manteniendo un 96,69% de acuerdo top-1 frente a BF16.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por el autor, medidas contra la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| MLX 8-bit | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |
| MLX 4-bit | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| MLX 3-bit | 5,978 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,11 GB de pesos en 6 bits; con overhead de runtime y caché KV para contexto largo, se recomienda un mínimo de 16 GB de memoria unificada, y 24-32 GB para aprovechar ventanas de contexto extensas.
- Hardware objetivo: equipos Apple Silicon (M-series) con MLX; no está pensado para GPUs NVIDIA/AMD en este formato.
- GPU de consumo: cabe en Mac con 16 GB o más de memoria unificada (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra); en 8 GB no es viable.
- Opciones de despliegue: runtime MLX (librería `mlx`); para otros entornos habría que recurrir a las variantes GGUF o a los pesos originales del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-12B-MLX-6bit | 11,9B | 256K | MLX safetensors 6-bit | apache-2.0 | Objeto de esta ficha; 10,11 GB |
| Xylolabs gemma-4-12B-MLX-8bit | 11,9B | 256K | MLX safetensors 8-bit | apache-2.0 | Mayor fidelidad (97,52% top-1), 12,65 GB |
| Xylolabs gemma-4-12B-MLX-4bit | 11,9B | 256K | MLX safetensors 4-bit | apache-2.0 | Menor huella (6,90 GB), 91,54% top-1 |
| google/gemma-4-12B | 11,9B | 256K | safetensors BF16 | apache-2.0 | Modelo base sin cuantizar; referencia de fidelidad |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia respecto a BF16 (KL de 0,005160 en WikiText-2), con una pérdida de acuerdo top-1 de en torno al 3,3%; en tareas sensibles a la precisión conviene evaluar la variante de 8 bits.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada; deben asumirse los del modelo base.
- El repositorio no registra descargas ni interacciones, por lo que no hay validación comunitaria de la conversión.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversión.
- Aunque la licencia es apache-2.0, conviene revisar los términos del modelo base y las condiciones de uso de Google para Gemma antes de un despliegue comercial.
- El contexto de 256K exige memoria adicional para la caché KV; en equipos de 16 GB el contexto práctico será mucho menor.
- No se dispone de información sobre latencia, throughput ni robustez en producción para esta cuantización concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit/blob/main/BENCHMARKS.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
