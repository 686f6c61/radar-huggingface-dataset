# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B, publicada por netprojects para su ejecución en Apple Silicon. El modelo original, de Meta, está orientado a generación de código y flujos agénticos, con 30 000 millones de parámetros densos, ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta build incorpora cuantización TCQ (quantización con codificación trellis) y un procedimiento propietario denominado LayerFit, que codifica conjuntamente bloques de pesos en lugar de elemento a elemento para reducir la degradación frente al modelo en BF16.

La relevancia práctica de esta versión está en el equilibrio entre tamaño y fidelidad: el repositorio ocupa 16,2 GB y reproduce el siguiente token del modelo original en un 96,0 % de los tokens generados por el propio modelo (frente al 94,0 % de la build 4-bit LayerFit sin TCQ) y en un 91,3 % de posiciones sobre documentos ajenos al proceso de cuantización, con una divergencia KL de 0,019 y 0,061 respectivamente. En GSM8K obtiene 194/200 con decodificación greedy. El modelo soporta entrada de imagen y llamadas a herramientas, y se distribuye bajo licencia Apache 2.0.

El público objetivo es desarrollador o investigador con un Mac de Apple Silicon de 32 GB o más que necesite ejecutar localmente un modelo de 30B con visión, tool calling y contexto muy largo, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B; el repositorio incluye el decoder con `custom_code` para TCQ) |
| Parametros totales | 30B (según el modelo base; el recuento del repo aparece como no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 000 000 tokens (según la model card del modelo base) |
| Tipos de cuantizacion | 4 bits con LayerFit TCQ (trellis-coded quantization); existen builds hermanas de 2 a 8 bits en la misma familia |
| Idiomas soportados | No disponible (la model card no enumera idiomas; se comprobaron posiciones de texto, código, matemáticas y otros idiomas en la evaluación de cuantización) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`, pipeline `image-text-to-text`) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un transformer denso de 30 000 millones de parámetros diseñado para tareas de programación y uso agéntico, con contexto de hasta 1 millón de tokens y un mecanismo de "esfuerzo de razonamiento" configurable por el usuario. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO: la model card de esta build no los documenta.

La innovación relevante en esta build es el proceso de cuantización. LayerFit TCQ aplica quantización con codificación trellis, de modo que los pesos se codifican en grupos correlacionados en lugar de individualmente; según el autor, esto permite que una build pequeña quede más cerca del modelo original. El repositorio incluye el código del decoder necesario para deserializar los pesos TCQ, lo que obliga a cargar el modelo con `--trust-remote-code` en MLX-VLM u oMLX, o bien mediante la librería mlx-tcq del autor. El autor recomienda, para nuevas descargas de 4 bits, una build LayerFit sin TCQ por compatibilidad con más aplicaciones, aunque esta versión TCQ es 1,2 GB más pequeña y más fiel al original que aquella.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable.
- Generación de código y tareas de programación, orientación principal del modelo base.
- Entrada de imagen (pipeline `image-text-to-text`), con soporte de visión integrado en la build completa; las builds text-only requieren el complemento de visión de 1,7 GB.
- Llamadas a herramientas y funciones (tool calling), verificado por el autor en pruebas con prompts de tool call.
- Flujos agénticos y razonamiento multi-paso.
- Contexto muy largo de hasta 1 millón de tokens para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: la evaluación de cuantización incluyó posiciones de texto en otros idiomas, pero no se publica una lista oficial de idiomas.
- Modo de razonamiento privado con etiquetas think (el autor menciona "private reasoning" y que GSM8K se evaluó sin él).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede resolver tareas de edición de código y refactorización con tool calling integrado, sin salir del equipo, aprovechando el formato MLX y la ventana de 1M tokens para cargar repositorios completos en el contexto.
- Agente de automatización de escritorio con visión: al aceptar imágenes y tool calls, puede interpretar capturas de pantalla y ejecutar acciones encadenadas en pipelines agénticos sobre macOS.
- Análisis de documentos extensos: el contexto de 1 millón de tokens permite resumir, extraer y responder preguntas sobre contratos, informes o bases de código de gran tamaño en una sola pasada.
- Atención al cliente multi-turno: conversaciones largas con historial extenso y capacidad de invocar herramientas para consultar sistemas internos mediante function calling.
- Procesamiento de documentos con imágenes: extracción de información de PDFs escaneados o capturas combinando el modo de visión con generación estructurada y tool calling.
- Evaluación de cuantizaciones en investigación: el autor publica curvas de fidelidad (KL, coincidencia de siguiente token, GSM8K) entre builds de 2 a 8 bits, lo que convierte esta build en un punto de referencia reproducible para estudiar el compromiso bits-fidelidad en Apple Silicon.
- Prototipado de agentes con razonamiento ajustable: el esfuerzo de razonamiento configurable permite bajar el coste de cómputo en tareas simples y subirlo en tareas de código o matemáticas complejas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta build con el resto de la familia de cuantizaciones de Muse-Glimmer-1.5-30B, medidos en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026 frente a la versión BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13 845 posiciones de token de prosa, código, matemáticas y otros idiomas no usados para construir la build. Menor KL es más cercano al original. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4,5-bit LayerFit TCQ | 17,6 GB | 97,1 % | 93,1 % | 0,010 | 0,043 | 194/200 | 19,0 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| **4-bit LayerFit TCQ (esta build)** | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3,5-bit LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |
| 4-bit con pesos INT4 propios de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,053 | 0,133 | 194/200 | 17,9 GB |

En QuantMark, un benchmark público de builds de Muse Glimmer, el autor reporta que ninguna build de este tamaño o menor está más cerca del original (KL 0,013 con 13,5 GiB de pesos de lenguaje, a 28 de diciembre de 2026), con resultado marcado como Community. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, etc.) del modelo base.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: memoria pico medida de 18,2 GB en las pruebas del autor para esta build; el autor recomienda un Mac con 32 GB o más.
- GPU recomendadas: Apple Silicon exclusivamente para esta build (probado en MacBook Pro M5 Max de 128 GB). Para NVIDIA o AMD el autor remite a los ficheros GGUF de la familia.
- ¿Cabe en GPU de consumo? Sí, en Macs de Apple Silicon con 32 GB o más de memoria unificada; no es ejecutable en GPUs de consumo CUDA en este formato.
- Opciones de despliegue: mlx-tcq (paquete propio del autor, un comando), MLX-VLM con `--trust-remote-code`, y oMLX activando Trust Remote Code. Las builds text-only corren en mlx-lm; para imágenes con text-only se descarga el complemento de visión de 1,7 GB. Para LM Studio, Ollama o llama.cpp el autor indica usar los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit (esta build) | 30B densos | 1M tokens | 96,0 % coincidencia en respuestas propias, KL 0,019, GSM8K 194/200 | Apache 2.0 | Hugging Face, solo Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit (build hermana) | 30B densos | 1M tokens | 94,0 % coincidencia, KL 0,037, GSM8K 193/200; no requiere código extra | Apache 2.0 | Hugging Face, MLX, compatible con más apps |
| Muse-Glimmer-1.5-30B-MLX-4bit (INT4 de Meta) | 30B densos | 1M tokens | 93,3 % coincidencia, KL 0,053, GSM8K 194/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit | 30B densos | 1M tokens | 97,1 % coincidencia, KL 0,010, GSM8K 194/200; 1,4 GB más grande | Apache 2.0 | Hugging Face, MLX |

No se dispone de comparaciones con modelos de otros fabricantes o de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Exclusividad de plataforma: esta build solo funciona en Apple Silicon mediante MLX; requiere Macs con 32 GB o más de memoria unificada. En NVIDIA, AMD, LM Studio, Ollama o llama.cpp hay que usar los GGUF.
- Código personalizado: el repositorio incluye el decoder con `custom_code`, por lo que es obligatorio `--trust-remote-code` en MLX-VLM u oMLX, o el paquete mlx-tcq. Esto implica ejecutar código del autor.
- Riesgo de alucinación: inherente a los modelos de lenguaje; además, la cuantización a 4 bits introduce divergencia respecto al BF16 (coincidencia del 91,3 % en documentos), que puede acumularse en tareas de código o matemáticas largas.
- Sesgos: no se documenta un análisis de sesgos en la model card; la cuantización no elimina los sesgos del modelo base.
- Idiomas: la lista oficial de idiomas no está disponible; la evaluación de cuantización incluyó posiciones de otros idiomas pero no se ofrecen métricas por idioma.
- Compatibilidad de ecosistema: la build LayerFit sin TCQ (17,4 GB) funciona en más aplicaciones; las builds text-only no procesan imágenes sin descargar el complemento de visión de 1,7 GB.
- Recuento de parámetros sin verificar por Hugging Face: no deben inferirse tamaños de pesos ni VRAM a partir de esa etiqueta.
- Estado temporal: la build se publicó el 21 de diciembre de 2026 y se actualizó el 30 de diciembre de 2026; el autor indica que se mantiene disponible aunque recomienda LayerFit sin TCQ para nuevas descargas de 4 bits.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio LayerFit / explicación de TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- Ficheros GGUF (NVIDIA, AMD, LM Studio, Ollama, llama.cpp): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
