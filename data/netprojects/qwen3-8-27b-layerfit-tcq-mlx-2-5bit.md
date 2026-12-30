# netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit es una compilación cuantizada a 2,5 bits del modelo Qwen3.8-27B de Alibaba Cloud, preparada por NetProjects para ejecutarse en Apple Silicon mediante MLX. El modelo base es un vision-language model denso orientado a programación, razonamiento, uso de herramientas e imágenes; esta versión reduce el peso del modelo de texto a 8,49 GiB (descarga total de 10,1 GB) para que pueda ejecutarse en Macs con 24 GB de memoria unificada o más.

La cuantización emplea LayerFit TCQ (trellis-coded quantization), que codifica los pesos conjuntamente a lo largo de un trellis en lugar de cuantizarlos de forma independiente, y después ajusta las escalas contra las respuestas del modelo original. El resultado son 2,71 bits de media en el modelo de texto, con KL de 0,0713 frente a la versión BF16 de Qwen y un 88,2 % de coincidencia en el siguiente token.

Es relevante porque demuestra que un modelo de 27B con visión y tool calling puede caber en un portátil Apple Silicon con calidad aceptable, usando un decodificador personalizado (`qwen_trellis.py`) que desempaqueta los pesos en la GPU durante la multiplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (familia Qwen3.5/Qwen3.8), decodificador trellis personalizado `qwen_trellis.py` |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (se probó con prompts de 4.096 tokens) |
| Tipos de cuantizacion | 2,5 bits LayerFit TCQ (media 2,71 bits en el modelo de texto; 2-3,5 bits en MLP, 2,5-4 bits en atención; embeddings y cabeza de salida a 4 bits; vision tower en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 10,0 GB; modelo de texto 8,49 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso multimodal de la familia Qwen3.5/Qwen3.8, con torre de visión y capacidad de tool calling. Esta build conserva la arquitectura original pero sustituye el decodificador estándar por `qwen_trellis.py`, que desempaqueta los pesos cuantizados con trellis directamente en la GPU durante la operación de multiplicación. La cuantización LayerFit asigna bits de forma no uniforme por capa: entre 2 y 3,5 bits en las capas MLP y entre 2,5 y 4 bits en las capas de atención, con una media global de 2,71 bits.

El proceso de creación parte de la revisión `37561816` de los pesos de Qwen. Cada capa del lenguaje se codifica conjuntamente a lo largo de un trellis y luego se ajustan las escalas contra las respuestas del modelo original. Los embeddings y la cabeza de salida se mantienen a 4 bits, y la torre de visión permanece en bfloat16. El formato STQ y la herramienta de redondeo provienen de Sushi (MIT). La receta completa está en `layerfit-recipe.json`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo thinking (etiquetas think) según la model card original de Qwen.
- Generación de código y matemáticas (se reporta GSM8K 192/200 en modo greedy sin thinking).
- Comprensión de imágenes y entrada image-text-to-text (pipeline `image-text-to-text`).
- Tool calling y function calling verificados en mlx-tcq, MLX-VLM y oMLX.
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Compatibilidad con servidor compatible OpenAI en mlx-tcq y MLX-VLM.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar funciones y parches directamente en un MacBook con Apple Silicon, sin enviar código a la nube, gracias a sus pesos MLX de 10,1 GB y al soporte de tool calling.
- Automatización de tareas de agente en local: con tool calling y multi-step reasoning, se puede integrar en flujos que consulten APIs o ejecuten comandos en un entorno de desarrollo personal.
- Análisis de imágenes y documentos en portátil: la torre de visión en bfloat16 permite entrada image-text-to-text para describir capturas, diagramas o documentos sin conexión.
- Prototipado de pipelines RAG y agentes: el servidor compatible OpenAI de mlx-tcq (`--port 8000`) permite sustituir endpoints en desarrollo sin cambiar el código cliente.
- Evaluación de cuantizaciones para investigación: con KL 0,0713 y 88,2 % de coincidencia en el siguiente token, sirve como referencia reproducible de cuantización trellis a 2,5 bits.
- Despliegue privado de razonamiento y código en entornos sin GPU NVIDIA: al ejecutarse solo en MLX, cubre escenarios donde únicamente hay Apple Silicon disponible.
- Generación de código asistida en el IDE: con throughput de 34-36 tokens/s en un M5 Max, es viable para autocompletado y generación de funciones cortas.
- Procesamiento de prompts largos en local: con 4.096 tokens y pico de 13,7 GB, puede manejar contextos de trabajo moderados en análisis de documentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Bits medios (modelo de texto) | 2,71 |
| KL frente a Qwen BF16 | 0,0713 (fidelidad 93,1 % según QuantMark) |
| Coincidencia de siguiente token | 88,2 % |
| GSM8K (200 preguntas, greedy, sin thinking) | 192/200 |
| Tokens por segundo (M5 Max 128 GB) | 34-36 |
| Tokens de prompt por segundo (M5 Max 128 GB) | 414-710 |
| Memoria pico, prompt de 64 tokens | 10,7 GB |
| Memoria pico, prompt de 4.096 tokens | 13,7 GB |
| Memoria pico con `prefill_step_size=512`, prompt 4.096 | 12,1 GB |

No se han publicado en la información disponible resultados de MMLU, HumanEval u otros benchmarks del modelo base en esta build.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o más en Mac con Apple Silicon; 16 GB es posible pero justo (pico de 12,1 GB con prefill de 512 y prompt de 4.096 tokens).
- Descarga: 10,1 GB (modelo de texto 8,49 GiB).
- GPU compatibles: Apple Silicon (M1/M2/M3/M4/M5 y variantes Pro/Max/Ultra). No compatible con CUDA.
- No cabe en GPU consumer NVIDIA mediante MLX; no hay versión GGUF en la información proporcionada.
- Despliegue: mlx-tcq (recomendado, incluye servidor compatible OpenAI), MLX-VLM ≥0.8.6 con `trust_remote_code=True`, oMLX (con Trust Remote Code activado).
- Latencia y throughput medidos en MacBook Pro M5 Max (128 GB): 34-36 tokens/s de escritura y 414-710 tokens/s de lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Bits | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit (esta build) | 27B | MLX safetensors | 2,5 | Apache 2.0 | No disponible | 10,1 GB, GSM8K 192/200, KL 0,0713 |
| Qwen3.8-27B-LayerFit-MLX-4bit | 27B | MLX safetensors | 4 | Apache 2.0 | No disponible | Más compatible (LM Studio), mayor tamaño |
| Qwen3.8-27B-LayerFit-MLX-3bit | 27B | MLX safetensors | 3 | Apache 2.0 | No disponible | Compromiso entre tamaño y fidelidad |
| Qwen3.8-27B-LayerFit-MLX-2.5bit | 27B | MLX safetensors | 2,5 | Apache 2.0 | No disponible | Sin TCQ, compatible con LM Studio |
| Qwen/Qwen3.8-27B (original) | 27B | BF16 | 16 | Apache 2.0 | No disponible | Referencia de fidelidad, requiere mucha más memoria |

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce pérdida de calidad respecto a BF16: KL 0,0713 y 88,2 % de coincidencia en el siguiente token implican un 11,8 % de divergencias en la predicción.
- Requiere `trust_remote_code=True` para cargar `qwen_trellis.py`, lo que implica ejecutar código del repositorio del autor.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU.
- Con 16 GB de memoria unificada el margen es escaso (pico de 12,1-13,7 GB) y puede fallar con prompts largos.
- No se ha verificado el recuento de parámetros, el contexto máximo efectivo ni el rendimiento multilingüe.
- El modelo base es de Alibaba Cloud/Qwen; NetProjects no está afiliado a Alibaba Cloud, al equipo Qwen ni a Sushi.
- Licencia Apache 2.0: permite uso comercial con atribución; consultar `NOTICE` y `THIRD_PARTY_NOTICE.md`.
- Riesgo de alucinación propio de modelos cuantizados a baja precisión; validar salidas críticas.
- La model card no documenta sesgos específicos ni cobertura de idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio mlx-tcq: https://github.com/internet-projects/mlx-tcq
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Repositorio Sushi (STQ): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- QuantMark: https://kindlingai.github.io/quantmark/
- Build LayerFit 2.5-bit (LM Studio): https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Colección LayerFit builds: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
