# simaai/LFM2-VL-450M-Autoround-a16w4

## Resumen

LFM2-VL-450M-Autoround-a16w4 es una compilación del modelo vision-lenguaje LFM2-VL-450M de Liquid AI, optimizada y empaquetada por SiMa.ai para ejecutarse sobre su plataforma de aceleración Modalix. El modelo original resuelve tareas de image-text-to-text (descripción de imágenes, respuesta a preguntas visuales, OCR asistido) con un tamaño reducido de 450 millones de parámetros, pensado para despliegue en el borde. Esta variante concreta no es un modelo nuevo: es el mismo checkpoint base pre-cuantizado con AutoRound y compilado para el hardware MLA de SiMa.ai.

La relevancia de esta ficha radica en que ejemplifica el flujo de despliegue de modelos generativos multimodales en silicio de borde. Frente a las versiones en formato safetensors o GGUF para GPU, este repositorio contiene artefactos compilados que solo funcionan con el runtime LLiMa/Neat de SiMa.ai sobre un dispositivo Modalix físico. La cuantización A16W4 (activaciones BF16, pesos INT4 en el decodificador de lenguaje) reduce la huella de memoria manteniendo excepciones de precisión mixta heredadas del checkpoint pre-cuantizado.

El contexto máximo compilado es de 4096 tokens (ampliable a 8192 recompilando con el script incluido), la resolución de entrada está fijada en 512x512 y el modelo se distribuye bajo licencia "other", lo que obliga a revisar los términos del modelo base de LiquidAI antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-VL (transformer vision-lenguaje, base LiquidAI/LFM2-VL-450M) |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (compilado); hasta 8192 recompilando |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos INT4), con excepciones de precision mixta; se menciona tambien A16W8 en limitaciones |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | artefactos compilados para runtime LLiMa/Neat de SiMa.ai (no safetensors ni GGUF) |
| Resolucion de entrada | 512x512 fija (compilada) |
| Hardware objetivo | SiMa.ai Modalix (acelerador MLA) |
| Tamano del repo | 7.0 GB |
| Libreria | llima |

## Arquitectura y entrenamiento

El modelo subyacente es LFM2-VL-450M de Liquid AI, una arquitectura vision-lenguaje que combina un codificador visual con un decodificador de lenguaje LFM2. La model card de esta compilación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí. Lo que sí documenta esta ficha es el proceso de optimización: el checkpoint fuente se pre-cuantizó con AutoRound y después se compiló con el compilador de modelos de SiMa.ai y el entorno LLiMa.

La innovación técnica de esta variante es la cuantización A16W4 con precisión mixta, que mantiene activaciones en BF16 y pesos del decodificador en INT4, preservando determinadas capas en mayor precisión para limitar la degradación. La compilación fija la resolución de imagen en 512x512 y el presupuesto de contexto en 4096 tokens para maximizar el throughput en el acelerador MLA. El script `compile.sh` incluido permite regenerar el artefacto con 8192 tokens de contexto, a costa de mayor memoria de KV-cache.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de escenas, respuesta a preguntas visuales y razonamiento básico sobre el contenido de una imagen.
- Procesamiento de una imagen de 512x512 junto a un prompt de texto en una sola petición multimodal.
- Generación de texto solo-texto (sin imagen), con el componente de lenguaje del modelo.
- Servicio mediante APIs compatibles con OpenAI y Ollama a través del flujo GenAI server de SiMa.ai.
- Ejecución local en dispositivo de borde sin dependencia de la nube.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo thinking explícito.

## Casos de uso

- Inspección visual en línea de producción: el modelo recibe una imagen de 512x512 de una cámara industrial y genera una descripción o respuesta a una pregunta de verificación, con TTFT de 0,10 s medido en Modalix, adecuado para bucles de control con requisitos de latencia estrictos.
- Asistente multimodal embebido: integrado mediante la demo GenAI Multimodal Assistant de SiMa.ai, permite conversaciones imagen-texto en un dispositivo de borde sin conexión a internet.
- Etiquetado automático de imágenes en campo: despliegue en equipos remotos que capturan imágenes y generan descripciones textuales para su posterior indexación, aprovechando el bajo consumo del acelerador MLA.
- Respuesta a preguntas sobre documentación escaneada: con la resolución fija de 512x512 y 4096 tokens de contexto, el modelo puede responder preguntas sobre formularios o capturas simplificadas en puntos de atención.
- Prototipado de aplicaciones VLM en hardware SiMa.ai: el repositorio sirve como artefacto de referencia para validar pipelines de compilación, cuantización AutoRound y despliegue con `llima run` antes de pasar a modelos mayores.
- Generación de texto en el borde: usando solo el decodificador, con tasas de 221 tokens/s a 128 tokens de entrada y 161 tokens/s a 3072 tokens, útil para asistentes de texto de baja latencia en dispositivos Modalix.
- Validación de cuantización: comparar salidas del artefacto A16W4 frente al checkpoint completo para decidir si la pérdida de precisión es aceptable en una aplicación concreta.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de latencia y throughput en Modalix con batch size 1, cuatro muestras por longitud y `max_new_tokens=128`:

| Entrada (tokens) | TTFT medio (s) | Tasa de generación (tokens/s) |
|---:|---:|---:|
| 128 | 0,02 | 221,14 |
| 256 | 0,03 | 218,72 |
| 512 | 0,05 | 212,60 |
| 1024 | 0,10 | 203,55 |
| 2048 | 0,21 | 173,59 |
| 3072 | 0,39 | 161,39 |

Generación imagen + texto (una imagen 512x512, cinco peticiones nuevas, extremo a extremo incluyendo decodificación y preprocesado de imagen, codificación visual, proyección y prefill):

| Resolución | TTFT medio (s) | Tasa de generación (tokens/s) | Tokens generados medios |
|---:|---:|---:|---:|
| 512x512 | 0,10 | 211,59 | 151 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con acelerador MLA; el modelo no está pensado para ejecutarse en GPU convencional.
- Runtime: Neat Runtime (incluye LLiMa) instalado en el dispositivo; CLI `llima` disponible tras la instalación.
- Almacenamiento: el repositorio ocupa 7,0 GB; los artefactos se colocan por defecto en `/media/nvme/llima/models` (configurable con `LLIMA_MODELS_PATH`).
- VRAM estimada: no disponible en términos de GPU; la memoria la gestiona el acelerador MLA del Modalix.
- GPU recomendadas: no aplica; no se documenta soporte para A100, H100 ni RTX 4090.
- Despliegue: `llima run LFM2-VL-450M-Autoround-a16w4`, demo GenAI Multimodal Assistant o servidor GenAI con APIs OpenAI/Ollama.
- Latencia y throughput: TTFT de 0,02 a 0,39 s según longitud de entrada y 161-221 tokens/s en texto; 0,10 s de TTFT y 211,59 tokens/s con imagen 512x512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM2-VL-450M-Autoround-a16w4 (este) | 450M | 4096 (hasta 8192 recompilando) | 512x512 fija | other | SiMa.ai Modalix, runtime LLiMa |
| LiquidAI/LFM2-VL-450M (base) | 450M | no disponible | dinamica | otra (ver model card del base) | GPU/CPU con frameworks estandar |
| Otros VLM de borde de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas en la información proporcionada, por lo que no es posible comparar calidad de forma cuantitativa.

## Limitaciones y advertencias

- La cuantización A16W4 (y A16W8 en algunas capas) puede introducir desviaciones menores respecto al modelo en precisión completa; conviene validar las salidas en la aplicación concreta.
- La resolución de entrada está fijada en 512x512 en tiempo de compilación, aunque la arquitectura LFM2-VL original soporte resoluciones dinámicas; imágenes de mayor detalle pueden perder información.
- Contexto limitado a 4096 tokens (entrada más generación); ampliarlo a 8192 exige recompilar y disponer de memoria de KV-cache suficiente en el dispositivo.
- El modelo solo se ejecuta en hardware SiMa.ai Modalix con el runtime Neat/LLiMa; no es portable a GPU ni a llama.cpp, vLLM u Ollama convencionales.
- Licencia "other": es imprescindible revisar los términos del modelo base LiquidAI/LFM2-VL-450M y de SiMa.ai antes de un uso comercial.
- No se documentan idiomas soportados ni evaluación de sesgos; se desconoce el comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos generativos de 450M parámetros; en tareas de descripción visual conviene verificar las salidas con heurísticas o un segundo modelo.
- El repositorio no incluye pesos en safetensors ni GGUF, lo que dificulta la auditoría y la reproducibilidad fuera del ecosistema SiMa.ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/LFM2-VL-450M-Autoround-a16w4
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-450M
- Guía de inicio de Neat: https://developer.sima.ai/software/getting-started/
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Ejecutar un VLM: https://developer.sima.ai/software/tutorials/run-a-vlm
