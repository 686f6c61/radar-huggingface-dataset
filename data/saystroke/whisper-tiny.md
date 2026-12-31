# Saystroke/whisper-tiny

## Resumen

Saystroke/whisper-tiny es una redistribución del modelo de reconocimiento automático del habla (ASR) Whisper Tiny de OpenAI, en su variante convertida a formato GGUF con cuantización Q8_0 y publicada originalmente por el usuario handy-computer. El autor, Saystroke, distribuye una copia sin modificar del artefacto para su uso en reconocimiento de voz en dispositivo (on-device), según indica la propia model card.

Se trata de un modelo de reconocimiento de voz basado en la arquitectura encoder-decoder transformer de Whisper, con aproximadamente 39 millones de parámetros totales según los metadatos del Hub de Hugging Face. Es relevante porque permite ejecutar transcripción de audio en entornos con recursos muy limitados, sin depender de servicios en la nube, mediante el formato GGUF, compatible con motores de inferencia locales como llama.cpp.

El repositorio no incluye información sobre idiomas soportados ni datos de entrenamiento detallados; toda la información disponible proviene del modelo base openai/whisper-tiny y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Tiny, modelo base openai/whisper-tiny) |
| Parametros totales | 37.777.120 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo whisper-tiny-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo se basa en Whisper Tiny de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla que procesa espectrogramas de audio como entrada y genera transcripciones de texto. Esta versión es una conversión a GGUF con cuantización Q8_0 realizada por handy-computer y redistribuida sin cambios por Saystroke.

La model card no proporciona detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El archivo whisper-tiny-Q8_0.gguf tiene un SHA-256 documentado en la model card (`325b9c7997cd1eff81ef709d55766565e71be696130cc3a3d444713798706834`), lo que permite verificar la integridad de la copia distribuida.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), etiquetado en el Hub como `automatic-speech-recognition`.
- Ejecución local y en dispositivo gracias al formato GGUF con cuantización Q8_0.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base openai/whisper-tiny).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio más allá de la transcripción): no disponibles.

## Casos de uso

- Transcripción en dispositivo móvil o embebido: el modelo Q8_0 ocupa un tamaño reducido y puede ejecutarse en dispositivos con recursos limitados mediante motores GGUF como whisper.cpp o llama.cpp, sin conexión a internet.
- Subtitulado local de grabaciones: para generar subtítulos de audio de reuniones, entrevistas o vídeos en aplicaciones de escritorio donde no se quiere enviar audio a servicios en la nube.
- Asistentes de voz offline: integración en aplicaciones de dictado o asistentes personales que requieren reconocimiento de voz sin latencia de red ni dependencia externa.
- Procesamiento por lotes de audios cortos: en pipelines automáticos que transcriben grandes volúmenes de clips cortos en CPU o GPU de gama baja.
- Privacidad y cumplimiento normativo: escenarios donde datos de audio sensibles (sanidad, legal, RRHH) no pueden salir del entorno local y se requiere transcripción on-premise.
- Prototipado rápido de aplicaciones ASR: gracias a la licencia Apache-2.0 y al formato GGUF, es adecuado para experimentar e integrar en prototipos sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~37,8 millones de parámetros en cuantización Q8_0, el archivo de pesos ocupa del orden de decenas de MB (no se ha publicado el tamaño exacto del archivo).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo puede ejecutarse en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer actual (RTX 3060 y superiores, e incluso inferiores) por el tamaño reducido del modelo; no se han publicado requisitos oficiales.
- Opciones de despliegue: motores compatibles con GGUF, como whisper.cpp o llama.cpp; no se ha documentado compatibilidad explícita con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-tiny (GGUF Q8_0) | 37.777.120 | No disponible | No disponible | Apache-2.0 | Hugging Face (repo Saystroke/whisper-tiny) |
| openai/whisper-tiny (modelo base) | ~39M | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face (openai/whisper-tiny) |
| handy-computer/whisper-tiny-gguf (origen de la copia) | ~39M | No disponible | No disponible | Apache-2.0 (heredada) | Hugging Face (handy-computer/whisper-tiny-gguf) |

Otras alternativas de ASR de otros tamaños o modelos no se incluyen por no disponer de datos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base openai/whisper-tiny y de sus datos de entrenamiento originales.
- Riesgo de alucinación: no se documenta en la información disponible; los modelos de transcripción pueden generar texto incorrecto en audios ruidosos o poco claros.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud máxima de audio procesable.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y avisos de licencia; el autor indica consultar LICENSE y NOTICE del repositorio.
- Caveats para producción: se trata de una copia redistribuida sin modificar del GGUF de handy-computer; conviene verificar el SHA-256 documentado y confirmar la compatibilidad con el motor de inferencia elegido. La información técnica detallada del modelo base no está incluida en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-tiny
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio GGUF original: https://huggingface.co/handy-computer/whisper-tiny-gguf
