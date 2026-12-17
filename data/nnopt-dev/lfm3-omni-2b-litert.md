# nnopt-dev/LFM3-Omni-2B-LiteRT

## Resumen

LFM3-Omni-2B-LiteRT es un port optimizado del modelo multimodal LiquidAI/LFM3-Omni-2B de Liquid AI, compilado con LiteRT para ejecutarse en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (SM8850) de un Samsung Galaxy S26+ con Android 16. El repositorio, publicado por nnopt-dev, incluye los pesos convertidos y cuantizados (3,3 GB), un runner Android en C y scripts de compilación y despliegue para ejecutar tareas de voz y texto completamente en el dispositivo.

El modelo base es un modelo any-to-any de 2.000 millones de parámetros que acepta voz y texto y genera texto y voz, con un codificador de audio, un decodificador de profundidad y un códec de voz. La versión LiteRT aplica cuantización int8 con GPTQ en los 24 capas del transformer y la LM head (con activaciones int16), manteniendo fp16 en el codificador de audio, el decodificador de profundidad y el códec de voz.

Su relevancia radica en que demuestra un flujo de voz conversacional en tiempo real sobre hardware móvil de consumo: el modelo logra un factor de tiempo real de 0,618 en voz conversacional (más rápido que tiempo real), 483 ms hasta el primer audio y 0,0 % de WER en transcripción frente al modelo original, con un pico de memoria de 2.052 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) con codificador de audio, 24 capas y decodificador de profundidad; port a LiteRT |
| Parametros totales | 2B (modelo base LFM3-Omni-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (GPTQ) con activaciones int16 en las 24 capas y LM head; fp16 en codificador de audio, decodificador de profundidad y codec de voz |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", licencia_name: lfm1.0) |
| Formato de pesos | LiteRT / TFLite (modelos en `models/`, 3,3 GB) |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B de Liquid AI es un modelo multimodal de 2.000 millones de parámetros con arquitectura any-to-any: entrada de voz y texto, salida de texto y voz. Incluye un codificador de audio, 24 capas de transformer, una LM head, un decodificador de profundidad y un códec de voz. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El port de nnopt-dev ejecuta todas las operaciones neuronales (codificador de audio, 24 capas, LM head, decodificador de profundidad y códec de voz) en la NPU Hexagon HTP v81 mediante LiteRT 2.3.1 con el dispatch de Qualcomm y QNN 2.50.0. Las operaciones de CPU se reservan para características de audio, búsqueda de embeddings, muestreo y tokenización. La cuantización aplicada es int8 con GPTQ en las capas del transformer y la LM head, con activaciones int16, mientras que el codificador de audio, el decodificador de profundidad y el códec de voz permanecen en fp16.

## Capacidades

- Reconocimiento de voz a texto (speech to text) con 0,0 % de WER frente a las transcripciones del modelo original.
- Texto a voz (text to speech) con factor de tiempo real de 0,468 y 263 ms hasta el primer audio.
- Conversación de voz bidireccional (voice chat) con factor de tiempo real de 0,618 y 483 ms hasta el primer audio.
- Pregunta hablada a texto (spoken question to text).
- Entrada y salida multimodal: voz y texto como entrada, texto y voz como salida.
- Ejecución completamente en dispositivo (on-device) sobre NPU móvil.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Asistente de voz en movilidad: el modelo permite mantener conversaciones de voz bidireccionales en un smartphone con un factor de tiempo real de 0,618, lo que garantiza que la respuesta se genere más rápido de lo que se reproduce el audio, con 483 ms hasta el primer audio.
- Dictado y transcripción en el dispositivo: la tarea speech to text procesa un clip en 604 ms con 0,0 % de WER, adecuada para aplicaciones de notas de voz o accesibilidad sin conexión a la nube.
- Lectura de mensajes en voz alta: la tarea text to speech con 263 ms hasta el primer audio permite convertir notificaciones o mensajes en audio de forma local.
- Atención al cliente en dispositivo: el modelo responde a preguntas habladas con respuestas habladas, como demuestra el ejemplo de la model card ("Where is my brother now?"), útil para asistentes integrados en apps sin enviar audio a servidores externos.
- Privacidad y cumplimiento: al ejecutarse íntegramente en la NPU del teléfono, el audio no sale del dispositivo, lo que resulta adecuado para aplicaciones sanitarias, financieras o corporativas con requisitos de confidencialidad.
- Evaluación de hardware móvil: el repositorio incluye scripts de compilación, despliegue y métricas (`REPRO.md`) que permiten reproducir las mediciones y validar el rendimiento en un Galaxy S26+ para benchmarking de NPUs.
- Prototipado de interfaces de voz: el runner Android y los scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh` permiten integrar el modelo en prototipos de apps Android con adb.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ (Android 16, Snapdragon 8 Elite Gen 5, NPU Hexagon HTP v81):

| Metrica | Resultado | Umbral / referencia |
|---|---|---|
| Speech to text (WER) | 0,0 % | barra: máximo 6,0 % (precisión int8) |
| Voice chat (factor de tiempo real) | 0,618 | barra: máximo 0,900 (menor que 1 = más rápido que tiempo real) |
| Voice chat (tiempo hasta primer audio) | 483 ms | no disponible |
| Text to speech (factor de tiempo real) | 0,468 | no disponible |
| Text to speech (tiempo hasta primer audio) | 263 ms | no disponible |
| Speech to text (tiempo por clip) | 604 ms | no disponible |
| Tiempo de carga | 1,23 s | no disponible |
| Memoria pico | 2.052 MB | no disponible |
| Rendimiento tras 10 minutos de uso continuo | 98,6 % de la velocidad inicial | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo: smartphone con Snapdragon SM8850 (Snapdragon 8 Elite Gen 5), probado en Samsung Galaxy S26+ con Android 16.
- NPU: Hexagon HTP v81 para todas las operaciones neuronales.
- Almacenamiento libre: aproximadamente 4 GB.
- RAM libre: aproximadamente 4 GB.
- Memoria pico en ejecución: 2.052 MB.
- Runtime: LiteRT 2.3.1 con dispatch de Qualcomm y QNN 2.50.0.
- Host de compilación: Linux x86-64 o macOS arm64 con bash, curl, unzip, python3 y un compilador de C; NDK r27d para el build.
- Despliegue: vía `adb` con los scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh`.
- No cabe en GPUs de consumo convencionales en este formato: los pesos son LiteRT/TFLite compilados específicamente para la NPU Hexagon, no safetensors ni GGUF. Existe una versión alternativa para GPU OpenCL en `nnopt-dev/LFM3-Omni-2B-OpenCL`.
- No se dispone de datos de latencia o throughput para vLLM, llama.cpp, Ollama o TGI, ya que el formato no es compatible con esos motores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT (este) | 2B | no disponible | LiteRT/TFLite, NPU Hexagon v81 (SM8850) | LFM Open License v1.0 | Hugging Face (nnopt-dev) |
| LiquidAI/LFM3-Omni-2B | 2B | no disponible | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| nnopt-dev/LFM3-Omni-2B-OpenCL | 2B | no disponible | LiteRT/OpenCL para GPU | LFM Open License v1.0 | Hugging Face (nnopt-dev) |

No se dispone de información sobre otros modelos comparables de la misma categoría (any-to-any on-device de 2B) en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: LFM Open License v1.0 solo permite uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares (sección 5 de la licencia).
- El runtime QNN de Qualcomm no se incluye en el repositorio; `build.sh` lo descarga bajo la licencia de Qualcomm, que debe revisarse por separado.
- Hardware muy específico: el port está compilado para el Snapdragon 8 Elite Gen 5 (SM8850) y la NPU Hexagon v81; no funcionará en otros chips sin recompilación.
- Requiere Android 16 y un dispositivo con al menos 4 GB de almacenamiento y 4 GB de RAM libres.
- No se documentan idiomas soportados; el ejemplo de la model card está en inglés y no hay evidencia de cobertura multilingüe.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas.
- El modelo base puede alucinar; no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- El port es un trabajo de terceros (nnopt job NN-10306A); la verificación se realizó contra el código de referencia del modelo original en entradas ocultas, pero no hay validación independiente publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Versión OpenCL para GPU: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-OpenCL
- Carpeta de modelos SM8850 NPU int8: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-LiteRT/tree/main/sm8850-npu-int8
- Plataforma nnopt: https://nnopt.dev
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio
