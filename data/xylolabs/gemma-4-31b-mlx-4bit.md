# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-4bit` es una cuantización a 4 bits en formato MLX del modelo multimodal `google/gemma-4-31B`, publicada por Xylolabs para su uso con la librería `mlx-lm` de Apple. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y MoE, soporta entrada de texto e imagen y se distribuye con licencia Apache 2.0.

El pack cuantizado ocupa 17,8 GB en disco y está orientado a Macs con Apple Silicon (unified memory), donde permite ejecutar un modelo de 31B de parámetros con una degradación medida de la calidad frente a los pesos BF16 originales: KL de 0,0313 sobre WikiText-2 y un 93,3 % de acuerdo top-1 con BF16 en el conjunto de validación. La ficha se centra en esta variante cuantizada; los datos de arquitectura y entrenamiento provienen de la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), familia Gemma 4; variante densa o MoE no especificada para el 31B en la información disponible |
| Parametros totales | 31B (según denominación del modelo base); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card cuantizada); el modelo base anuncia hasta 256K en modelos medios |
| Tipos de cuantizacion | 4-bit (esta variante) y 8-bit (variante hermana `Xylolabs/gemma-4-31B-MLX-8bit`) |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`), repo de 17,8 GB |

## Arquitectura y entrenamiento

El modelo base, Gemma 4, es una familia de modelos abiertos de Google DeepMind con variantes densas y Mixture-of-Experts, multimodal en entrada (texto e imagen con soporte de relación de aspecto y resolución variable; vídeo y audio en los modelos E2B, E4B y 12B) y salida de texto. Incluye modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y function calling nativo. El informe técnico está referenciado como arXiv 2607.02770.

La variante aquí descrita es una cuantización post-entrenamiento a 4 bits realizada por Xylolabs con su pipeline `tensix-bfp-gptq`. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La model card cuantizada documenta una actualización de los pesos 4-bit el 2026-12-02 que redujo la KL held-out de 0,0749 a 0,0327.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Comprensión de imágenes (image-text-to-text) en el modelo base; la model card de la cuantización indica que los pesos publicados son "text-only MLX weights", por lo que la capacidad de visión en esta variante MLX no está confirmada.
- Generación de código y matemáticas, con mejoras notables en benchmarks de código según la model card del modelo base.
- Function calling y tool calling nativos.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx-lm` en un Mac Studio o MacBook con Apple Silicon y 32 GB o más de memoria unificada, aprovechando los 17,7 GB de pesos 4-bit para tener un modelo de 31B completamente local sin conexión.
- Generación de código en el portátil: usar el modelo como copiloto de programación offline en entornos con requisitos de privacidad, apoyándose en su soporte de function calling y su rendimiento en benchmarks de código.
- Agentes autónomos locales: construir flujos agénticos con razonamiento multi-paso y tool calling en una máquina Apple, sin depender de APIs externas.
- Procesamiento de documentos largos: aprovechar la ventana de contexto de 32K documentada para la variante cuantizada en resúmenes, extracción de información y análisis de informes.
- Atención al cliente multilingüe: desplegar un chatbot en más de 140 idiomas con el rol `system` para definir el comportamiento y el tono.
- Prototipado e investigación: evaluar el comportamiento de Gemma 4 31B en un entorno de desarrollo MLX antes de pasar a pesos BF16 o a infraestructura GPU, con una pérdida de calidad acotada (93,3 % de acuerdo top-1 con BF16).
- Educación y análisis de textos: resolución de problemas matemáticos y explicaciones razonadas con el modo de pensamiento activado.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente a los pesos MLX BF16 del modelo base:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Raw chat KL | Raw chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,735 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |
| Xylolabs MLX 8-bit | 32,600 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 17,7 GB de pesos 4-bit; la model card recomienda 36 GB o más de memoria unificada en Apple Silicon para contexto de 32K.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU) con 36-48 GB para la variante 4-bit; Mac Studio M5 Max o M5 Ultra con 64 GB o más para la variante 8-bit.
- No cabe en GPU consumer convencionales con poca VRAM (por debajo de ~24 GB); está pensado para Apple Silicon, no para CUDA.
- Despliegue: `mlx-lm` (versión 0.32.2 según la model card); no se mencionan opciones vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-4bit | 31B | 32K (documentado para esta variante) | Apache 2.0 | MLX 4-bit | 17,7 GB; 93,3 % top-1 vs BF16 |
| Xylolabs/gemma-4-31B-MLX-8bit | 31B | 32K | Apache 2.0 | MLX 8-bit | 32,6 GB; 98,0 % top-1 vs BF16 |
| google/gemma-4-31B | 31B | Hasta 256K (modelos medios de la familia) | Apache 2.0 | Safetensors BF16 | Modelo base sin cuantizar |

No se dispone de datos de otros modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: KL de ~0,031 y ~93 % de acuerdo top-1 con BF16; puede afectar a tareas sensibles a precisión (matemáticas, código).
- La model card indica que estos son pesos "text-only" de un modelo base multimodal, por lo que la capacidad de visión no está garantizada en esta variante.
- La lista de idiomas concretos no está disponible; el soporte de 140 idiomas proviene del modelo base.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Riesgo de alucinación inherente a los LLM; no se publican tasas de alucinación.
- Restricciones de licencia: Apache 2.0 permite uso comercial; consultar el archivo NOTICE para las modificaciones de la cuantización.
- El alcance del recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.
- El contexto documentado para esta variante es 32K, inferior al máximo de 256K anunciado para los modelos medios de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-4bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
