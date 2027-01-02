# Saystroke/moonshine-streaming-medium-gguf

## Resumen

Moonshine Streaming Medium es un modelo de reconocimiento automático del habla (ASR) en inglés, diseñado para transcripción en streaming con salida de texto parcial mientras el usuario habla. Desarrollado originalmente por UsefulSensors (identificador `moonshine-ai/moonshine-streaming-medium`), esta entrada de Hugging Face es una redistribución en formato GGUF (cuantización Q8_0) realizada por Saystroke a partir de la conversión previa de Handy Computer, pensada para ejecutarse localmente con el runtime transcribe.cpp.

El modelo cuenta con aproximadamente 266 millones de parámetros (265.898.113 según los metadatos del Hub) y un tamaño en disco de unos 295,8 MB en Q8_0, lo que lo hace viable en equipos de consumo sin GPU dedicada de gama alta. Su interés radica en permitir transcripción en tiempo real completamente local, sin depender de APIs en la nube, con una tasa de error de palabras (WER) de 2,16 % en LibriSpeech test-clean según mediciones upstream no reproducidas de forma independiente por Saystroke.

La relevancia actual del modelo está en su combinación de bajo coste computacional, licencia MIT y soporte de streaming, que lo posiciona para aplicaciones de dictado, subtitulado en vivo y asistentes de voz en escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento automático del habla; familia Moonshine) |
| Parámetros totales | 265.898.113 (~266M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR con audio en streaming; no especificado en la información disponible) |
| Tipos de cuantización | Q8_0 (única publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Runtime | transcribe.cpp |
| Tamaño en disco | 295,8 MB (Q8_0) |
| Pesos originales | UsefulSensors/moonshine-streaming-medium |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de codificador, número de capas, mecanismo de atención ni uso de atención lineal). Se clasifica como modelo de speech-to-text de la familia Moonshine y está etiquetado con el atributo `streaming`, lo que indica que su diseño soporta decodificación incremental de audio con emisión de transcripciones parciales. Tampoco se documentan los datos de entrenamiento, el número de horas de audio, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

La entrada en este repositorio es una cuantización Q8_0 del modelo original producida por Handy Computer y redistribuida sin modificaciones por Saystroke. No se han publicado detalles sobre innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de transcripción.
- Transcripción en streaming: muestra texto parcial mientras el usuario habla.
- Ejecución local sin conexión a servicios en la nube.
- Integración con el runtime transcribe.cpp para inferencia en dispositivo.
- Compatibilidad con el cliente de escritorio Saystroke (descarga, selección y uso directo).
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo, puntuación automática, vision ni tool calling en la información disponible.

## Casos de uso

- Dictado en escritorio: el usuario habla y el modelo emite texto parcial y final en tiempo real mediante transcribe.cpp, aprovechando el tamaño reducido (295,8 MB) para mantener baja latencia local sin enviar audio a la nube.
- Subtitulado en directo de reuniones o clases: la modalidad de streaming permite mostrar subtítulos actualizados durante la intervención, útil en entornos con privacidad estricta donde no se permite salida externa de datos.
- Asistentes de voz integrados en aplicaciones de escritorio: la API simple del runtime y el formato GGUF facilitan embeber el modelo en aplicaciones nativas para captura de comandos por voz.
- Transcripción de notas de voz en herramientas internas: con WER de referencia del 2,16 % en LibriSpeech test-clean, el modelo es adecuado para convertir grabaciones de voz en inglés a texto en pipelines locales.
- Sistemas accesibles para usuarios con movilidad reducida: dictado continuo en inglés con salida incremental que puede integrarse en editores de texto o formularios.
- Anonimización local de audio antes de enviarlo a servicios externos: transcribir en preproceso con el modelo para auditar o indexar contenido sin exponer el audio original.

## Benchmarks y rendimiento

| Evaluación | WER |
|---|---:|
| LibriSpeech test-clean | 2,16 % |

Los resultados proceden de mediciones upstream de Handy Computer para esta cuantización Q8_0 y no han sido reproducidos de forma independiente por Saystroke. No se han publicado otros benchmarks (por ejemplo, LibriSpeech test-other, Common Voice ni otros test sets) en la información disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en Q8_0 (~295,8 MB de pesos más buffers de audio y runtime).
- GPU recomendadas: cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con ≥1 GB de VRAM, e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: transcribe.cpp (runtime objetivo declarado) y el cliente Saystroke.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modo streaming sugiere emisión incremental, pero no se publican cifras.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de la misma categoría se podría considerar Whisper de OpenAI, pero no hay datos en la información proporcionada para comparar parámetros, contexto, rendimiento o disponibilidad de forma rigurosa.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al estar entrenado únicamente en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo ASR, puede producir transcripciones incorrectas ante ruido de fondo, acentos no representados en el entrenamiento o audio de baja calidad; la WER de 2,16 % corresponde a un conjunto limpio (LibriSpeech test-clean).
- Limitación de idioma: solo soporta inglés (`en`).
- Licencia: MIT; la model card indica que el modelo tiene su propia licencia separada de la aplicación Saystroke, también MIT, por lo que el uso comercial es posible según la licencia MIT del modelo.
- Caveat de producción: los resultados de calidad no han sido reproducidos de forma independiente por Saystroke; se recomienda validación propia en el dominio objetivo antes de producción.
- Formato y runtime: solo se publica cuantización Q8_0 para transcribe.cpp; la integración con otros runtimes (vLLM, Ollama, llama.cpp) no está documentada.
- Almacenamiento y memoria: el tamaño en disco no incluye el runtime ni los buffers de audio, que añaden consumo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/moonshine-streaming-medium-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-medium
- Conversión GGUF original de Handy Computer: https://huggingface.co/handy-computer/moonshine-streaming-medium-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-streaming-medium-gguf/resolve/main/moonshine-streaming-medium-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/moonshine-streaming-medium-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-streaming-medium-gguf/blob/main/NOTICE
- Catálogo de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
