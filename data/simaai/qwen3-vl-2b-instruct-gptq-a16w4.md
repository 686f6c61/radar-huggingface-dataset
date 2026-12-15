# simaai/Qwen3-VL-2B-Instruct-GPTQ-a16w4

## Resumen

Qwen3-VL-2B-Instruct-GPTQ-a16w4 es una compilación del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, publicada por sima.ai para su plataforma de hardware Modalix. Se trata de un modelo de visión-lenguaje (image-text-to-text) de 2.000 millones de parámetros, pre-cuantizado con GPTQ y compilado en formato A16W4 (activaciones BF16, pesos INT4) para ejecutarse en aceleradores de borde SiMa.ai.

El problema que resuelve es la inferencia multimodal eficiente en dispositivos embebidos con presupuesto de memoria y cómputo reducidos: el modelo acepta una imagen de 448x448 píxeles y un prompt de texto, y genera una respuesta de texto. Es relevante ahora porque permite llevar capacidades de visión por computador y razonamiento textual a hardware de borde sin depender de la nube, con una ventana de contexto de 4.096 tokens y tasas de generación superiores a 30 tokens por segundo medidas en el propio dispositivo.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 11,6 GB. El modelo está disponible en Hugging Face bajo el identificador `simaai/Qwen3-VL-2B-Instruct-GPTQ-a16w4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal visión-lenguaje) |
| Parametros totales | 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (compilado); recompilable a 8.192 tokens |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos INT4) con excepciones de precisión mixta; pre-cuantización GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para SiMa.ai Modalix (LLiMa); no disponible el formato exacto de fichero |
| Resolución de entrada | 448x448 fija (fijada en compilación) |
| Librería | llima |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 11,6 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parámetros que combina un codificador de visión con un modelo de lenguaje para tareas image-text-to-text. La versión publicada por sima.ai no se ha reentrenado: se ha pre-cuantizado con GPTQ y compilado para el acelerador MLA de SiMa.ai Modalix, con un presupuesto de contexto de 4.096 tokens y resolución de imagen fija de 448x448.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF o DPO. La cuantización A16W4 mantiene activaciones en BF16 y pesos en INT4, conservando las excepciones de precisión mixta del checkpoint pre-cuantizado. La compilación fija la resolución de entrada en 448x448 para maximizar el rendimiento en el hardware objetivo; el contexto puede ampliarse a 8.192 tokens recompilando el checkpoint fuente con el script `compile.sh` incluido en el repositorio.

## Capacidades

- Generación de texto a partir de imágenes y prompts de texto (image-text-to-text).
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Razonamiento y generación de texto en el componente de lenguaje.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Asistente multimodal en el borde: el modelo puede responder preguntas sobre una imagen capturada por una cámara en un dispositivo Modalix, con una latencia de primer token de 0,20 s y una tasa de generación de 32,20 tokens/s, adecuado para interfaces interactivas locales sin conexión a la nube.
- Inspección visual en entornos industriales: con resolución fija de 448x448 y ejecución embebida, el modelo puede clasificar o describir defectos en piezas capturadas por cámaras fijas en líneas de producción, manteniendo los datos en el dispositivo.
- Accesibilidad y descripción de escenas: el modelo puede generar descripciones textuales de imágenes para usuarios con discapacidad visual en dispositivos portátiles, aprovechando su ventana de 4.096 tokens para mantener contexto de conversación.
- Automatización de documentación con imágenes: integrado mediante la API compatible con OpenAI u Ollama del servidor GenAI de SiMa.ai, el modelo puede procesar capturas de pantalla o fotografías de documentos y generar resúmenes o extraer información textual.
- Prototipado de aplicaciones VLM en hardware de borde: la aplicación de demostración GenAI Multimodal Assistant permite validar flujos de visión-lenguaje antes de desplegar en producción, con el modelo precompilado listo para usar.
- Análisis de imágenes en entornos con requisitos de privacidad: al ejecutarse íntegramente en Modalix, el modelo permite procesar imágenes sensibles sin enviarlas a servicios externos, cumpliendo con requisitos de soberanía de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona mediciones de rendimiento de inferencia en el dispositivo Modalix:

Generación solo de texto (batch size 1, `max_new_tokens=128`, medias aritméticas):

| Tokens de entrada | TTFT medio (s) | Tasa de generación media (tokens/s) |
|---:|---:|---:|
| 128 | 0,06 | 42,65 |
| 256 | 0,10 | 41,81 |
| 512 | 0,20 | 40,46 |
| 1024 | 0,42 | 38,28 |
| 2048 | 0,95 | 29,62 |
| 3072 | 1,87 | 27,33 |

Generación imagen + texto (una imagen de 448x448, cinco peticiones nuevas, medias aritméticas):

| Resolución de imagen | TTFT medio (s) | Tasa de generación media (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 448x448 | 0,20 | 32,20 | 3870 |

El TTFT en modo texto incluye el prefill del modelo de lenguaje y el primer token generado; en modo imagen incluye además la decodificación y preprocesado de la imagen, la codificación y proyección visual, el prefill y el primer token. La tasa de generación se mide tras el primer token.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat y la librería LLiMa instalados.
- VRAM estimada para inferencia: no disponible; el modelo está compilado para el acelerador MLA de Modalix, no para GPU convencional.
- GPU recomendadas: no aplica; no se ha publicado una versión ejecutable en GPU (la model card indica `inference: false` para el formato estándar).
- Cabe en GPU de consumo: no disponible; los artefactos están compilados exclusivamente para Modalix.
- Opciones de despliegue: CLI `llima run`, servidor GenAI con API compatible con OpenAI u Ollama, y la aplicación de demostración GenAI Multimodal Assistant.
- Latencia y throughput estimados: TTFT de 0,06 s a 1,87 s en modo texto según longitud de entrada; 0,20 s con imagen 448x448; tasas de generación de 27,33 a 42,65 tokens/s en texto y 32,20 tokens/s con imagen.
- Memoria: el contexto ampliado a 8.192 tokens incrementa los requisitos de KV-cache y debe caber en el dispositivo objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/Qwen3-VL-2B-Instruct-GPTQ-a16w4 | 2B | 4.096 (ampliable a 8.192) | 448x448 fija | Apache 2.0 | Solo Modalix (compilado) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | no disponible | Apache 2.0 | Hugging Face, ejecutable en GPU |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo base es el formato: la versión de sima.ai está cuantizada a A16W4 y compilada para Modalix, con resolución fija y contexto limitado a 4.096 tokens, mientras que el checkpoint original de Qwen no está compilado para ese hardware. No se dispone de datos de benchmarks comparativos entre ambas versiones.

## Limitaciones y advertencias

- Cuantización: el modelo está cuantizado a A16W4 para rendimiento en dispositivos embebidos; pueden producirse desviaciones menores respecto al modelo en precisión completa.
- Resolución fija: la entrada de imagen está fijada en 448x448 en tiempo de compilación, lo que limita el detalle disponible en imágenes de mayor resolución o con texto pequeño.
- Contexto limitado: los artefactos descargables usan 4.096 tokens; ampliar a 8.192 requiere recompilar y disponer de memoria suficiente para la KV-cache en el dispositivo.
- Dependencia de hardware: el modelo solo se ejecuta en SiMa.ai Modalix con el runtime Neat; no es portable a GPU convencional en el formato publicado.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad o tasas de alucinación para esta compilación.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ejecución está restringida al hardware Modalix.
- Tool calling y agentes: no hay información que confirme soporte de function calling ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simaai/Qwen3-VL-2B-Instruct-GPTQ-a16w4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Aplicación de demostración GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Tutorial para servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Tutorial para ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
