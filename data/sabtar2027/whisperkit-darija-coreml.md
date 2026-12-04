# Sabtar2027/whisperkit-darija-coreml

## Resumen

WhisperKit Darija CoreML es una conversión a formato Core ML del modelo de reconocimiento automático del habla `amineouaki/whisper-medium-darija-combined`, un ajuste fino de Whisper medium (OpenAI) especializado en dariya, la variante dialectal del árabe hablada en Marruecos. La conversión la publica el usuario Sabtar2027 y está empaquetada para su uso en dispositivos Apple mediante WhisperKit, la librería de inferencia local de Argmax.

El modelo resuelve un problema concreto: la mayoría de sistemas ASR comerciales rinden mal con dialectos árabes no estándar, y la dariya apenas está cubierta por Whisper original. Este ajuste fino, ahora convertido a Core ML, permite transcribir audio en dariya directamente en un Mac o iPhone, sin enviar el audio a la nube.

Se trata de un artefacto de despliegue más que de un modelo nuevo: los pesos, los datos de entrenamiento y la evaluación pertenecen al autor original. El repositorio ocupa 1,5 GB e incluye los componentes `AudioEncoder`, `TextDecoder` y `MelSpectrogram` en formato `.mlmodelc`, junto con los ficheros de configuración. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), convertido a Core ML |
| Parametros totales | 769 M (arquitectura Whisper medium; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (límite estándar de Whisper) |
| Tipos de cuantizacion | No disponible (los `.mlmodelc` pueden incluir cuantización, pero no se especifica) |
| Idiomas soportados | Árabe (`ar`) y dariya marroquí (`ary`); decodificar con `language=ar` |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`); el modelo base original en safetensors |
| Libreria de inferencia | WhisperKit (Apple) |
| Tamano del repositorio | 1,5 GB |
| Modelo base | amineouaki/whisper-medium-darija-combined (revision a08581369844ff429a97e32268fd531dd0a5fa2d) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper medium de OpenAI: un transformer encoder-decoder con 769 millones de parámetros que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y genera texto de forma autorregresiva. El ajuste fino hacia dariya lo realizó el autor original (`amineouaki`), combinando presumiblemente varios corpus en árabe y dariya; la model card de esta conversión no detalla el dataset ni el número de tokens empleados.

La aportación de este repositorio es exclusivamente la conversión a Core ML mediante `whisperkittools`, la herramienta oficial de Argmax. El autor indica que todas las pruebas de corrección del conversor pasan: concordancia del argmax del decodificador de texto del 100 % y PSNR entre Core ML y PyTorch de 46 a 69. El único cambio respecto al modelo fuente es `use_cache: true` en `config.json`, ya que el original se guardó con la caché desactivada tras el entrenamiento; los pesos no se modifican. El paquete incluye `AudioEncoder`, `TextDecoder` y `MelSpectrogram` como modelos Core ML separados, más `config.json` y `generation_config.json`.

## Capacidades

- Transcripción de voz a texto en dariya marroquí y árabe.
- Detección y decodificación de audio en ventanas de hasta 30 segundos.
- Ejecución totalmente local en hardware Apple mediante Core ML (CPU, GPU o Neural Engine).
- Integración con WhisperKit para pipelines de transcripción en aplicaciones macOS e iOS.
- No soporta tool calling, agentes, visión ni modos de razonamiento extendido.
- Capacidad multilingüe limitada a los idiomas del ajuste fino (`ar`, `ary`); el resto de idiomas de Whisper medium no están garantizados tras el ajuste.

## Casos de uso

- Transcripción de reuniones y entrevistas en dariya: el modelo procesa audio de hasta 30 segundos por segmento y puede encadenarse con detección de actividad de voz para reuniones largas, todo en local.
- Subtitulado de contenido audiovisual marroquí: útil para television, pódcasts o vídeos de YouTube en dariya, donde los ASR genéricos fallan con frecuencia.
- Aplicaciones iOS de accesibilidad: transcripción en tiempo real de conversaciones sin conexión, aprovechando el Neural Engine del iPhone.
- Digitalización de archivos orales: transcripción de entrevistas etnográficas o periodísticas en dariya para su indexación y búsqueda.
- Asistentes de voz para atención al cliente: entrada de audio en dariya convertida a texto antes de pasarla a un LLM, en despliegues con requisitos de privacidad que impiden usar la nube.
- Herramientas de aprendizaje de idiomas: comparación de pronunciación o generación de transcripciones de referencia para estudiantes de dariya.
- Investigación lingüística: generación de corpus anotados de dariya a partir de grabaciones, con la ventaja de ejecutarse en un portátil Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de corrección de la conversión (concordancia argmax del 100 % y PSNR 46-69 entre Core ML y PyTorch), no métricas de precisión ASR como WER sobre dariya.

## Requisitos de hardware

- Al tratarse de Core ML, la inferencia se ejecuta en hardware Apple: Mac con chip M1 o superior, iPhone o iPad compatibles con Core ML.
- VRAM/unified memory estimada: aproximadamente 1,5-2 GB para los pesos en precisión nativa; el modelo cabe holgadamente en cualquier Mac con 8 GB de memoria unificada.
- GPU recomendadas: no aplica CUDA; se recomienda al menos un chip M1 para velocidad aceptable. En Apple Silicon se puede usar la GPU o el Neural Engine.
- No es compatible con GPU NVIDIA ni con CUDA; para esos entornos habría que usar el modelo base en PyTorch o convertirlo a GGUF.
- Opciones de despliegue: WhisperKit (vía Swift Package), o carga directa de los `.mlmodelc` con Core ML. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WhisperKit Darija CoreML (este) | 769 M (Whisper medium) | 30 s de audio | ar, ary | Apache 2.0 | Core ML |
| amineouaki/whisper-medium-darija-combined | 769 M | 30 s de audio | ar, ary | Apache 2.0 | safetensors (PyTorch) |
| openai/whisper-medium | 769 M | 30 s de audio | 99 idiomas | MIT | safetensors, GGUF, etc. |
| openai/whisper-large-v3 | 1,55 B | 30 s de audio | 99 idiomas | MIT | safetensors, GGUF, etc. |

La diferencia clave frente al modelo base es el formato: este repositorio solo sirve para Apple, mientras que el original se ejecuta en PyTorch. Frente a Whisper medium original, el ajuste fino mejora presumiblemente la precisión en dariya, pero no hay datos de WER publicados para confirmarlo. Whisper large-v3 tiene más parámetros y mejor cobertura multilingüe general, pero no está especializado en dariya y no se distribuye en Core ML.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: los pesos y la calidad dependen enteramente del modelo base de `amineouaki`.
- Solo funciona en el ecosistema Apple; no hay pesos en safetensors ni GGUF en este repositorio para otros entornos.
- El tokenizador no se incluye: hay que tomarlo del repositorio fuente.
- Hay que decodificar con `language=ar`; usar otro idioma puede degradar la salida.
- Ventana de audio limitada a 30 segundos por inferencia; audio más largo requiere segmentación.
- No hay datos publicados de WER ni de evaluación en dariya para este artefacto, por lo que la calidad real en producción es incierta.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios o habla solapada.
- Sesgos potenciales heredados de los datos de entrenamiento del modelo base, no documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sabtar2027/whisperkit-darija-coreml
- Modelo base: https://huggingface.co/amineouaki/whisper-medium-darija-combined
- WhisperKit (Argmax): https://github.com/argmaxinc/WhisperKit
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- Whisper medium original: https://huggingface.co/openai/whisper-medium
