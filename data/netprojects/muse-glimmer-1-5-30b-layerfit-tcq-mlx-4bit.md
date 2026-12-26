# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit es una cuantización de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects y optimizada para ejecutarse en Apple Silicon mediante el framework MLX. El modelo original es un transformer denso de 30.000 millones de parámetros orientado a programación y flujos de trabajo con agentes, con una ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable (niveles low, medium, high y xhigh).

Esta variante concreta emplea LayerFit, una técnica de cuantización por capas con realimentación de error, combinada con TCQ (trellis-coded quantization), un formato que codifica los pesos de todas las capas del lenguaje a lo largo de un trellis a 4 bits por peso. El resultado ocupa 16,2 GB en disco, frente a los 33,4 GB de la versión de 8 bits, y mantiene el 96,0 % de coincidencia en el siguiente token respecto al modelo BF16 original sobre respuestas propias del modelo, con una divergencia KL de 0,061 en documentos de evaluación. Es relevante porque permite ejecutar un modelo de 30B con visión y tool calling en Macs con memoria unificada, algo imposible con la versión de precisión completa.

La ficha se centra en esta build de 4 bits TCQ, aunque la model card proporciona datos comparativos de otras cuantizaciones de la misma familia (3, 5, 6 y 8 bits, y variantes solo texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card del modelo base; detalles internos no disponibles) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits con LayerFit y TCQ (trellis-coded quantization); existen builds de 2, 2.5, 3, 5, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con decodificador propio `glimmer_trellis.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros diseñado por Meta para tareas de programación y trabajo con agentes, con capacidad de ajustar el esfuerzo de razonamiento mediante el parámetro `reasoning_effort` (valores low, medium, high y xhigh, siendo xhigh el predeterminado). La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica de esta build es la cuantización LayerFit TCQ: los pesos de cada capa del lenguaje se codifican conjuntamente a lo largo de un trellis a 4 bits por peso, con realimentación de error de una capa a la siguiente. El decodificador `glimmer_trellis.py`, incluido en el repositorio, descomprime los pesos en la GPU durante la multiplicación; en Macs con chip M5 aprovecha las unidades matriciales de la GPU, mientras que en otros Macs usa una segunda ruta que produce las mismas puntuaciones. Los embeddings y la capa de salida se tratan de forma distinta (el texto de la model card se corta en ese punto y no permite confirmar el detalle). Requiere `trust_remote_code=True` al cargar el modelo.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (low, medium, high, xhigh).
- Programación y generación de código, según el propósito declarado del modelo base.
- Comprensión de imágenes mediante pipeline image-text-to-text y el add-on de visión de 1,7 GB que se descarga al enviar la primera imagen.
- Tool calling y function calling, verificados en las pruebas del autor.
- Flujos con agentes y razonamiento multi-paso, coherentes con el enfoque del modelo base.
- Capacidades multilingües: no disponibles (los idiomas soportados no se detallan).
- Modo de razonamiento privado controlable mediante `reasoning_effort`; la model card menciona etiquetas think para el razonamiento interno.

## Casos de uso

- Asistente de programación local en Mac: el modelo genera código (por ejemplo, funciones Python) con tool calling y 1M de contexto, ejecutable íntegramente en Apple Silicon sin depender de la nube.
- Agentes autónomos multi-paso: con tool calling verificado y esfuerzo de razonamiento configurable, puede orquestar cadenas de llamadas a herramientas en tareas de automatización.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar repositorios de código, informes o libros completos en una sola pasada; las pruebas del autor sobre 13.845 posiciones de prosa, código y matemáticas muestran una divergencia KL de 0,061 frente al BF16.
- Atención al cliente con entrada de imágenes: el pipeline image-text-to-text admite conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados.
- Servidor compatible con OpenAI: `python -m mlx_vlm server` expone una API local en el puerto 8000, integrable en herramientas existentes que hablen el protocolo OpenAI.
- Evaluación de razonamiento matemático: la build obtiene 194/200 en GSM8K con decodificación greedy, por encima de la build de 4 bits LayerFit estándar (193/200), lo que la hace apta para tareas aritméticas de dificultad media en local.
- Prototipado de visión por computador en Mac: el add-on de visión permite clasificar o describir imágenes sin GPU dedicada, con un pico de memoria medido de 18,2 GB.

## Benchmarks y rendimiento

Datos medidos por el autor el 21 de diciembre de 2026 en un MacBook Pro M5 Max con 128 GB, comparando contra la versión BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados para construir la build. GSM8K se ejecutó con decodificación greedy y respuesta directa sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| **4-bit LayerFit TCQ (esta build)** | **16,2 GB** | **96,0 %** | **91,3 %** | **0,061** | **194/200** | **18,2 GB** |
| 4-bit INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los datos anteriores son métricas de fidelidad de cuantización y GSM8K internas del autor.

## Requisitos de hardware

- Memoria pico medida para esta build: 18,2 GB en inferencia con visión y tool calls.
- Descarga en disco: 16,2 GB; el add-on de visión suma 1,7 GB adicionales si se usa.
- Plataforma: exclusivamente Apple Silicon (MLX); no funciona en GPU NVIDIA o AMD con este formato.
- Equipo de referencia del autor: MacBook Pro M5 Max con 128 GB; en M5 aprovecha las unidades matriciales de la GPU.
- En Macs con menos memoria unificada, las builds de 2,5 y 2 bits TCQ (10,8 y 9,2 GB, pico de 12,1 y 10,6 GB) o las variantes solo texto (9,1 y 7,5 GB) reducen el requisito.
- Despliegue: MLX-VLM (versión concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf` de `Blaizzy/mlx-vlm`), con servidor compatible con OpenAI mediante `python -m mlx_vlm server`. Las builds solo texto pueden ejecutarse en mlx-lm con menos memoria.
- Latencia y throughput: no disponibles; la model card no publica esas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B LayerFit TCQ 4-bit (esta build) | 30B densos | 1M | 96,0 % coincidencia, KL 0,061, GSM8K 194/200 | Apache 2.0 | MLX, Apple Silicon |
| Muse-Glimmer-1.5-30B LayerFit 4-bit | 30B densos | 1M | 94,0 % coincidencia, KL 0,086, GSM8K 193/200 | Apache 2.0 | MLX, sin código extra |
| Muse-Glimmer-1.5-30B MLX 8-bit | 30B densos | 1M | 99,1 % coincidencia, KL 0,011, GSM8K 193/200 | Apache 2.0 | MLX, 33,4 GB |
| Muse-Glimmer-1.5-30B BF16 (Meta) | 30B densos | 1M | Referencia de precisión completa | Apache 2.0 | Pesos originales |

No se dispone de datos de modelos de otros fabricantes con los que comparar en la información proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: el decodificador `glimmer_trellis.py` se ejecuta desde el repositorio, lo que implica confiar en código remoto.
- Solo Apple Silicon: el formato TCQ con decodificación en GPU está implementado para MLX; no hay soporte para llama.cpp, vLLM ni TGI.
- Dependencia de una versión concreta de MLX-VLM (commit `fe418e09...`); versiones distintas pueden no cargar el modelo.
- La cuantización introduce deriva: 96,0 % de coincidencia en respuestas propias y 91,3 % en documentos frente al BF16, con KL 0,061; en tareas sensibles a la precisión puede degradarse más que la build de 8 bits.
- Las builds solo texto no procesan imágenes; para visión hay que usar MLX-VLM y descargar el add-on de 1,7 GB.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada, aunque son inherentes a los modelos de lenguaje de 30B.
- Idiomas soportados sin documentar: no se puede garantizar calidad multilingüe fuera de los idiomas de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de Meta por si añaden restricciones.
- La model card mide fidelidad con prompts y documentos propios del autor; las cifras de GSM8K (194/200) no equivalen a benchmarks completos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
