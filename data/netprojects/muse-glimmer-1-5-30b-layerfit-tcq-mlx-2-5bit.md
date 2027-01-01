# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit es una cuantización de 2,5 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta (meta-models), publicada por el usuario netprojects. El modelo base está orientado a programación y tareas de agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1M de tokens, y el build cuantizado conserva el pipeline image-text-to-text (visión y tool calling funcionan). El artefacto ocupa 10,8 GB y está pensado para Macs con Apple Silicon.

La técnica utilizada es LayerFit con TCQ (trellis-coded quantization): en lugar de codificar cada peso de forma independiente, agrupa pesos con codificación Trellis, lo que permite que un build de baja precisión quede más cerca del original que una cuantización escalar equivalente. Según los datos del autor, el build preserva el 89,0 % de coincidencia de siguiente token en respuestas propias del modelo y el 81,3 % en documentos, con KL de 0,131 y 0,207 respectivamente, y obtiene 192/200 en GSM8K (200 preguntas), frente a 33,4 GB y 34,6 GB de pico del build de 8 bits.

Es relevante porque ofrece un modelo de 30B multimodal con contexto de 1M ejecutable en una máquina de 24 GB de RAM unificada, con una penalización medible de calidad y sin necesidad de GPU dedicada. El repositorio incluye código de decodificador personalizado (`custom_code`), por lo que requiere confiar en código remoto para cargarse.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo denso según la model card; el decodificador se incluye en el repo como código personalizado) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1M tokens (según la model card del autor del build) |
| Tipos de cuantizacion | 2,5 bits, LayerFit + TCQ (trellis-coded quantization), formato MLX |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con código de decodificador incluido en el repo |
| Tamaño del repositorio | 10,8 GB |
| Memoria máxima medida | 12,1 GB (en los tests del autor) |
| Biblioteca | mlx (mlx-vlm, mlx-tcq, oMLX) |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El build es una cuantización del modelo base Muse-Glimmer-1.5-30B de Meta, descrito en la model card como un modelo denso de 30B parámetros diseñado para programación y trabajo de agente, con esfuerzo de razonamiento ajustable y contexto de 1M de tokens. La cuantización aplica LayerFit (asignación de precisión por capa) combinada con TCQ: la codificación trellis trata los pesos por grupos en lugar de uno a uno, de modo que un presupuesto de 2,5 bits mantiene una fidelidad superior a la de una cuantización de 3 bits sin TCQ (89,0 % frente a 88,2 % de coincidencia de siguiente token en respuestas propias; KL 0,131 frente a 0,137).

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de arquitectura internas. La evaluación de la cuantización se midió en un MacBook Pro M5 Max de 128 GB el 21 de diciembre de 2026 comparando contra el release BF16 de Meta ejecutado en MLX: 5.142 tokens de respuesta propia del modelo para 32 prompts de chat y 13.845 posiciones de documentos (prosa, código, matemáticas y otros idiomas) no usados en la construcción del build. La model card indica que no se conoce ningún build de este tamaño o menor más cercano al original según QuantMark (KL 0,090 con 8,4 GiB de pesos de lenguaje, a 28 de diciembre de 2026).

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text, con entrada de imagen operativa (el add-on de visión se descarga y carga al recibir la primera imagen).
- Razonamiento con esfuerzo ajustable, según la model card del modelo base.
- Programación y tareas de agente, objetivo declarado de Muse-Glimmer 1.5.
- Tool calling / function calling soportado y verificado en las pruebas del autor junto con prompts de texto, código e imagen.
- Capacidad de contexto de 1M tokens según la documentación del build.
- Funciona en mlx-tcq, MLX-VLM (con `--trust-remote-code`) y oMLX (activando Trust Remote Code).
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede resolver tareas de edición y generación de código con tool calling, usando el contexto de 1M tokens para cargar repositorios completos sin trocear; encaja en un flujo de desarrollo con una máquina de 24 GB de RAM unificada.
- Agente multi-paso con acceso a herramientas: el soporte de tool calling y el esfuerzo de razonamiento ajustable permiten orquestar cadenas de llamadas a APIs o scripts locales, con la variante de 2,5 bits reduciendo el consumo de memoria frente a builds de 4 bits.
- Análisis de documentos largos con soporte de imágenes: la ventana de 1M tokens y la entrada de imagen permiten procesar informes, contratos o manuales con capturas y figuras, resumiendo o extrayendo campos concretos; por su precio en memoria es viable en portátiles con Apple Silicon.
- Automatización de extracción estructurada sobre capturas y formularios: el pipeline image-text-to-text admite consultas que combinan texto e imagen, útil para extraer datos de facturas o pantallas en entornos sin GPU dedicada.
- Evaluación y prototipado de modelos en investigación: el build de 2,5 bits y 10,8 GB permite experimentar con un modelo de 30B en un Mac de 24 GB, comparando la degradación frente al original mediante las métricas publicadas (coincidencia de siguiente token, KL, GSM8K).
- Despliegue en local para privacidad de datos: al ejecutarse íntegramente en MLX sobre Apple Silicon, no requiere enviar prompts ni documentos a servicios externos, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos publicados por el autor del build, medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max de 128 GB contra el release BF16 de Meta en MLX. La columna GSM8K corresponde a 200 preguntas con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamaño | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4,5-bit LayerFit TCQ | 17,6 GB | 97,1 % | 93,1 % | 0,010 | 0,043 | 194/200 | 19,0 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| **2,5-bit LayerFit TCQ (este build)** | **10,8 GB** | **89,0 %** | **81,3 %** | **0,131** | **0,207** | **192/200** | **12,1 GB** |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |
| 2,5-bit TCQ text-only | 9,1 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 10,7 GB |
| 4-bit con pesos INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,053 | 0,133 | 194/200 | 17,9 GB |

QuantMark (28 de diciembre de 2026): KL 0,090 con 8,4 GiB de pesos de lenguaje en el mejor build de tamaño similar o menor según el autor.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 10,8 GB y la model card recomienda un Mac con 24 GB o más; la memoria pico medida en los tests del autor es de 12,1 GB.
- GPU recomendadas: Macs con Apple Silicon (la evaluación se realizó en un MacBook Pro M5 Max de 128 GB). Para NVIDIA o AMD, el autor remite a los archivos GGUF publicados en netprojects/Muse-Glimmer-1.5-30B-GGUF.
- Cabe en Mac de 24 GB; también está disponible la variante text-only de 2,5 bits (9,1 GB, pico 10,7 GB) para menor consumo, además de builds de 2 bits (7,5 GB text-only).
- Opciones de despliegue: mlx-tcq (paquete open source del autor, una instalación y un comando), MLX-VLM con `--trust-remote-code` y oMLX activando Trust Remote Code. No compatible directamente con LM Studio, Ollama o llama.cpp (usar GGUF para esos entornos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Build / modelo | Tamaño | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL (documentos) | GSM8K | Memoria pico | Licencia |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B LayerFit TCQ 2,5-bit (este build) | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB | Apache 2.0 |
| Muse-Glimmer-1.5-30B LayerFit TCQ 4-bit | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB | Apache 2.0 |
| Muse-Glimmer-1.5-30B LayerFit 3-bit (sin TCQ) | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB | Apache 2.0 |
| Muse-Glimmer-1.5-30B MLX 4-bit con INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB | Apache 2.0 |
| Muse-Glimmer-1.5-30B GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

Comparado con el LayerFit 3-bit sin TCQ, este build ahorra 3,1 GB con fidelidad ligeramente superior (89,0 % frente a 88,2 %); el 3-bit LayerFit TCQ, con 1,9 GB más, queda claramente más cerca (92,5 % frente a 89,0 %). No hay en la información disponible comparaciones con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Cuantización agresiva (2,5 bits): la coincidencia de siguiente token baja al 89,0 % en respuestas propias y al 81,3 % en documentos, con KL de 0,131 y 0,207; puede haber degradación en tareas sensibles a la precisión.
- Requiere confiar en código remoto: el decodificador se incluye en el repo como `custom_code`, lo que exige `--trust-remote-code` en MLX-VLM o Trust Remote Code en oMLX.
- Exclusivo de MLX/Apple Silicon: no está pensado para LM Studio, Ollama, llama.cpp ni GPUs NVIDIA/AMD; para esos entornos hay que usar los GGUF.
- Idiomas soportados no disponibles: la ficha del repositorio no lista idiomas del modelo base.
- Riesgo de alucinación inherente a un modelo de 30B de generación de texto, no cuantificado en la documentación disponible.
- La evaluación de calidad se hizo con greedy decoding y respuesta directa de GSM8K sin razonamiento privado; los resultados no garantizan el comportamiento en otras configuraciones.
- Licencia Apache 2.0, permisiva para uso comercial según lo declarado en el repo, pero no se detallan restricciones adicionales del modelo base.
- El tamaño de parámetros del repo está marcado como no verificado en la información de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivos GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- LayerFit / explicación de TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark (benchmark de builds de Muse Glimmer): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 2,5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
