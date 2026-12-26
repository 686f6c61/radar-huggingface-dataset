# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit es una cuantización de 4 bits del modelo denso Muse-Glimmer-1.5-30B de Meta, empaquetada en formato MLX para su ejecución en Macs con Apple Silicon. El autor de la conversión es netprojects, que aplica su receta propia LayerFit v3 para reducir la pérdida de calidad respecto a una conversión estándar de 4 bits. El modelo está pensado para tareas de programación y agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millón de tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B parámetros con capacidades de visión y tool calling en equipos de consumo Apple, concretamente en Macs con 32 GB de memoria unificada, sin necesidad de GPU dedicada ni de runtime personalizado. El peso descargable es de 17,4 GB y el pico de memoria medido en las pruebas del autor es de 18,8 GB.

La cuantización emplea 4 bits en todas las capas según la receta LayerFit, mientras que el codificador de visión conserva los pesos de 4 y 8 bits originales de Meta sin modificar. El modelo base es de arquitectura densa, con 30B parámetros totales y sin parámetros activos diferenciales, lo que lo sitúa en la categoría de modelos densos de gran tamaño orientados a razonamiento y código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros totales | 30B (según model card; recuento sin verificar) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 4 bits (LayerFit v3), con codificador de visión en 4 y 8 bits originales de Meta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 34,8 GB |
| Tamaño de descarga | 17,4 GB |
| Memoria pico medida | 18,8 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Relación con el base | quantized |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 30B parámetros desarrollado por Meta, diseñado específicamente para programación y flujos de trabajo con agentes. Incorpora un mecanismo de esfuerzo de razonamiento ajustable, lo que permite al usuario controlar cuánto razonamiento interno genera el modelo antes de responder, y soporta una ventana de contexto de 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión de netprojects aplica LayerFit v3, una receta que busca el rango de redondeo óptimo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, redondea los pesos y después ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. Según el autor, esto reduce la KL en documentos de 0,142 (conversión estándar de 4 bits) a 0,086. El codificador de visión no se modifica y mantiene los pesos de 4 y 8 bits de Meta. El resultado es un build MLX estándar que no requiere runtime personalizado.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Generación de código y tareas de programación, según el diseño del modelo base.
- Capacidades de visión: entrada de imágenes mediante pipeline image-text-to-text.
- Soporte de tool calling y function calling, verificado por el autor en pruebas con prompts de herramientas.
- Soporte para agentes y razonamiento multi-paso, orientado a flujos de trabajo agénticos.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información proporcionada).
- Modo de razonamiento con etiquetas think, mencionado en la model card como razonamiento privado que puede omitirse en algunas evaluaciones.
- Compatibilidad con MLX-VLM para entrada de imágenes y con mlx-lm para builds solo de texto.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en un entorno Apple Silicon sin conexión a servicios externos, aprovechando su ventana de 1M tokens para incluir repositorios completos en el contexto.
- Agentes autónomos de múltiples pasos: con tool calling y razonamiento ajustable, el modelo puede encadenar llamadas a funciones y decidir cuándo detener el razonamiento, adecuado para automatizar tareas de desarrollo en local.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extraer información de documentación técnica.
- Atención al cliente o soporte técnico multi-turno: la ventana de 1M tokens permite mantener conversaciones largas con historial extenso y documentos de referencia sin truncar el contexto.
- Evaluación de calidad de cuantizaciones: el propio build incluye métricas de KL y coincidencia de siguiente token frente al modelo BF16, lo que lo hace útil como referencia para estudiar el impacto de la cuantización en modelos densos de 30B.
- Prototipado de pipelines de visión y herramientas en investigación: al ejecutarse en MLX con pesos safetensors, se integra en entornos de experimentación en Mac sin necesidad de GPU dedicada.
- Despliegue en equipos de 32 GB: es el build recomendado por el autor para Macs de 32 GB, lo que permite usar un modelo de 30B en hardware de consumo con visión y tool calling activos.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor de la cuantización, comparando distintos builds contra la versión BF16 de Meta ejecutada en MLX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los datos siguientes son métricas de fidelidad de la cuantización y de GSM8K.

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit (este build) | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |
| 4-bit con pesos INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |

Las mediciones se realizaron en un MacBook Pro M5 Max con 128 GB de memoria entre el 19 y el 21 de diciembre de 2026. Las "respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; los "documentos" son 13.845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados para construir el build. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 18,8 GB de pico medido en las pruebas del autor para este build de 4 bits.
- Memoria recomendada del equipo: 32 GB de memoria unificada en Apple Silicon, según la tabla del autor.
- GPU recomendadas: Apple Silicon (M5 Max usado en las mediciones); no está pensado para GPU NVIDIA ni AMD, al ser un build MLX.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y al menos 32 GB de memoria unificada; el autor ofrece builds alternativos para 16 GB (2-bit TCQ solo texto, 7,5 GB), 24 GB (3-bit, 13,9 GB), 36 GB (5-bit, 20,9 GB), 48 GB (6-bit, 24,3 GB) y 64 GB o más (8-bit, 33,4 GB).
- Opciones de despliegue: MLX (mlx-lm para texto y tool calls; MLX-VLM para imágenes). El autor publica también archivos GGUF para llama.cpp en otro repositorio.
- Latencia y throughput: no disponible en la información proporcionada; no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit (este build) | 30B denso | 1M tokens | 4 bits LayerFit v3 | Apache 2.0 | MLX, Apple Silicon |
| Muse-Glimmer-1.5-30B-MLX-4bit (INT4 de Meta) | 30B denso | 1M tokens | 4 bits INT4 original | Apache 2.0 | MLX, Apple Silicon |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso | 1M tokens | 4 bits LayerFit TCQ | Apache 2.0 | MLX, Apple Silicon; requiere trust-remote-code |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M tokens | GGUF (varias) | Apache 2.0 | llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye modelos de otros fabricantes con los que contrastar. Frente a la conversión INT4 de Meta, este build mejora la KL en documentos de 0,133 a 0,086 y la coincidencia de siguiente token en documentos de 84,4% a 88,4%, con un tamaño ligeramente mayor (17,4 GB frente a 16,5 GB). Frente al build TCQ de 4 bits, este build es algo menos fiel (KL 0,086 frente a 0,061) pero no requiere trust-remote-code.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se aportan datos específicos; como modelo de lenguaje de 30B, el riesgo existe y no está cuantificado en la model card.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero los idiomas soportados no están listados, por lo que no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta, ya que la ficha solo indica la licencia de esta conversión.
- Caveat de cuantización: el build de 4 bits pierde fidelidad respecto al BF16 (94,0% de coincidencia en respuestas propias y 88,4% en documentos); para tareas sensibles a la precisión puede ser preferible el build de 5, 6 u 8 bits.
- Dependencia de hardware: está diseñado exclusivamente para Apple Silicon con MLX; no es ejecutable en GPU NVIDIA sin reconversión.
- Memoria: el pico medido de 18,8 GB deja poco margen en equipos de 24 GB; el autor recomienda 32 GB para este build.
- Los builds TCQ requieren `--trust-remote-code`, lo que implica ejecutar código del repositorio; este build de 4 bits LayerFit no lo requiere.
- El recuento de parámetros de 30B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2.5-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Catálogo de builds para Mac: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
