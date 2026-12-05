# Phoonnx/vits-es_419-sorah_neuronal

## Resumen

vits-es_419-sorah_neuronal es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo original procede de HirCoir, que lo publicó como piper-sorah-neuronal, y esta versión lo adapta al ecosistema phoonnx/OVOS para su integración en asistentes de voz y aplicaciones Python. Está especializado en español de Latinoamérica (es-419) y acepta texto de entrada a nivel de grafemas, sin necesidad de un fonemizador externo.

El modelo resuelve la conversión de texto a audio en español latinoamericano con un tamaño de repositorio muy reducido (0,1 GB), lo que lo hace adecuado para despliegues ligeros en CPU o en dispositivos con recursos limitados. Su licencia MIT facilita el uso comercial y la redistribución. No se dispone de información pública sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento empleados.

La relevancia actual del modelo radica en su integración con el stack phoonnx y OVOS (Open Voice OS), que permite incorporarlo como plugin TTS en asistentes de voz de código abierto con una configuración mínima. Al estar empaquetado en ONNX, puede ejecutarse sin dependencias de frameworks de deep learning pesados, lo que simplifica el despliegue en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-419 (español de Latinoamérica) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (grafemas), mediante GraphemePhonemizer de scriptconv |
| Tamaño del repositorio | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial entrenado con aprendizaje adversario. VITS genera audio de forma directa a partir del texto sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline de inferencia. La variante empaquetada aquí usa entrada a nivel de grafemas, gestionada por el GraphemePhonemizer de scriptconv, lo que evita depender de un diccionario fonético externo para el español.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. El modelo original fue publicado por HirCoir como piper-sorah-neuronal, y Phoonnx lo ha reempaquetado en ONNX para su librería. No se documentan innovaciones técnicas adicionales más allá de las propias de VITS y del empaquetado ONNX para despliegue ligero.

## Capacidades

- Síntesis de voz a partir de texto en español de Latinoamérica (es-419), con entrada a nivel de caracteres.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable mediante `mycroft.conf`.
- Normalización y conversión de texto mediante scriptconv antes de la síntesis.
- Ejecución en formato ONNX, sin requerir frameworks de deep learning completos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al español de Latinoamérica; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS mediante `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en español latinoamericano en asistentes de código abierto con una configuración de una línea en `mycroft.conf`.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domótica: al ser un modelo ONNX de 0,1 GB, puede ejecutarse en CPU y generar audio bajo demanda para mensajes cortos sin infraestructura GPU.
- Generación de audiolibros o contenido narrado en español latinoamericano: la entrada por grafemas simplifica el procesado de texto sin necesidad de transcripción fonética manual, adecuado para pipelines de conversión de texto largo a audio por fragmentos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de accesibilidad que requieran síntesis de voz local en español, con licencia MIT que permite redistribución.
- Prototipado de interfaces conversacionales: al instalarse con `pip install --pre phoonnx` y cargarse mediante `TTSModelManager`, permite validar rápidamente flujos de voz en español sin depender de servicios cloud.
- Sistemas embebidos o de bajo consumo: el tamaño reducido del repositorio y el formato ONNX facilitan el despliegue en dispositivos con recursos limitados donde no es viable un modelo TTS de mayor tamaño.
- Generación de avisos pregrabados dinámicos en aplicaciones de atención al cliente: el modelo puede sintetizar mensajes personalizados en español latinoamericano en tiempo de ejecución, aunque no se documentan métricas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es previsible que funcione en CPU sin GPU, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible; no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no documentada; el tamaño del repositorio sugiere que podría ejecutarse en hardware modesto, pero no hay confirmación oficial.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-es_419-sorah_neuronal | VITS | es-419 | MIT | ONNX | 0,1 GB | Hugging Face (Phoonnx) |
| piper-sorah-neuronal (upstream) | VITS | es-419 | MIT (según upstream) | Piper | no disponible | Hugging Face (HirCoir) |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | MIT (según cada modelo) | ONNX | variable | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, etc.) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo TTS entrenado con datos no especificados, puede presentar sesgos de pronunciación o prosodia según la variedad dialectal del español latinoamericano.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero puede producir pronunciaciones incorrectas o artefactos de audio ante texto fuera de dominio o con caracteres no contemplados.
- Limitaciones de contexto o idioma: el modelo está limitado a es-419; no se documenta soporte para otras variedades del español ni otros idiomas. La entrada es a nivel de grafemas, lo que puede afectar a la pronunciación de palabras ambiguas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y redistribución con atribución; no obstante, la model card indica que "the upstream release states its terms", por lo que conviene verificar las condiciones del modelo original de HirCoir.
- Caveats para producción: no se documentan métricas de latencia, throughput ni calidad (MOS); el modelo tiene solo 126 descargas y 0 likes, lo que indica escasa validación comunitaria. La librería phoonnx se instala con `pip install --pre`, lo que sugiere que está en fase de preproducción.
- No se dispone de información sobre el número de parámetros ni sobre la calidad de la síntesis en comparación con alternativas comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_419-sorah_neuronal
- Modelo upstream (HirCoir): https://huggingface.co/HirCoir/piper-sorah-neuronal
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
