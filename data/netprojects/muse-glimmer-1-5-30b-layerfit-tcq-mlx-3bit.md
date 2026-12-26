# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects para su ejecución en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y tareas de agente, con una ventana de contexto de 1 millón de tokens y un nivel de esfuerzo de razonamiento ajustable. Esta variante emplea la técnica LayerFit TCQ (trellis-coded quantization), que codifica los pesos de todas las capas del lenguaje a lo largo de un trellis a 3 bits por peso y ajusta después las escalas contra las respuestas del modelo original.

El resultado es un repositorio de 12,7 GB que conserva el 92,5 % de coincidencia de siguiente token con el modelo BF16 en las respuestas propias del modelo y el 85,6 % en documentos de prosa, código y matemáticas, con una divergencia KL de 0,129 en documentos y 192/200 aciertos en GSM8K. Frente a la cuantización LayerFit de 3 bits sin TCQ (13,9 GB), mejora la fidelidad en 1,2 GB menos de descarga y con velocidad de escritura similar. Es relevante porque permite ejecutar un modelo de 30B con capacidades de visión y tool calling en hardware de consumo de Apple, algo imposible con los pesos originales en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 3 bits por peso con LayerFit TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, con decodificador personalizado (`glimmer_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros de Meta, diseñado para programación y flujos de trabajo con agentes. Esta build no entrena el modelo desde cero: parte de la revisión `4bc2b40` de los pesos de Meta y aplica una cuantización LayerFit TCQ, que codifica conjuntamente los pesos de todas las capas del lenguaje a lo largo de un trellis a 3 bits por peso y después ajusta las escalas contra las respuestas del modelo original. El decodificador desempaqueta los pesos en la GPU dentro de la propia multiplicación, lo que evita una pasada de descompresión separada.

La cuantización TCQ incluye su propio decodificador (`glimmer_trellis.py`) dentro del repositorio, por lo que requiere ejecutarse con `trust_remote_code=True` en MLX-VLM. El modelo conserva las capacidades multimodales del original: el procesamiento de imágenes se delega en un complemento de visión separado (1,7 GB) que se descarga al enviar la primera imagen.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (`reasoning_effort` en `low`, `medium`, `high` o `xhigh`, siendo `xhigh` el valor por defecto).
- Generación de código y tareas de programación, su propósito principal según Meta.
- Razonamiento matemático (GSM8K con 192/200 aciertos en modo greedy sin razonamiento privado).
- Entrada de imágenes (pipeline image-text-to-text) mediante el complemento de visión.
- Tool calling y function calling.
- Flujos de agente y razonamiento multi-paso.
- Ventana de contexto de 1M tokens para documentos extensos.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código Python y otros lenguajes directamente en un MacBook con Apple Silicon, con 1M de contexto para incluir repositorios completos en el prompt y tool calling para ejecutar comandos o consultar documentación.
- Agente autónomo de múltiples pasos: con tool calling y esfuerzo de razonamiento configurable, puede encadenar llamadas a herramientas (búsqueda, ejecución de código, lectura de ficheros) en tareas de automatización, reduciendo el esfuerzo a `low` para pasos mecánicos y subiéndolo a `xhigh` para decisiones complejas.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o bases de código enteras sin trocear, con una fidelidad del 85,6 % de siguiente token respecto al BF16 en documentos de prosa y código.
- Atención al cliente con soporte de imágenes: el pipeline image-text-to-text permite recibir capturas de pantalla o fotos de productos y responder en conversaciones multi-turno, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Servidor compatible con OpenAI en red local: el comando `python -m mlx_vlm server` expone una API compatible con OpenAI en el puerto 8000, lo que permite integrar el modelo como backend de herramientas existentes (editores, chat, pipelines internos) sin adaptar clientes.
- Evaluación y prototipado de modelos en investigación: al ser una cuantización de 12,7 GB ejecutable en un MacBook, permite experimentar con un modelo de 30B y 1M de contexto en entornos sin GPU dedicada, con métricas publicadas de fidelidad (KL, coincidencia de siguiente token, GSM8K) para calibrar expectativas.
- Procesamiento de código en CI/CD: con tool calling y contexto largo, puede integrarse en pipelines para revisar diffs, generar tests o resumir cambios en repositorios grandes, ejecutándose en runners con Apple Silicon.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización, medidos el 21 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) contra la versión BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de token de prosa, código, matemáticas y otros idiomas no usados para construir la cuantización. Menor KL indica mayor fidelidad. GSM8K con decodificación greedy y respuesta directa sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,220 | 195/200 | 15,3 GB |
| **3-bit LayerFit TCQ (esta build)** | **12,7 GB** | **92,5 %** | **85,6 %** | **0,129** | **192/200** | **14,2 GB** |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,322 | 187/200 | 10,6 GB |
| 4-bit, pesos INT4 de Meta | 16,5 GB | 93,3 % | 84,4 % | 0,133 | 194/200 | 17,9 GB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 14,2 GB de pico medidos en las pruebas del autor con esta build de 12,7 GB.
- Hardware objetivo: Macs con Apple Silicon; las mediciones se realizaron en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en GPU de consumo de Apple: sí, con al menos 16 GB de memoria unificada recomendados para dejar margen al contexto y al complemento de visión (1,7 GB adicionales que se descargan al enviar la primera imagen).
- No está pensado para GPUs NVIDIA; el formato es MLX y requiere Apple Silicon. Para GPUs NVIDIA habría que usar los pesos originales de Meta con otra herramienta de cuantización.
- Opciones de despliegue: MLX-VLM (versión concreta del commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf` de Blaizzy/mlx-vlm), servidor compatible con OpenAI incluido en MLX-VLM (`python -m mlx_vlm server --trust-remote-code`), y oMLX activando Trust Remote Code.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica que la velocidad de escritura es similar a la build LayerFit de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit (esta build) | 30B denso | 1M | MLX 3-bit TCQ, 12,7 GB | 92,5 % respuestas propias, KL 0,129 | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit | 30B denso | 1M | MLX 3-bit, 13,9 GB | 88,2 % respuestas propias, KL 0,220 | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso | 1M | MLX 4-bit TCQ, 16,2 GB | 96,0 % respuestas propias, KL 0,061 | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M | MLX 8-bit, 33,4 GB | 99,1 % respuestas propias, KL 0,011 | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B (original de Meta) | 30B denso | 1M | BF16 | referencia | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce pérdida de fidelidad medible: 92,5 % de coincidencia de siguiente token en respuestas propias y 85,6 % en documentos, con KL de 0,129. Para tareas sensibles a la precisión exacta conviene valorar las builds de 4 o 5 bits.
- Requiere `trust_remote_code=True`, lo que ejecuta código personalizado (`glimmer_trellis.py`) incluido en el repositorio; hay que revisarlo antes de desplegarlo en entornos de producción.
- Depende de una versión concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`); versiones distintas pueden no soportar el formato TCQ.
- Solo funciona en Apple Silicon con MLX; no es portable a GPUs NVIDIA ni a CPU convencional sin reconvertir los pesos.
- El complemento de visión (1,7 GB) se descarga aparte al enviar la primera imagen, lo que añade latencia y consumo de memoria en el primer uso multimodal.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar el rendimiento en castellano sin evaluarlo.
- Sesgos conocidos y riesgo de alucinación del modelo base no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código personalizado deben cumplir también sus propios términos.
- El recuento de parámetros de 30B procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit con pesos INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- MLX-VLM (versión probada): https://github.com/Blaizzy/mlx-vlm/tree/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
