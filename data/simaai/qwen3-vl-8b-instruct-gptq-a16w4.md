# simaai/Qwen3-VL-8B-Instruct-GPTQ-a16w4

## Resumen

Qwen3-VL-8B-Instruct-GPTQ-a16w4 es una compilación del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, optimizada y empaquetada por SiMa.ai para su plataforma de hardware embebido Modalix. El modelo original es un transformer de 8.000 millones de parámetros que procesa entradas de imagen y texto y genera texto, y esta variante lo cuantiza a A16W4 (activaciones en BF16, pesos del componente de lenguaje en INT4) tras un paso previo de cuantización GPTQ.

La relevancia de esta ficha es acotada: no es una versión genérica para servidores con GPU, sino un artefacto precompilado para ejecutarse en aceleradores SiMa.ai Modalix mediante el runtime LLiMa y la CLI `llima`. El contexto compilado queda fijado en 4096 tokens y la resolución de imagen en 448x448, lo que refleja un compromiso explícito entre capacidades del modelo base y eficiencia en un dispositivo embebido.

El repositorio ocupa 54,4 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Para desarrolladores que trabajen con despliegue en el borde (edge) sobre hardware SiMa.ai, es un punto de partida listo para usar; para el resto de escenarios de inferencia en GPU, conviene acudir al checkpoint original `Qwen/Qwen3-VL-8B-Instruct`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, vision-language) |
| Parametros totales | 8B (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (compilado; recompilable a 8192) |
| Tipos de cuantizacion | A16W4: activaciones BF16, pesos del LM en INT4; cuantización previa GPTQ con excepciones de precisión mixta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados para LLiMa / SiMa.ai Modalix (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de la familia Qwen3-VL, con un codificador de visión acoplado a un modelo de lenguaje de 8.000 millones de parámetros. En esta variante de SiMa.ai, el componente de lenguaje se cuantiza a INT4 (con GPTQ aplicado antes de la compilación y excepciones de precisión mixta retenidas del checkpoint pre-cuantizado), mientras las activaciones permanecen en BF16. La compilación fija la resolución de entrada en 448x448 y el presupuesto de contexto en 4096 tokens (entrada más generación), con la posibilidad de recompilar a 8192 tokens mediante el script `compile.sh` incluido en el repositorio.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas del checkpoint original más allá de lo que implica la cuantización A16W4 y la compilación para el acelerador MLA de SiMa.ai.

## Capacidades

- Generación de texto condicionada a imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de una imagen de entrada a resolución fija 448x448 junto con un prompt textual.
- Generación de texto libre multi-turno dentro del presupuesto de 4096 tokens.
- Capacidades de razonamiento y conocimiento general heredadas del modelo base Qwen3-VL-8B-Instruct (no cuantificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante compilada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados en el repositorio).
- Modo "thinking": no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal en dispositivo embebido: el modelo puede recibir una imagen de 448x448 y un prompt de texto y generar una respuesta descriptiva en el propio dispositivo Modalix, sin depender de la nube, con TTFT de 0,63 s y 13,23 tokens/s medidos en imagen+texto.
- Inspección visual en el borde para líneas de producción: con una cámara que entregue frames a 448x448, el modelo puede describir el estado de una pieza o identificar anomalías visibles, integrándose en un flujo local con la CLI `llima` o mediante la API compatible con OpenAI/Ollama del servidor GenAI de SiMa.ai.
- Transcripción y resumen de documentos escaneados: para facturas, etiquetas o formularios fotografiados, el modelo extrae y resume información textual; el presupuesto de 4096 tokens limita el tamaño del documento y de la respuesta, pero es suficiente para documentos breves.
- Generación de texto puro en el dispositivo: con la componente de lenguaje sola, el modelo puede atender tareas de redacción, resumen o clasificación textual con TTFT entre 0,23 s (128 tokens de entrada) y 7,07 s (3072 tokens de entrada) y tasas de generación de 10,47 a 13,29 tokens/s.
- Automatización de atención al usuario en kioscos o terminales: el modelo gestiona conversaciones con imagen opcional (por ejemplo, foto de un recibo o de un producto) y responde en local, evitando el envío de datos a servicios externos.
- Prototipado de aplicaciones GenAI multimodales: la demo "GenAI Multimodal Assistant" de SiMa.ai permite validar flujos de visión+lenguaje sobre Modalix con este modelo precompilado, útil para evaluar latencias reales antes de pasar a producción.
- Evaluación comparativa de cuantización A16W4: investigadores pueden medir la degradación de precisión frente al checkpoint original Qwen3-VL-8B-Instruct en tareas de descripción de imagen y VQA, usando el modelo como referencia de despliegue embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento en Modalix:

Generación solo texto (batch size 1, `max_new_tokens=128`, medias aritméticas):

| Tokens de entrada | TTFT medio (s) | Tasa de generación media (tokens/s) |
|---:|---:|---:|
| 128 | 0,23 | 13,29 |
| 256 | 0,43 | 13,23 |
| 512 | 0,87 | 13,01 |
| 1024 | 1,78 | 12,59 |
| 2048 | 3,93 | 10,83 |
| 3072 | 7,07 | 10,47 |

Generación imagen + texto (una imagen 448x448, cinco peticiones nuevas, medias aritméticas):

| Resolución de imagen | TTFT medio (s) | Tasa de generación media (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 448 × 448 | 0,63 | 13,23 | 281 |

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con CLI `sima-cli` y runtime Neat (que incluye LLiMa).
- VRAM estimada para inferencia: no disponible como cifra de VRAM; el modelo se ejecuta en el acelerador MLA de Modalix, no en GPU convencional.
- GPU recomendadas: no aplica; el artefacto está compilado para Modalix. Para ejecutar el modelo base Qwen3-VL-8B-Instruct en GPU se requiere acudir al checkpoint original.
- Cabe en consumer GPU: no, esta variante no está pensada para GPU de consumo; el formato de pesos es específico de LLiMa.
- Opciones de despliegue: CLI `llima run Qwen3-VL-8B-Instruct-GPTQ-a16w4`; servidor GenAI de SiMa.ai con API compatible con OpenAI u Ollama; demo GenAI Multimodal Assistant.
- Almacenamiento: el repositorio ocupa 54,4 GB; por defecto los modelos se ubican en `/media/nvme/llima/models` (configurable con `LLIMA_MODELS_PATH`).
- Latencia y throughput: TTFT de 0,23 s a 7,07 s en texto según longitud de entrada; 0,63 s con imagen 448x448; generación de 10,47 a 13,29 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución de imagen | Licencia | Plataforma de despliegue | Rendimiento publicado |
|---|---|---|---|---|---|---|
| simaai/Qwen3-VL-8B-Instruct-GPTQ-a16w4 | 8B | 4096 (recompilable a 8192) | 448x448 fija | Apache 2.0 | SiMa.ai Modalix (LLiMa) | TTFT 0,23–7,07 s en texto; 0,63 s con imagen; 10,47–13,29 tok/s |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | GPU estándar (vLLM, TGI, etc.) | no disponible en esta ficha |
| Otras variantes cuantizadas de Qwen3-VL-8B (GPTQ/AWQ/GGUF) | 8B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (heredada) | GPU, CPU o edge según formato | no disponible en esta ficha |

La comparativa se limita al modelo base y a variantes cuantizadas de la misma familia; no se dispone de datos de benchmarks de precisión para establecer diferencias cuantitativas de calidad entre ellas.

## Limitaciones y advertencias

- Cuantización A16W4: aunque la model card afirma que mantiene alta precisión, pueden aparecer desviaciones menores respecto al modelo en precisión completa; no se publican métricas de esa degradación.
- Resolución fija 448x448: cualquier imagen debe redimensionarse a ese tamaño; se pierde detalle en imágenes de alta resolución y no se admite entrada a otras resoluciones.
- Contexto limitado a 4096 tokens (entrada más generación): insuficiente para documentos largos o conversaciones extensas; se puede recompilar a 8192 tokens, pero aumenta el uso de KV-cache y debe caber en el dispositivo.
- Dependencia de hardware propietario: solo se ejecuta en SiMa.ai Modalix con runtime Neat/LLiMa; no es portable a GPU, CPU ni otros aceleradores sin recompilación.
- Idiomas soportados no especificados en el repositorio; no se puede garantizar cobertura multilingüe más allá del comportamiento del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8B; no se documentan mitigaciones específicas en esta variante.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del runtime Neat/LLiMa y del compilador de SiMa.ai, que son productos separados del modelo.
- `inference: false` en los metadatos del repositorio: indica que no se ejecuta con la librería estándar de Hugging Face Transformers; requiere el flujo LLiMa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simaai/Qwen3-VL-8B-Instruct-GPTQ-a16w4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Tutorial para servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Tutorial para ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
