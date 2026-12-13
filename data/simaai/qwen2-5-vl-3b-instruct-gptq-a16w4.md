# simaai/Qwen2.5-VL-3B-Instruct-GPTQ-a16w4

## Resumen

Qwen2.5-VL-3B-Instruct-GPTQ-a16w4 es una compilación del modelo multimodal Qwen2.5-VL-3B-Instruct de Alibaba Qwen, publicada por SiMa.ai y optimizada específicamente para su plataforma de hardware embebido Modalix. No se trata de un modelo nuevo ni de un fine-tuning: es el checkpoint original de 3.000 millones de parámetros, pre-cuantizado con GPTQ en formato A16W4 (activaciones BF16, pesos del modelo de lenguaje en INT4) y posteriormente compilado con el compilador de SiMa.ai y el runtime LLiMa para ejecutarse sobre la NPU de Modalix.

La relevancia de esta ficha radica en que ilustra el patrón de despliegue de modelos generativos multimodales en silicio de borde (edge AI). Frente a las alternativas de servidor (vLLM, TGI), aquí el artefacto descargable no son pesos en safetensors interpretables por transformers, sino un binario compilado con resolución de imagen fijada en 448x448 y una ventana de contexto limitada a 4.096 tokens, con métricas de latencia y throughput medidas sobre el dispositivo.

El modelo hereda la arquitectura Qwen2.5-VL (transformer con vision encoder ViT y módulo de proyección multimodal) y la licencia qwen-research del modelo base, lo que condiciona su uso comercial. El repositorio ocupa 34,1 GB, coherente con un paquete de compilación que incluye artefactos del runtime además de los pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal con vision encoder y proyeccion; detalles internos no disponibles en la model card) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (build publicado; recompilable a 8.192) |
| Tipos de cuantizacion | A16W4: activaciones BF16, pesos del LM en INT4, con excepciones de precision mixta heredadas del checkpoint pre-cuantizado con GPTQ |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen2.5-VL) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | Artefactos compilados para LLiMa / SiMa.ai Modalix (no safetensors ni GGUF) |
| Resolucion de imagen | 448x448 fija, definida en tiempo de compilacion |
| Hardware objetivo | SiMa.ai Modalix (NPU embebida) |
| Runtime | LLiMa sobre Neat Runtime |
| Tamano del repositorio | 34,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que combina un codificador visual con el modelo de lenguaje Qwen2.5 de 3B parámetros para tareas image-text-to-text. La model card de esta compilación no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; esos datos deben consultarse en la model card de Qwen/Qwen2.5-VL-3B-Instruct.

La aportación técnica de este repositorio es el pipeline de despliegue: cuantización GPTQ previa del checkpoint, compilación con SiMa Model Compiler y ejecución mediante LLiMa. La compilación fija dos restricciones de diseño: la resolución de entrada se congela en 448x448 y el presupuesto de contexto se limita a 4.096 tokens, que incluyen tanto entrada como tokens generados. El repositorio incluye un script `compile.sh` que permite reconstruir el artefacto con `--max_num_tokens 8192`, a cambio de un mayor consumo de memoria de la caché KV, que debe caber en el dispositivo.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Procesamiento de una imagen de 448x448 junto a un prompt de texto en una sola petición.
- Generación de texto puro sin imagen, con el componente de lenguaje ejecutándose de forma independiente.
- Conversación multi-turno dentro del límite de 4.096 tokens compartidos entre entrada y salida.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (código, matemáticas, multilingüismo) en la medida en que la cuantización INT4 y la compilación las preserven; la model card no proporciona evaluaciones que lo cuantifiquen.
- Servicio mediante APIs compatibles con OpenAI u Ollama a través del flujo GenAI server de SiMa.ai.
- Soporte de tool calling y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en dispositivo embebido: el modelo responde a preguntas sobre una imagen capturada por una cámara conectada a Modalix, con un TTFT medio de 0,48 s para una imagen de 448x448 y ~30 tokens/s de generación, adecuado para interacción en tiempo casi real sin depender de la nube.
- Inspección visual en el borde: clasificación y descripción de imágenes industriales o de producto en la propia línea de producción, aprovechando que el artefacto está compilado para una NPU de bajo consumo y no requiere conectividad externa.
- Extracción de información de documentos escaneados: lectura de formularios o etiquetas renderizados a 448x448 y generación de campos estructurados en texto, con la ventaja de que los datos no salen del dispositivo.
- Automatización de accesibilidad: descripción de imágenes para usuarios con discapacidad visual en aplicaciones locales, con latencia de primera respuesta inferior a medio segundo.
- Prototipado de asistentes conversacionales con contexto visual: diálogos de varios turnos donde el usuario adjunta una imagen y continúa la conversación, dentro del presupuesto de 4.096 tokens.
- Validación de pipelines de despliegue edge: uso del CLI `llima run` y del servidor GenAI compatible con OpenAI para verificar la integración de modelos VLM en infraestructura SiMa.ai antes de pasar a producción.
- Demo de asistente multimodal: el repositorio referencia la aplicación GenAI Multimodal Assistant de SiMa.ai, pensada para mostrar el modelo funcionando de extremo a extremo sobre Modalix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento en el dispositivo Modalix, con batch size 1 y `max_new_tokens=128`, en modo texto:

| Tokens de entrada | TTFT medio (s) | Velocidad de generacion (tokens/s) |
|---:|---:|---:|
| 128 | 0,10 | 30,08 |
| 256 | 0,18 | 29,99 |
| 512 | 0,36 | 29,59 |
| 1024 | 0,72 | 28,59 |
| 2048 | 1,58 | 25,33 |
| 3072 | 2,85 | 23,83 |

Mediciones imagen + texto (una imagen de 448x448, extremo a extremo incluyendo decodificación, preprocesado, vision encoding, proyección, prefill y primer token):

| Resolucion de imagen | TTFT medio (s) | Velocidad de generacion (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 448 x 448 | 0,48 | 30,19 | 97 |

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat instalado; no se ejecuta en GPU convencional ni en CPU genérica con este artefacto.
- VRAM estimada: no aplica en el sentido habitual; el modelo consume memoria del dispositivo Modalix y la caché KV debe caber en él (la model card advierte que ampliar el contexto a 8.192 tokens incrementa ese requisito).
- GPU recomendadas: no disponible; el artefacto no está pensado para A100, H100 ni RTX 4090.
- Despliegue en GPU de consumo: no soportado con estos artefactos compilados. Para ese escenario habría que usar el checkpoint original Qwen2.5-VL-3B-Instruct con otro runtime.
- Opciones de despliegue: CLI `llima run`, servidor GenAI con API compatible con OpenAI u Ollama, y llamadas directas a VLM según los tutoriales de SiMa.ai.
- Almacenamiento: el repositorio ocupa 34,1 GB; se descarga a `/media/nvme/llima/models` o vía `scp` desde un host.
- Latencia y throughput: TTFT de 0,10 s con 128 tokens de entrada y 0,48 s con imagen de 448x448; generación sostenida en torno a 30 tokens/s con prompts cortos, degradándose a 23,83 tokens/s con 3.072 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion de imagen | Licencia | Despliegue |
|---|---|---|---|---|---|
| simaai/Qwen2.5-VL-3B-Instruct-GPTQ-a16w4 | 3B | 4.096 (8.192 recompilando) | 448x448 fija | qwen-research | Solo SiMa.ai Modalix (LLiMa) |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | dinamica (modelo original) | qwen-research | GPU/CPU con transformers, vLLM, etc. |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | dinamica | qwen-research | GPU con transformers, vLLM, etc. |

La comparación relevante es contra el checkpoint original: misma arquitectura y licencia, pero el original ofrece resolución dinámica y contexto mayor, mientras que esta compilación sacrifica flexibilidad a cambio de ejecución sobre NPU embebida con latencias medidas por debajo del segundo. No se dispone de datos de benchmarks comparativos entre ambos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Cuantización A16W4: la model card reconoce posibles desviaciones menores respecto al modelo de precisión completa; no se cuantifica la pérdida de calidad.
- Resolución fija de 448x448 impuesta en compilación: imágenes de mayor resolución deben redimensionarse, lo que puede degradar la lectura de texto pequeño o detalles finos.
- Contexto efectivo de 4.096 tokens compartido entre entrada y salida; las conversaciones largas o prompts con muchas imágenes quedan truncados.
- Dependencia total del hardware SiMa.ai Modalix y del runtime Neat/LLiMa; no hay portabilidad a otros entornos con este artefacto.
- Licencia qwen-research: restricciones para uso comercial heredadas del modelo base; conviene revisar los términos antes de un despliegue en producto.
- Idiomas soportados no documentados en esta model card; deben consultarse en la del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B parámetros, no mitigado por la compilación.
- Sesgos conocidos: no documentados en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/Qwen2.5-VL-3B-Instruct-GPTQ-a16w4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/66285546d2b821cf421d4f5eb2576359d3770cd3/LICENSE
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
