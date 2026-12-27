# SkrOYC/diffusiongemma-26B-A4B-it

## Resumen

DiffusionGemma 26B A4B it es un modelo multimodal generativo de Google DeepMind basado en la arquitectura Gemma 4 de tipo Mixture-of-Experts (MoE), que sustituye la generación autoregresiva token a token por difusión discreta de texto sobre bloques de tokens denominados canvas. El modelo procesa entradas de texto, imagen y vídeo y produce texto, con una longitud de canvas de 256 tokens y una ventana de contexto de hasta 256K tokens.

Su relevancia radica en la velocidad de decodificación: al desnoisar en paralelo bloques de 256 tokens con atención bidireccional, genera entre 15 y 20 tokens por pasada hacia delante y supera los 1100 tokens por segundo en configuraciones de batch pequeño sobre H100 en FP8. Con 25,2B de parámetros totales y 3,8B activos (8 expertos activos de 128 más uno compartido), mantiene una huella de memoria reducida para ejecución local.

El repositorio publicado por SkrOYC (identificador `SkrOYC/diffusiongemma-26B-A4B-it`) es un espejo o redistribución del modelo original `google/diffusiongemma-26B-A4B-it`, con licencia Apache 2.0 y pipeline `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con difusion discreta de texto, MoE disperso y atencion bidireccional sobre canvas |
| Parametros totales | 25,2B (segun model card; el identificador del repo indica 26B A4B) |
| Parametros activos | 3,8B |
| Longitud de contexto | Hasta 256K tokens (ventana deslizante de 1024 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; se menciona uso de FP8 en los datos de rendimiento |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (enlaza a licencia Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DiffusionGemma emplea un encoder autoregresivo que procesa y cachea el contexto del prompt, junto con un decoder que aplica atención bidireccional sobre el bloque de generación (canvas). Durante la inferencia se usa muestreo multi-canvas: el decoder desnoisa iterativamente un bloque completo de tokens mediante un sampler de difusión y, una vez desnoisado, el encoder lo procesa y lo añade a la caché KV antes de generar el siguiente canvas. La atención bidireccional sobre el canvas accede al contexto cacheado mediante cross-attention. El modelo consta de 30 capas, vocabulario de 262K tokens, 8 expertos activos de 128 totales más uno compartido, y un encoder de visión de aproximadamente 550M de parámetros.

La model card indica que el modelo se construye sobre los avances arquitectónicos de Gemma 4 e incluye modo de razonamiento configurable (thinking) y soporte nativo de system prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto de alta velocidad mediante desnoisado paralelo de un canvas de 256 tokens.
- Razonamiento configurable en modo thinking.
- Comprensión de imagen: detección de objetos, análisis de gráficos, OCR multilingüe, reconocimiento de escritura manual, understanding de pantallas e interfaces y pointing.
- Análisis de documentos y PDF.
- Procesamiento de entradas multimodales intercaladas de texto, imagen (con soporte de aspecto y resolución variables) y vídeo.
- Contexto largo de hasta 256K tokens.
- Cómputo adaptativo según la complejidad de la tarea (menos pasos de desnoisado en tareas estructuradas como código).
- Soporte nativo de system prompt para conversaciones más controlables.

## Casos de uso

- Procesamiento y extracción de documentos: el modelo puede analizar PDF escaneados mediante OCR multilingüe y reconocimiento de escritura manual, y estructurar el contenido en texto, con la ventaja de una ventana de 256K tokens para documentos extensos.
- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo gracias a los 256K tokens de ventana y al soporte de system prompt para guiar el comportamiento del asistente.
- Análisis de pantallas e interfaces: identificación de elementos UI y pointing permite automatizar tareas de navegación o control de aplicaciones accesibles mediante capturas de pantalla.
- Generación de código de baja latencia: el cómputo adaptativo reduce los pasos de desnoisado en tareas estructuradas, lo que permite integrar el modelo en pipelines interactivos de asistencia a la programación.
- Comprensión de gráficos y dashboards: análisis de gráficas e informes visuales para generar resúmenes automatizados o extraer series de datos.
- Procesamiento de vídeo para resumen: al aceptar entradas de vídeo intercaladas con texto, puede generar descripciones o resúmenes de contenido audiovisual.
- Evaluación médica sobre imagen: la model card incluye resultados en MedXPertQA MM, lo que indica uso previsto para preguntas sobre imágenes clínicas, con las cautelas de licencia y validación sanitaria correspondientes.

## Benchmarks y rendimiento

Resultados de la model card para DiffusionGemma 26B A4B frente a Gemma 4 26B A4B, con sampler Entropy Bound (EB):

| Benchmark | DiffusionGemma 26B A4B | Gemma 4 26B A4B |
|---|---|---|
| MMLU Pro | 77,6% | 82,6% |
| AIME 2026 sin herramientas | 69,1% | 88,3% |
| LiveCodeBench v6 | 69,1% | 77,1% |
| Codeforces ELO | 1429 | 1718 |
| GPQA Diamond | 73,2% | 82,3% |
| Tau2 (media de 3) | 56,2% | 68,2% |
| HLE sin herramientas | 11,0% | 8,7% |
| HLE con búsqueda | 11,9% | 17,2% |
| BigBench Extra Hard | 47,6% | 64,8% |
| MMMLU | 81,5% | 86,3% |
| MMMU Pro (vision) | 54,3% | 73,8% |
| OmniDocBench 1.5 (menor es mejor) | 0,319 | 0,149 |
| MATH-Vision | 70,5% | 82,4% |
| MedXPertQA MM | 49,0% | 58,1% |
| MRCR v2 8 needles 128k (media) | 32,0% | 44,1% |

En velocidad, la model card indica 15-20 tokens por pasada hacia delante y más de 1100 tokens por segundo en batch pequeño sobre H100 con FP8. El modelo de difusión supera a Gemma 4 en HLE sin herramientas (11,0% frente a 8,7%), pero queda por debajo en el resto de benchmarks del listado.

## Requisitos de hardware

- Parámetros activos de 3,8B, lo que permite ejecución en un único acelerador con memoria limitada; la model card indica que está optimizado para inferencia con batch pequeño y baja latencia.
- No se especifica en la información disponible la VRAM exacta por cuantización ni el tamaño de los pesos FP8 en el repositorio (51,7 GB).
- Los datos de velocidad se obtienen en H100 con FP8; no hay datos para GPU consumer como RTX 4090 en la información proporcionada.
- Opciones de despliegue: librería transformers y compatibilidad con endpoints (`endpoints_compatible` en los tags); no se documentan llama.cpp ni vLLM en la información disponible.
- Latencia y throughput: más de 1100 tokens por segundo en H100 FP8 con batch pequeño; sin datos para otros entornos.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento ref. | Licencia |
|---|---|---|---|---|
| DiffusionGemma 26B A4B it | 25,2B totales / 3,8B activos | 256K tokens | MMLU Pro 77,6%; GPQA Diamond 73,2% | Apache 2.0 |
| Gemma 4 26B A4B | No disponible en la información | No disponible | MMLU Pro 82,6%; GPQA Diamond 82,3% | Apache 2.0 |
| Otros modelos de difusión de texto open weights | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado en la model card es Gemma 4 26B A4B, del que DiffusionGemma hereda la base MoE y frente al cual sacrifica precisión de razonamiento y visión a cambio de velocidad de decodificación.

## Limitaciones y advertencias

- El modelo obtiene puntuaciones inferiores a Gemma 4 26B A4B en la mayoría de benchmarks de razonamiento, matemáticas, código y visión (por ejemplo, AIME 2026 sin herramientas 69,1% frente a 88,3%, o MMMU Pro 54,3% frente a 73,8%).
- El rendimiento en contexto largo es limitado: MRCR v2 a 128K con 8 needles alcanza 32,0% frente a 44,1% del modelo base, pese a declarar 256K de ventana.
- La cuantización recomendada en benchmarks es FP8; no se han publicado datos sobre degradación con otras cuantizaciones.
- La licencia Apache 2.0 enlaza a la licencia Gemma 4: conviene comprobar los términos específicos del enlace para uso comercial y despliegue.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe más allá de MMMLU (81,5%) no está caracterizado.
- La ficha corresponde a un repositorio con 0 descargas y 0 likes, publicado el mismo día de su creación; no hay verificación independiente de pesos ni de reproducibilidad.
- En la model card se menciona soporte de vídeo en la descripción general, pero la tabla de modalidades soportadas solo lista texto e imagen.
- Riesgo de alucinación estándar en modelos generativos: el modo de difusión desnoisa bloques completos y puede producir contenido inconsistente en respuestas largas sin validación externa.

## Enlaces

- Repositorio del espejo: https://huggingface.co/SkrOYC/diffusiongemma-26B-A4B-it
- Modelo original en Hugging Face: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/
- Documentación: https://ai.google.dev/gemma/docs/diffusiongemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de DeepMind Gemma: https://deepmind.google/models/gemma/
- Imagen de portada: https://gemma.ai/assets/diffusiongemma/diffusiongemma_banner.png
