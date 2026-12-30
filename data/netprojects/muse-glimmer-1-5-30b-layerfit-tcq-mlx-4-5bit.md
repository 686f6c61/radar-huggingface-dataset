# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit

## Resumen
Muse Glimmer 1.5 30B LayerFit TCQ MLX 4.5bit es una compilación cuantizada a 4,5 bits del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects en Hugging Face para su ejecución en Macs con Apple Silicon mediante MLX. El modelo original está orientado a programación y flujos de agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millón de tokens, e incluye capacidades de visión y de llamada a herramientas.

Esta compilación concreta aplica cuantización TCQ (trellis-coded quantization) combinada con el método LayerFit, que codifica los pesos por grupos en lugar de uno a uno para mantenerse más cerca del modelo original a bajo número de bits. Ocupa 17,4 GB en disco, el mismo tamaño que la variante LayerFit de 4 bits, pero con un KL de 0,011 frente a 0,037 en las respuestas propias del modelo (y 0,045 frente a 0,086 en documentos), y una puntuación de 194/200 en GSM8K.

La relevancia práctica es que permite ejecutar un modelo de 30B de parámetros con visión y tool calling en un Mac con 32 GB o más de memoria unificada, sacrificando muy poco respecto al modelo en BF16, algo impensable con los pesos originales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B), con torre de visión y decodificador personalizado incluido en el repositorio |
| Parametros totales | 30B (según el modelo base; el recuento del repositorio no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 millón de tokens (según la model card del build) |
| Tipos de cuantizacion | 4,5 bits con TCQ (trellis-coded quantization) y LayerFit; existen builds de 2, 2,5, 3, 3,5, 4, 5, 6 y 8 bits, con y sin TCQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (custom_code) |

## Arquitectura y entrenamiento
El modelo subyacente, Muse-Glimmer-1.5-30B de Meta, es un transformer denso de 30B de parámetros diseñado para tareas de código y agentes, con una ventana de contexto de 1M de tokens y razonamiento de esfuerzo configurable (reasoning effort ajustable). La compilación incluye una torre de visión para entrada de imagen (pipeline image-text-to-text) y soporte de llamada a herramientas.

Este repositorio es un artefacto de cuantización, no de entrenamiento. Aplica LayerFit con cuantización TCQ, en la que los pesos se codifican conjuntamente mediante un retículo (trellis) en lugar de forma independiente, lo que reduce la degradación respecto al modelo BF16. Los datos de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Los pesos se presentan en formato MLX safetensors con código personalizado (decodificador incluido), lo que exige activar `--trust-remote-code` en MLX-VLM o la opción Trust Remote Code en oMLX.

## Capacidades
- Generación de texto conversacional en formato image-text-to-text (incluye entrada de imagen).
- Razonamiento con esfuerzo ajustable (reasoning effort configurable).
- Programación y tareas de ingeniería de software como dominio principal del modelo base.
- Llamada a herramientas (tool calling / function calling).
- Flujos de agentes y razonamiento multi-paso.
- Atención a documentos largos gracias a la ventana de 1M de tokens.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades de visión vía torre de visión; en builds text-only se usa un add-on de visión de 1,7 GB.

## Casos de uso
- Asistente de programación en local: usar el modelo en MLX-VLM para completar, revisar y refactorizar código con tool calling, sin salir del Mac y sin depender de servicios en la nube.
- Agente autónomo multi-paso: integrar el modelo como planificador en flujos con llamada a herramientas (búsqueda, ejecución de comandos, consultas a APIs) aprovechando el razonamiento ajustable y el soporte de agentes.
- Análisis de documentos extensos: resumir o extraer información de manuales y bases de código de cientos de miles de tokens gracias a la ventana de 1M.
- Procesamiento de imágenes con texto: clasificar capturas, leer diagramas o extraer texto de imágenes en MLX-VLM (o con el add-on de visión en builds text-only).
- Atención al cliente en local: conversaciones multi-turno con contexto largo en un Mac de escritorio u oficina, con licencia Apache 2.0 para uso comercial.
- Evaluación offline en investigación: reproducir experimentos de cuantización comparando este build de 4,5 bits frente a 4, 5 y 6 bits con las métricas de KL y GSM8K publicadas.
- Despliegue en portátiles Apple: ejecutar un 30B con memoria unificada de 32 GB o más, aprovechando los 19,4 GB de pico medidos en las pruebas del autor.

## Benchmarks y rendimiento
| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| **4,5-bit LayerFit TCQ (este build)** | 17,4 GB | 97,0 % | 92,7 % | 0,011 | 0,045 | 194/200 | 19,4 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3,5-bit LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |
| 2,5-bit LayerFit TCQ, solo texto | 9,1 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 10,7 GB |
| 2-bit LayerFit TCQ, solo texto | 7,5 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 9,1 GB |
| 4-bit, pesos INT4 propios de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,053 | 0,133 | 194/200 | 17,9 GB |

Las medidas se realizaron en un MacBook Pro M5 Max (128 GB) en diciembre de 2026, comparando contra la versión BF16 de Meta ejecutada en MLX. Las "respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; los "documentos" son 13.845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados para construir este build. Menor KL indica mayor fidelidad. GSM8K se evaluó con decodificación greedy y respuesta directa sin razonamiento privado. El autor indica además la disponibilidad de QuantMark (210 filas públicas), pero los datos completos no están en la información disponible.

Rendimiento de velocidad en el mismo equipo: aproximadamente 24 tokens por segundo de generación y unos 910 tokens por segundo en lectura de prompts de 512 tokens, con mlx-vlm 0.8.6 y sin drafter; la variante 4-bit LayerFit TCQ ronda los 28 tokens por segundo.

## Requisitos de hardware
- VRAM/memoria: 19,4 GB de pico medidos en las pruebas del autor; la model card recomienda Macs con 32 GB o más de memoria unificada.
- GPU compatibles: Apple Silicon con MLX (M chips). No funciona en tarjetas NVIDIA, AMD, ni en LM Studio, Ollama o llama.cpp; para esos entornos el autor remite a los ficheros GGUF publicados.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon; no en GPUs de consumo NVIDIA con cuantización MLX.
- Opciones de despliegue: MLX-VLM (con `--trust-remote-code`) y oMLX (con Trust Remote Code). Existen builds text-only ejecutables en mlx-lm, y un add-on de visión de 1,7 GB.
- Latencia y throughput: ~24 tok/s de generación y ~910 tok/s de lectura de prompt de 512 tokens en un MacBook Pro M5 Max (128 GB) con mlx-vlm 0.8.6.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento cuantizado (métricas del build) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (4,5-bit LayerFit TCQ) | 30B, 17,4 GB | 1M tokens | 97,0 % de coincidencia token, KL 0,011 (propios); 194/200 GSM8K | Apache 2.0 | Apple Silicon, MLX-VLM/oMLX |
| Muse-Glimmer-1.5-30B 4-bit LayerFit (sin TCQ) | 30B, 17,4 GB | 1M tokens | 94,0 % de coincidencia token, KL 0,037; 193/200 GSM8K | Apache 2.0 | Apple Silicon, MLX sin código extra |
| Muse-Glimmer-1.5-30B 5-bit LayerFit | 30B, 20,9 GB | 1M tokens | 97,1 % de coincidencia token, KL 0,009; 193/200 GSM8K | Apache 2.0 | Apple Silicon, MLX sin código extra |
| Muse-Glimmer-1.5-30B 4-bit INT4 de Meta | 30B, 16,5 GB | 1M tokens | 93,3 % de coincidencia token, KL 0,053; 194/200 GSM8K | Apache 2.0 | Apple Silicon, MLX |

No hay modelos comparables de distinto fabricante con datos publicados en la información disponible.

## Limitaciones y advertencias
- Solo funciona en Apple Silicon con MLX (MLX-VLM u oMLX); no es compatible con NVIDIA/AMD, LM Studio, Ollama ni llama.cpp.
- Requiere activar `--trust-remote-code` o Trust Remote Code, porque incluye decodificador personalizado, lo que implica ejecutar código no auditado por el usuario.
- La cuantización a 4,5 bits reduce la fidelidad: KL de 0,011 en respuestas propias y 0,045 en documentos, con un 92,7 % de coincidencia de token en estos últimos; puede haber degradación en tareas sensibles.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 30B procede del modelo base, no de un análisis de los pesos.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente a modelos generativos de este tamaño, sin datos específicos publicados.
- Sesgos conocidos: no se publican análisis de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero aplica al artefacto de cuantización y al modelo base; conviene verificar los términos del modelo original de Meta.
- Los builds text-only omiten la torre de visión salvo que se cargue el add-on de visión de 1,7 GB.
- Los datos de velocidad y calidad se midieron en un único equipo (M5 Max, 128 GB) en diciembre de 2026; en máquinas con menos memoria el rendimiento puede variar significativamente.

## Enlaces
- Repositorio del build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ficheros GGUF del autor: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build de 8 bits: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build de 6 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build de 5 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build de 4 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build de 4 bits LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build de 3,5 bits LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build de 3 bits LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build de 3 bits LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build de 2,5 bits LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build de 2 bits LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Builds text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text y https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark: https://kindlingai.github.io/quantmark/models/mu (enlace parcialmente truncado en la información disponible)
