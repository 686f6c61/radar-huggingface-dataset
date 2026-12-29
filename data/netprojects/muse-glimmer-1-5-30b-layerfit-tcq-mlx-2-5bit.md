# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit

## Resumen
Muse Glimmer 1.5 30B LayerFit TCQ MLX 2.5bit es una cuantización de 2,5 bits del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por netprojects (repo internet-projects/layerfit) para su uso en Macs con Apple Silicon mediante la librería MLX. El modelo base de 30B parámetros está orientado a tareas de código y agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de hasta 1M de tokens, además de capacidades de visión y tool calling.

Esta build concreta ocupa 10,8 GB e incorpora el códec decodificador TCQ (trellis-coded quantization) y LayerFit, técnicas de cuantización que codifican los pesos conjuntamente para reducir la pérdida de calidad respecto a una cuantización convencional independiente. La build está pensada para entornos con recursos limitados: 12,1 GB de memoria pico en las pruebas del autor y 24 GB o más de RAM unificada recomendados, ejecutándose exclusivamente en MLX-VLM (con `--trust-remote-code`) o en oMLX (con Trust Remote Code activado).

La relevancia de esta build está en la compresión: según la tabla comparativa del autor, se acerca a la calidad de la build de 3 bits LayerFit (89,0% de coincidencia de siguiente token en respuestas propias frente a 88,2%, 192/200 en GSM8K frente a 195/200) con 3,1 GB menos de descarga, y obtiene KL de 0,090 con 8,4 GiB de pesos de lenguaje en QuantMark (resultado marcado como Community). No obstante, la licencia Apache 2.0 y el hecho de ser una cuantización no oficial implican que el soporte y la trazabilidad dependen del autor de la build.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) integrado en MLX (custom_code) |
| Parámetros totales | 30B (según el nombre y la descripción del modelo base; recuento de parámetros no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según el modelo base) |
| Tipos de cuantización | 2,5 bits, LayerFit + TCQ (trellis-coded quantization); el repo del autor ofrece builds de 2, 2,5, 3, 3,5, 4, 5, 6 y 8 bits, algunas con variantes text-only |
| Idiomas soportados | No disponibles (el modelo base se describe como multilingüe en documentos, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx` + `safetensors`), 10,8 GB de descarga; requiere `custom_code` (decodificador incluido en el repo) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parámetros con capacidad multimodal (entrada de imagen y texto), orientado a trabajo con código y agentes y con razonamiento de esfuerzo ajustable. Su ventana de contexto alcanza 1M de tokens. No se dispone de detalles de la composición del dataset de entrenamiento, número de tokens, ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

La build cuantizada aplica dos técnicas del proyecto LayerFit: por un lado, LayerFit selecciona y asigna bits por capa; por otro, TCQ agrupa los pesos en una retícula (trellis) y los codifica conjuntamente en vez de uno a uno, lo que reduce el error de cuantización a bajos bits. El repo incluye el decodificador (código personalizado) necesario para descomprimir los pesos en tiempo de carga, por lo que es obligatorio aceptar código remoto en MLX-VLM o en oMLX. El autor midió la fidelidad frente al modelo BF16 de Meta ejecutado en MLX sobre 5.142 tokens de respuestas propias y 13.845 posiciones de documentos no usados en la construcción de la build; la coincidencia del siguiente token es del 89,0% (respuestas propias) y 81,3% (documentos), con KL de 0,131 y 0,207 respectivamente.

## Capacidades
- Generación de texto y razonamiento con esfuerzo ajustable (reasoning effort configurable).
- Generación de código, orientada a tareas de desarrollo y agentes.
- Vision: entrada de imagen en texto (image-text-to-text); las builds text-only requieren el vision add-on de 1,7 GB para imágenes, que se descarga y carga al enviar la primera imagen.
- Tool calling / function calling (etiqueta `tool-calling` y verificación con prompts de tool calls).
- Flujos de agentes y razonamiento multi-paso (modelo descrito para trabajo con agentes; ventana de 1M tokens).
- Conversacional (etiqueta `conversational`) y procesamiento de documentos largos (código, prosa, matemáticas).
- Multilingüe: el autor verificó documentos en varios idiomas, pero no se publica una lista oficial de idiomas.
- Capacidad de reasoning interno controlable; si la model card menciona etiquetas think, se pueden ajustar según el nivel de esfuerzo.

## Casos de uso
- Asistente de programación local en Mac: generación y revisión de código en un entorno privado, aprovechando la cuantización de 2,5 bits para caber en 24 GB de memoria unificada y la ventana de 1M tokens para trabajar sobre repositorios completos.
- Agentes autónomos con tool calling: el modelo soporta llamadas a funciones y razonamiento multi-paso, por lo que puede utilizarse como planificador en agentes que consultan API o herramientas externas desde MLX-VLM.
- Atención al cliente conversacional en local: conversaciones multi-turno con contexto largo para mantener historial extenso, ejecutándose en Apple Silicon sin depender de la nube.
- Procesamiento de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o páginas escaneadas en un flujo MLX-VLM.
- Asistentes de escritorio y apps macOS (oMLX): la build está preparada para oMLX con Trust Remote Code activado, útil como backend local de asistentes de edición o búsqueda.
- Evaluación de cuantizaciones y prototipado de investigación: sirve como punto de partida para estudiar el compromiso calidad/memoria de TCQ frente a cuantizaciones convencionales, con métricas públicas de coincidencia de siguiente token y GSM8K.
- Pruebas de razonamiento reproducible: GSM8K con decodificación greedy y respuesta directa sin razonamiento privado ofrece un baseline verificable para comparar builds.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden a métricas de fidelidad de cuantización frente al BF16 de Meta ejecutado en MLX, más GSM8K (200 preguntas, decodificación greedy, respuesta directa sin razonamiento privado). Se comparan varias builds del mismo modelo:

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |
| **2,5-bit LayerFit TCQ (esta build)** | **10,8 GB** | **89,0%** | **81,3%** | **0,131** | **0,207** | **192/200** | **12,1 GB** |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,260 | 0,322 | 187/200 | 10,6 GB |

En QuantMark (benchmark público de builds de Muse Glimmer, 28 de diciembre de 2026), esta build obtiene KL de 0,090 con 8,4 GiB de pesos de lenguaje, resultado marcado como Community por el autor; su metodología difiere de la tabla anterior, por lo que los valores no son directamente comparables. No se han publicado resultados de benchmarks estándar tipo MMLU o HumanEval en la información disponible.

## Requisitos de hardware
- Memoria: el autor recomienda un Mac con Apple Silicon y 24 GB o más de RAM unificada; la memoria pico medida en sus pruebas es de 12,1 GB, mientras que la build text-only equivalente baja a 10,7 GB.
- GPU: exclusivamente Apple Silicon (medido en MacBook Pro M5 Max de 128 GB). No se ha verificado en otros chips; no funciona en NVIDIA ni AMD.
- Consumer GPU: sí, en el sentido de Apple Silicon doméstico con 24 GB o más; no compatible con GPUs NVIDIA/AMD convencionales ni con LM Studio, Ollama o llama.cpp (para esos entornos el autor remite a sus ficheros GGUF).
- Despliegue: MLX-VLM (>=0.8.6) con `--trust-remote-code`, oMLX con Trust Remote Code activado; las builds text-only pueden ejecutarse en mlx-lm con menor memoria.
- Latencia y throughput: no disponibles. El autor no publica cifras de velocidad, solo de memoria pico.

## Comparativa con modelos similares

| Aspecto | Esta build (2,5-bit LayerFit TCQ) | 3-bit LayerFit | 4-bit LayerFit TCQ | GGUF del mismo modelo |
|---|---|---|---|---|
| Tamano | 10,8 GB | 13,9 GB | 16,2 GB | No disponible |
| Mismo siguiente token (respuestas propias) | 89,0% | 88,2% | 96,0% | No disponible |
| Mismo siguiente token (documentos) | 81,3% | 80,7% | 91,3% | No disponible |
| GSM8K (200) | 192/200 | 195/200 | 194/200 | No disponible |
| Memoria pico | 12,1 GB | 15,3 GB | 18,2 GB | No disponible |
| Código adicional | Requiere `custom_code` (TCQ) | No requiere código extra | Requiere `custom_code` (TCQ) | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Plataforma | MLX (Apple Silicon) | MLX (Apple Silicon) | MLX (Apple Silicon) | llama.cpp / Ollama / LM Studio |

El autor señala que la 3-bit LayerFit TCQ es "mucho más cercana" al original por 1,9 GB extra, y que con 24 GB de RAM o más la 3-bit LayerFit es la opción más sencilla por no requerir código adicional. Frente al 2-bit LayerFit TCQ (9,2 GB) esta build gana alrededor de 5,5 puntos de coincidencia en respuestas propias a cambio de 1,6 GB.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se cuantifica; al tratarse de una cuantización de 2,5 bits, la fidelidad respecto al BF16 es solo del 89,0% en respuestas propias y del 81,3% en documentos, por lo que conviene validar salidas en producción.
- Contexto e idioma: la ventana de 1M tokens corresponde al modelo base; no hay datos sobre el efecto de la cuantización en contextos muy largos. No hay lista oficial de idiomas y la información disponible no permite confirmar cobertura exhaustiva.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero es una build no oficial; el código personalizado del decodificador (TCQ) debe auditarse antes de su uso en producción y se ejecuta con `--trust-remote-code`.
- Compatibilidad restringida: no funciona en NVIDIA ni AMD, ni en LM Studio, Ollama o llama.cpp; solo MLX-VLM y oMLX. Para el resto de plataformas el autor remite a los GGUF.
- Memoria: aunque la memoria pico medida es 12,1 GB, el autor recomienda un Mac con 24 GB o más; la carga del vision add-on añade 1,7 GB en el primer uso de imagen.
- Recuento de parámetros no verificado por Hugging Face; no debe inferirse el tamaño de la VRAM a partir de la etiqueta de parámetros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Explicación de LayerFit TCQ (GitHub): https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Build GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Vision add-on: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 2,5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 8-bit de referencia: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Benchmark QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
