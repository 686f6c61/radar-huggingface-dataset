# TalkRock/talkrock-models

## Resumen

TalkRock models es un repositorio de Hugging Face publicado por TalkRock que agrupa los modelos que la aplicación móvil TalkRock ejecuta en el dispositivo. El paquete incluye dos componentes: una versión modificada de Gemma 4 E2B de Google (Apache 2.0), convertida desde el formato MLX a Core ML, con las partes de visión y audio eliminadas y todos los pesos cuantizados a 4 bits; y Whisper small de OpenAI (MIT), en su versión Core ML de Argmax sin modificar, extraída de `argmaxinc/whisperkit-coreml`.

El valor de este repositorio es práctico: ofrece artefactos listos para inferencia local en teléfonos, con un modelo de lenguaje cuantizado a 4 bits y un modelo de reconocimiento de voz, bajo una licencia mixta Apache 2.0 y MIT. El repositorio ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta. No se publican parámetros totales, longitud de contexto ni idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B para texto; Whisper small para reconocimiento de voz) |
| Parametros totales | No disponible (la model card no declara cifras para Gemma 4 E2B ni para Whisper small) |
| Parametros activos | No disponible (no se indica que Gemma 4 E2B sea MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en los pesos de Gemma 4 E2B; Whisper small sin cuantizar en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache 2.0 (Gemma 4 E2B) y MIT (Whisper small) |
| Formato de pesos | Core ML y Safetensors |
| Tamano del repositorio | 3,1 GB |
| Modificaciones aplicadas | Eliminación de las partes de visión y audio de Gemma 4 E2B; conversión desde `mlx-community/gemma-4-E2B-it-qat-4bit` |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos independientes. El primero es Gemma 4 E2B, un transformer de la familia Gemma de Google, en su variante instruction-tuned con cuantización consciente de la cuantización (QAT) a 4 bits. TalkRock lo ha convertido desde el checkpoint MLX de `mlx-community/gemma-4-E2B-it-qat-4bit` a Core ML y ha eliminado las componentes de visión y audio, de modo que el artefacto resultante es un modelo de texto puro.

El segundo es Whisper small de OpenAI, un modelo encoder-decoder para reconocimiento automático de voz, en la versión Core ML generada por Argmax y distribuida en `argmaxinc/whisperkit-coreml`. La model card indica que se incluye sin modificaciones. No se documentan datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO, ni innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Generación de texto en local mediante Gemma 4 E2B en formato Core ML, con pesos a 4 bits.
- Conversación instruccional, dado que la variante de origen es la instruction-tuned (`-it`).
- Reconocimiento automático de voz mediante Whisper small en Core ML.
- Ejecución en el dispositivo (on-device) en teléfonos compatibles con Core ML.
- Capacidades de visión y audio de Gemma 4 E2B: no disponibles, eliminadas en esta conversión.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en aplicaciones móviles: Gemma 4 E2B a 4 bits permite generar respuestas de texto directamente en el teléfono sin enviar datos a un servidor, lo que reduce la latencia de red y evita exponer conversaciones a terceros.
- Dictado por voz dentro de una app: Whisper small en Core ML transcribe audio capturado por el micrófono y el texto resultante puede alimentar a Gemma 4 E2B como entrada para un flujo de asistente hablado.
- Funciones de accesibilidad: transcripción de voz a texto para usuarios con dificultades de escritura, con procesamiento completamente local y sin dependencia de conectividad.
- Procesamiento de notas y resúmenes en el dispositivo: un flujo que transcribe una grabación con Whisper y resume o reformatea el contenido con Gemma 4 E2B, manteniendo los datos en el terminal.
- Aplicaciones con requisitos de privacidad o cumplimiento normativo: al ejecutarse en el dispositivo, los dos modelos evitan el envío de texto y audio a servicios externos, lo que resulta adecuado para entornos sanitarios, legales o corporativos con restricciones de tratamiento de datos.
- Prototipado de pipelines de voz y texto en iOS/macOS: Core ML se integra de forma nativa con los frameworks de Apple, lo que permite a los desarrolladores evaluar un flujo completo de voz a respuesta textual sin infraestructura de servidor.
- Uso sin conectividad: en escenarios de conectividad intermitente o inexistente, los modelos empaquetados en la aplicación siguen operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 3,1 GB, que incluye los artefactos Core ML de Gemma 4 E2B y de Whisper small.
- Gemma 4 E2B con pesos a 4 bits: el tamaño efectivo de los pesos es reducido gracias a la cuantización de 4 bits, pero la varianza exacta de VRAM/RAM no está documentada en la información disponible.
- Whisper small: modelo de aproximadamente 244 millones de parámetros en su versión original, aunque la información proporcionada no detalla el peso del artefacto Core ML incluido.
- Aptitud para GPU de consumo: no confirmada en la información disponible; el formato Core ML está orientado a hardware Apple (Apple Silicon y Neural Engine) y no a GPUs NVIDIA.
- GPU recomendadas: no disponible; el despliegue previsto es en dispositivos Apple, no en servidores con A100, H100 o RTX 4090.
- Opciones de despliegue: Core ML en iOS y macOS; WhisperKit (Argmax) para Whisper; MLX para el checkpoint de origen de Gemma 4 E2B. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| TalkRock models (Gemma 4 E2B + Whisper small) | No disponible en la información | No disponible | Core ML y Safetensors | Mixta Apache 2.0 y MIT | Empaquetado para inferencia en teléfono; visión y audio eliminados en Gemma 4 E2B |
| Gemma 4 E2B original (Google) | No disponible en la información | No disponible | Safetensors / MLX | Apache 2.0 | Incluye vision y audio; no orientado a Core ML |
| Whisper small original (OpenAI) | Aproximadamente 244 millones (dato de la versión upstream, no confirmado en la ficha) | No aplicable (modelo de voz) | PyTorch / Safetensors | MIT | Transcripción de audio; sin cuantización específica |
| WhisperKit Core ML (Argmax) | No disponible en la información | No aplicable | Core ML | MIT | Versión Core ML sin modificar; TalkRock la reempaqueta |

No se dispone de datos de rendimiento ni de parámetros declarados para Gemma 4 E2B en la información proporcionada, por lo que la comparativa se limita a formato, licencia y orientación de despliegue.

## Limitaciones y advertencias

- La model card no documenta parámetros, contexto ni idiomas, por lo que no es posible verificar la adecuación del modelo a tareas que requieran ventanas largas o cobertura multilingüe.
- Gemma 4 E2B se ofrece sin las partes de visión y audio; cualquier caso de uso multimodal no está soportado por este artefacto.
- Riesgo de alucinación inherente a un modelo generativo de pequeño tamaño y cuantizado a 4 bits; no hay evaluación publicada que cuantifique el impacto de la cuantización en la calidad.
- La licencia es mixta (Apache 2.0 y MIT) y el campo `license` del repositorio figura como `other`: conviene verificar los términos de cada componente antes de uso comercial.
- Whisper small tiene reconocida una tendencia a generar texto plausible en segmentos con silencio o ruido; no hay información en la ficha sobre mitigaciones aplicadas.
- El repo no registra descargas ni likes, y fue creado y actualizado en la misma fecha (2026-12-26), lo que indica una publicación reciente sin historial de validación por la comunidad.
- El formato Core ML limita el despliegue a hardware y sistemas Apple; no se indica compatibilidad con GPUs NVIDIA ni con runners de servidor.
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/TalkRock/talkrock-models
- Checkpoint MLX de origen: `mlx-community/gemma-4-E2B-it-qat-4bit` (referenciado en la model card)
- Repositorio Core ML de Whisper: `argmaxinc/whisperkit-coreml` (referenciado en la model card)
- Gemma 4 E2B de Google: no se proporciona enlace en la información disponible
- Whisper small de OpenAI: no se proporciona enlace en la información disponible
