# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para ejecución en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento configurable.

La cuantización emplea LayerFit TCQ (trellis-coded quantization), un esquema que codifica conjuntamente los pesos de todas las capas del lenguaje a lo largo de un trellis a 2 bits por peso y después ajusta las escalas contra las respuestas del modelo original. El resultado ocupa 9,2 GB en disco y requiere un decodificador propio (`glimmer_trellis.py`) que se carga con `trust_remote_code=True` en MLX-VLM.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B con soporte de tool calling en equipos con memoria muy limitada (pico medido de 10,6 GB), a costa de una degradación medible frente al BF16 original: 83,5 % de coincidencia en el siguiente token sobre las respuestas propias del modelo y 187/200 en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), formato de pesos MLX con decodificador trellis propio |
| Parametros totales | 30B (según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits por peso en capas de lenguaje (LayerFit TCQ); embeddings y cabeza de salida a 3 bits; encoder de visión con pesos INT4 e INT8 de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9,2 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros diseñado por Meta para programación y flujos de agente, con capacidad de visión y esfuerzo de razonamiento ajustable mediante el parámetro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se construyó a partir de la revisión `4bc2b40` de los pesos de Meta. LayerFit TCQ codifica los pesos de todas las capas del lenguaje de forma conjunta a lo largo de un trellis a 2 bits por peso y luego ajusta las escalas contra las respuestas del modelo original. El decodificador desempaqueta los pesos en la GPU durante la propia multiplicación matricial; en Macs M5 utiliza las unidades matriciales del GPU y en otros Macs emplea una segunda ruta que produce los mismos resultados. El formato trellis y su herramienta de redondeo provienen del proyecto Sushi. Los detalles completos están en `layerfit-recipe.json`.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Generación de código y tareas de programación (el modelo base está orientado a coding y agentes).
- Entrada de imágenes mediante pipeline image-text-to-text (MLX-VLM); el encoder de visión usa pesos INT4/INT8 de Meta.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso para flujos de agente.
- Matematicas: el autor reporta 187/200 en GSM8K con decodificación greedy y respuesta directa, sin razonamiento privado.
- Capacidades multilingües: no disponible (la model card menciona documentos en "otros idiomas" en el conjunto de evaluación, pero no detalla el soporte).
- Modo de razonamiento privado con etiquetas think (el autor indica que GSM8K se evaluó sin razonamiento privado, lo que implica su existencia).

## Casos de uso

- Asistente de programación local en Mac: el modelo genera código y puede invocarse desde MLX-VLM con `reasoning_effort` ajustable, útil para autocompletado y refactorización en entornos sin conexión con 10,6 GB de pico de memoria.
- Agente con tool calling en escritorio: soporta function calling y razonamiento multi-paso, por lo que puede orquestar herramientas locales (ficheros, shell, APIs) desde un servidor OpenAI-compatible lanzado con `mlx_vlm server`.
- Análisis de documentos e imágenes en local: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs renderizados sin enviar datos a la nube.
- Automatización de tareas de oficina en equipos con 16 GB: al caber en 10,6 GB de pico, es viable en MacBooks con memoria unificada moderada para resúmenes, extracción y clasificación.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de fidelidad (coincidencia de siguiente token, KL, GSM8K) frente a BF16, lo que permite elegir el build adecuado según la memoria disponible.
- Prototipado de pipelines multimodales en investigación: sirve como banco de pruebas para estudiar el impacto de cuantizaciones trellis a 2 bits en tareas de visión-lenguaje y agentes.
- Servidor local compatible con OpenAI: el comando `python -m mlx_vlm server` expone una API que facilita integrar el modelo en aplicaciones existentes que esperan el esquema de OpenAI.

## Benchmarks y rendimiento

Métricas del build de 2 bits frente al BF16 de Meta ejecutado en MLX, medidas en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token (respuestas propias, 5.142 tokens) | 83,5 % |
| Coincidencia de siguiente token (documentos, 13.845 posiciones) | 76,6 % |
| KL en documentos | 0,322 |
| GSM8K (200 preguntas, greedy) | 187/200 |
| Memoria pico en las pruebas | 10,6 GB |

Comparación con otros builds del mismo modelo (mismos tests):

| Build | Tamano | Coincidencia (respuestas) | Coincidencia (documentos) | KL | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2.5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ (este build) | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,6 GB de pico medidos en inferencia con este build; el repositorio ocupa 9,2 GB en disco.
- GPU recomendadas: Apple Silicon (Macs con M-series). El autor indica que en M5 se usan las unidades matriciales del GPU y en otros Macs una ruta alternativa con los mismos resultados; no se especifica soporte en GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, en Macs con al menos 16 GB de memoria unificada; el autor recomienda el build de 3 bits (14,2 GB de pico) si se dispone de 24 GB o más, y el de 2,5 bits (12,1 GB) si se puede añadir 1,6 GB al de 2 bits.
- Opciones de despliegue: MLX-VLM (con `trust_remote_code=True`), servidor OpenAI-compatible de MLX-VLM (`python -m mlx_vlm server`), oMLX (activando Trust Remote Code). Los builds text-only del mismo autor funcionan en mlx-lm; la visión requiere MLX-VLM y el add-on de visión de 1,7 GB.
- Latencia y throughput: no disponibles. La model card no reporta tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit | 30B | 1M | Apache 2.0 | MLX safetensors (2 bits) | 9,2 GB, 83,5 % de coincidencia con BF16, 187/200 GSM8K |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit | 30B | 1M | Apache 2.0 | MLX safetensors (3 bits) | 12,7 GB, 92,5 % de coincidencia, 192/200 GSM8K |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B | 1M | Apache 2.0 | MLX safetensors (8 bits) | 33,4 GB, 99,1 % de coincidencia, 193/200 GSM8K |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B | 1M | Apache 2.0 | safetensors | Referencia de calidad; tamaño no indicado |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada notablemente la fidelidad: 83,5 % de coincidencia de siguiente token sobre respuestas propias y 76,6 % sobre documentos, con KL de 0,322. El autor recomienda usar 2,5 bits o 3 bits si la memoria lo permite.
- Requiere `trust_remote_code=True` para cargar `glimmer_trellis.py`, el decodificador propio del repositorio; esto implica ejecutar código de terceros y revisar el script antes de usarlo en producción.
- Dependencia de una versión concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) más PyTorch y torchvision para el procesador de imágenes.
- Solo funciona en Apple Silicon con MLX; no hay soporte documentado para CUDA, llama.cpp, vLLM ni Ollama.
- El soporte multilingüe no está documentado; la evaluación del autor incluye "otros idiomas" en el conjunto de documentos, pero sin detalle de cobertura.
- Riesgo de alucinación no cuantificado en la información disponible; al tratarse de un modelo de 30B cuantizado a 2 bits, la degradación de fidelidad puede aumentar el riesgo en tareas sensibles.
- Los benchmarks reportados (GSM8K con greedy y respuesta directa, sin razonamiento privado) son limitados y no cubren MMLU, HumanEval ni tareas de visión.
- El repositorio tiene 0 likes y 144 descargas en el momento de la consulta; es un artefacto comunitario, no oficial de Meta.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar la licencia de los pesos originales de Meta y del proyecto Sushi por separado.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2.5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Proyecto Sushi (formato trellis): https://github.com/beamivalice/sushi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
