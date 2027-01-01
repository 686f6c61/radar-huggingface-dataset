# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit es una cuantización a 2 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para su ejecución en Macs con Apple Silicon mediante MLX. Emplea la técnica LayerFit combinada con TCQ (trellis-coded quantization), que codifica los pesos de forma conjunta en lugar de individualmente para conservar mejor el comportamiento del modelo original con un tamaño de descarga de 9,2 GB.

El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con ventana de contexto de hasta 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta variante mantiene la entrada de imágenes y el soporte de tool calling, por lo que sirve para flujos image-text-to-text en local.

Su relevancia radica en que permite ejecutar un modelo de 30B multimodal en equipos con 24 GB de memoria unificada (10,6 GB de pico medido en las pruebas del autor) y, en su variante solo texto, en máquinas de 16 GB. El coste es una degradación notable frente al BF16: la coincidencia del siguiente token baja al 83,5 % en las respuestas propias del modelo y el KL asciende a 0,260.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B), multimodal image-text-to-text |
| Parametros totales | 30B (modelo base; recuento sin verificar en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (según la model card del build) |
| Tipos de cuantizacion | 2 bits, LayerFit + TCQ (trellis-coded quantization), formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con código personalizado incluido (custom_code) |
| Libreria | mlx (compatible con mlx-tcq, MLX-VLM y oMLX) |
| Tamano del repositorio | 9,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con decodificador autoregresivo, diseñado por Meta para programación y trabajo de agente, con esfuerzo de razonamiento configurable y contexto de 1M tokens. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento a 2 bits mediante LayerFit (asignación de precisión por capas) y TCQ, que agrupa los pesos en un código de trellis para reducir el error de cuantización respecto a la cuantización escalar independiente. El repositorio incluye el decodificador personalizado necesario para interpretar los pesos TCQ.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la documentación proporcionada. El autor sí documenta la metodología de evaluación de la cuantización: comparación contra la versión BF16 de Meta ejecutada en MLX sobre 5.142 tokens generados por el propio modelo en 32 prompts de chat y 13.845 posiciones de documentos (prosa, código, matemáticas y otros idiomas) no usados en la construcción del build, todo medido el 21 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB.

## Capacidades

- Generación de texto conversacional multi-turno con hasta 1M tokens de contexto.
- Entrada de imágenes (image-text-to-text) mediante MLX-VLM; el build completo incluye la torre de visión. Existe un add-on de visión separado de 1,7 GB para los builds solo texto.
- Tool calling y function calling, según las etiquetas del repositorio y la model card.
- Razonamiento con esfuerzo ajustable (modo de razonamiento configurable en el modelo base).
- Orientación a programación y tareas de agente multi-paso.
- Capacidades matemáticas verificadas de forma parcial: 187/200 en GSM8K con decodificación greedy y respuesta directa, sin razonamiento privado.
- Multilingüismo: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso

- Asistente de programación local en Mac: el modelo base está orientado a código y esta cuantización cabe en 24 GB de memoria unificada, lo que permite autocompletado, revisión de código y generación de parches sin enviar el código a la nube.
- Agentes con tool calling en local: al soportar function calling y contextos de hasta 1M tokens, puede orquestar llamadas a herramientas en flujos de varios pasos sobre repositorios o documentación extensa.
- Análisis de documentos e imágenes en escritorio: con entrada de imagen vía MLX-VLM, resulta adecuado para extraer información de capturas, diagramas o documentación escaneada en un portátil Apple Silicon.
- Resolución de problemas matemáticos de nivel escolar en local: los 187/200 de GSM8K con decodificación greedy indican un rendimiento utilizable para prototipos, aunque por debajo de builds de mayor precisión (193-195/200).
- Prototipado de pipelines RAG con contexto largo: la ventana de 1M tokens permite indexar corpus grandes en memoria, aunque la pérdida de fidelidad del 2 bits (76,6 % de coincidencia de siguiente token en documentos) desaconseja su uso como evaluador fiable de recuperación.
- Demostraciones y pruebas de concepto en entornos sin GPU NVIDIA: permite validar un modelo de 30B multimodal en hardware de consumo Apple con un único comando mediante mlx-tcq.
- Inferencia con restricciones severas de memoria: con 10,6 GB de pico medido, es una opción para Macs de 24 GB cuando no se dispone de más memoria; para 16 GB existe la variante solo texto de 7,5 GB.

## Benchmarks y rendimiento

Datos del build de 2 bits frente a otros builds del mismo autor, medidos en un MacBook Pro M5 Max (128 GB) contra el BF16 de Meta en MLX:

| Metrica | 2-bit LayerFit TCQ (este build) | 3-bit LayerFit TCQ | 4-bit LayerFit TCQ | 8-bit | BF16 (referencia) |
|---|---|---|---|---|---|
| Tamano | 9,2 GB | 12,7 GB | 16,2 GB | 33,4 GB | — |
| Mismo siguiente token (respuestas propias) | 83,5 % | 92,5 % | 96,0 % | 99,1 % | 100 % |
| Mismo siguiente token (documentos) | 76,6 % | 85,6 % | 91,3 % | 97,1 % | 100 % |
| KL (respuestas propias) | 0,260 | 0,066 | 0,019 | 0,001 | 0 |
| KL (documentos) | 0,322 | 0,129 | 0,061 | 0,011 | 0 |
| GSM8K (200 preguntas) | 187/200 | 192/200 | 194/200 | 193/200 | no disponible |
| Memoria pico en las pruebas | 10,6 GB | 14,2 GB | 18,2 GB | 34,6 GB | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base ni de esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: 10,6 GB de pico medido para este build en las pruebas del autor; el autor recomienda 24 GB de memoria unificada para una experiencia cómoda. Para equipos de 16 GB, sugiere la variante solo texto de 2 bits (7,5 GB de descarga, 9,1 GB de pico).
- GPU: exclusivamente Apple Silicon (M-series) mediante MLX. Para NVIDIA o AMD, el autor remite a sus archivos GGUF en otro repositorio.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon; no está soportado en GPUs NVIDIA/AMD con este formato.
- Despliegue: mlx-tcq (paquete open source del autor), MLX-VLM con `--trust-remote-code`, u oMLX activando Trust Remote Code. No es compatible con LM Studio, Ollama ni llama.cpp en este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | KL (respuestas propias) | GSM8K | Memoria pico | Licencia |
|---|---|---|---|---|---|---|
| 2-bit LayerFit TCQ (este build) | 9,2 GB | 83,5 % | 0,260 | 187/200 | 10,6 GB | Apache-2.0 |
| 2.5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 0,131 | 192/200 | 12,1 GB | Apache-2.0 |
| 3-bit LayerFit (sin TCQ) | 13,9 GB | 88,2 % | 0,137 | 195/200 | 15,3 GB | Apache-2.0 |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 0,019 | 194/200 | 18,2 GB | Apache-2.0 |
| 4-bit con pesos INT4 de Meta | 16,5 GB | 93,3 % | 0,053 | 194/200 | 17,9 GB | Apache-2.0 |

No se dispone de datos de modelos de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- La degradación por la cuantización a 2 bits es significativa: solo el 83,5 % de coincidencia del siguiente token en respuestas propias y el 76,6 % en documentos, con KL de 0,260 y 0,322 respectivamente. El propio autor recomienda el build de 2,5 bits (1,6 GB más) por su mayor fidelidad, o el de 3 bits si hay 24 GB de memoria.
- El rendimiento en tareas sensibles a la precisión (matemáticas, código, recuperación de información) puede degradarse de forma no uniforme; los 187/200 de GSM8K son un indicador parcial y no cubren el resto de capacidades.
- El repositorio incluye código personalizado (custom_code); ejecutarlo requiere `--trust-remote-code` en MLX-VLM u oMLX, lo que implica ejecutar código del autor del repositorio.
- Exclusivo para Apple Silicon en formato MLX; no funciona en GPUs NVIDIA/AMD ni en herramientas como LM Studio, Ollama o llama.cpp (para ello el autor ofrece GGUF).
- Idiomas soportados no declarados; no hay garantía documentada de cobertura multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; la pérdida de fidelidad a 2 bits lo incrementa respecto a builds de mayor precisión.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0, permisiva para uso comercial; el modelo base es de Meta y el repositorio declara la relación de cuantización.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 30B procede del nombre y de la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Archivos GGUF del mismo autor: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Variante solo texto de 2 bits: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- QuantMark (benchmark público de builds): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
