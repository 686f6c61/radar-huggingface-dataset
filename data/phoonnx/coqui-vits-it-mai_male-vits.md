# Phoonnx/coqui-vits-it-mai_male-vits

## Resumen

`coqui-vits-it-mai_male-vits` es un modelo de síntesis de voz (text-to-speech) de tipo VITS, originalmente entrenado por Coqui dentro de su suite TTS y empaquetado por Phoonnx en formato ONNX para su uso con la librería `phoonnx`. El modelo genera voz masculina en italiano a partir de texto de entrada, procesado a nivel de grafemas (caracteres) sin conversión fonética intermedia. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a inferencia ligera.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional ni de un LLM, sino de un artefacto de inferencia TTS derivado de un checkpoint público de Coqui TTS v0.6.1 (variante `tts_models--it--mai_male--vits`, entrenada sobre el corpus M-AILABS). Su interés práctico reside en la disponibilidad de pesos ONNX listos para desplegar en entornos Python y en el asistente de voz OVOS, con licencia Apache-2.0.

No se dispone de información sobre arquitectura interna detallada (número de parámetros, capas, dimensiones de los módulos de flujo y discriminador), datos exactos de entrenamiento ni métricas de calidad. La información proporcionada se limita a la model card del autor y a los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de tokens) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para la librería `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo entrenado con pérdidas GAN, además de una pérdida de coincidencia espectral. El modelo original fue entrenado por Coqui sobre el corpus M-AILABS para la voz masculina italiana (`mai_male`), según se desprende del identificador del checkpoint y de la tabla de licencias de la model card.

El empaquetado de Phoonnx convierte el checkpoint original de Coqui TTS a ONNX y lo integra en su gestor de modelos (`TTSModelManager`). La entrada de texto se procesa mediante `scriptconv`, que normaliza el texto y aplica un `GraphemePhonemizer` (fonemizador basado en grafemas), de modo que el modelo recibe caracteres del texto en lugar de una secuencia fonética. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o ajuste fino adicional.

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto plano.
- Voz masculina predefinida (`mai_male`), sin variantes de voz múltiples en este repositorio.
- Procesamiento de entrada a nivel de grafemas mediante `GraphemePhonemizer` de `scriptconv`.
- Salida de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integración con el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python mediante la librería `phoonnx` (instalación con `pip install --pre phoonnx`).
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz doméstico en italiano: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo convierte las respuestas textuales del asistente en audio con una voz masculina italiana, aprovechando el formato ONNX para inferencia local sin dependencias de servicios en la nube.
- Lectura de contenidos en italiano: conversión de artículos, noticias o documentación a audio para consumo pasivo, usando la API `synthesize_wav` sobre fragmentos de texto normalizados por `scriptconv`.
- Accesibilidad para personas con discapacidad visual: generación de audio a partir de texto en pantalla en aplicaciones de escritorio o web en italiano, con un modelo de 0,1 GB que puede ejecutarse en hardware modesto.
- Prototipado de interfaces conversacionales: generación rápida de locuciones de prueba para demos de IVR o chatbots en italiano, sin necesidad de contratar un servicio TTS externo.
- Sistemas de anuncios y notificaciones: síntesis de mensajes cortos (alertas, recordatorios, avisos) en aplicaciones italianas, donde la latencia de un modelo VITS compacto es adecuada para respuestas casi en tiempo real.
- Investigación en TTS: uso como línea base reproducible de Coqui VITS en italiano para comparar con modelos más recientes, gracias a la disponibilidad de pesos ONNX y a la licencia Apache-2.0.
- Generación de audio para contenido educativo: narración de material didáctico en italiano con una voz consistente, empaquetable junto con la aplicación mediante `phoonnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (0,1 GB) sugiere un modelo muy ligero que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se documentan; por el tamaño del artefacto, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) sería sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para cargar el grafo ONNX; también en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y en general runtimes compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coqui-vits-it-mai_male-vits (este modelo) | VITS | Italiano | ONNX | Apache-2.0 | Hugging Face (Phoonnx) |
| Otros modelos VITS de Coqui empaquetados por Phoonnx | VITS | Varios | ONNX | Apache-2.0 (según modelo) | Colección VITS de Phoonnx en Hugging Face |
| Checkpoint original de Coqui TTS `tts_models--it--mai_male--vits` | VITS | Italiano | Checkpoint Coqui TTS | Apache-2.0 | GitHub Releases de Coqui TTS v0.6.1 |

No se dispone de datos de rendimiento comparativo (MOS, latencia, throughput) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de un solo idioma (italiano) y una sola voz masculina; no admite cambio de voz ni multilingüismo.
- Entrada basada en grafemas: la calidad de pronunciación depende de la normalización de `scriptconv` y puede degradarse con abreviaturas, números o texto no estándar.
- No se documentan métricas de calidad (MOS) ni evaluaciones subjetivas, por lo que la calidad percibida no está verificada en la información disponible.
- Riesgo de artefactos acústicos y prosodia incorrecta en frases largas o con puntuación atípica, inherente a los modelos VITS entrenados sobre corpus limitados como M-AILABS.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a la declaración de licencia de la lista de modelos de Coqui TTS; conviene verificar los términos del corpus M-AILABS antes de un despliegue comercial.
- Repositorio con muy baja adopción (87 descargas, 0 likes) y sin mantenimiento documentado más allá de la actualización de noviembre de 2026; no hay garantías de soporte.
- Dependencia de la librería `phoonnx` en versión preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- No apto para tareas de razonamiento, generación de texto, código ni agentes; su uso está restringido a síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-it-mai_male-vits
- Checkpoint original de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--it--mai_male--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección de modelos VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
