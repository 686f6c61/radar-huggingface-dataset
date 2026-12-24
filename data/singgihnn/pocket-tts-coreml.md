# singgihnn/pocket-tts-coreml

## Resumen

singgihnn/pocket-tts-coreml es una conversión a Core ML del modelo de síntesis de voz Pocket TTS, desarrollado originalmente por Kyutai, en su variante en inglés (`english_2026-04`). El modelo permite generar audio de voz a 24 kHz a partir de texto en inglés directamente en dispositivos Apple con iOS 18 o superior, sin depender de infraestructura en la nube.

La conversión, publicada por el desarrollador singgihnn para la aplicación Listen al-Gaib (lectura de libros en voz alta en el móvil), separa el modelo original en tres componentes Core ML (flow language model, flow head y decoder Mimi) más ficheros auxiliares de embeddings y una voz predefinida ("Alba"). El repositorio ocupa 0,3 GB en total y deriva del modelo Kyutai `kyutai/pocket-tts-without-voice-cloning`, publicado bajo licencia CC BY 4.0.

Su relevancia radica en demostrar que un modelo TTS moderno puede ejecutarse en el dispositivo con un tamaño contenido (260 MB de artefactos) y estado interno gestionado por Core ML, lo que facilita aplicaciones de accesibilidad y lectura sin conexión en el ecosistema iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS basado en flow language model + flow head + decoder Mimi (arquitecturas del modelo base Kyutai Pocket TTS, no detalladas en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en float16 para modelos Core ML, tabla de texto `text_table.f16` y voz `alba.f16`; embeddings en float32 (`bos_emb.f32`, `bos_before_voice.f32`); exportación ONNX del encoder Mimi |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | Core ML (`flow_lm_step.mlmodelc`, `flow_head.mlmodelc`, `mimi_decoder.mlmodelc`), ONNX (`mimi_encoder.onnx`) y ficheros binarios de embeddings/voice (`text_table.f16`, `bos_emb.f32`, `bos_before_voice.f32`, `voices/alba.f16`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Kyutai Pocket TTS ni sus datos de entrenamiento (tokens, composición del dataset, técnicas de alineación como RLHF o DPO). Lo que sí se describe es el proceso de conversión: el flow language model y el flow head se han convertido a modelos Core ML en float16 con un paso por llamada y la KV cache como estado de Core ML; el decoder Mimi es un modelo Core ML en streaming que procesa cuatro frames por llamada con sus buffers como estado. Los tres modelos se compilaron con `xcrun coremlcompiler`.

La tabla de embeddings de texto (4001 x 1024) y el primer latente se extrajeron a ficheros planos, y `bos_before_voice` se reescribió como float32. La voz "Alba" se obtuvo remuestreando a 24 kHz la grabación `alba-mackenna/casual.wav` y codificándola con `mimi_encoder.onnx`, que se mantiene sin cambios respecto a la exportación de KevinAHM. No se dispone de información sobre innovaciones adicionales del modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto, con salida de audio a 24 kHz.
- Ejecución local en dispositivo mediante Core ML, con gestión de estado nativa (KV cache y buffers del decoder como estado de Core ML).
- Streaming de audio: el decoder Mimi procesa cuatro frames por cada llamada.
- Soporte de una voz predefinida incluida en el repositorio ("Alba"), con codificación de voz mediante el encoder Mimi.
- El modelo base es la variante `without-voice-cloning`, por lo que no se anuncia clonación de voz como capacidad de esta conversión.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada general ni multilingüismo (solo inglés).

## Casos de uso

- Lectura de libros en voz alta en aplicaciones iOS: el modelo genera audio a 24 kHz en el dispositivo, permitiendo a apps como Listen al-Gaib convertir texto de libros en narración sin conexión y sin enviar contenido a servidores externos.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o apps de lectura que convierten artículos, mensajes o documentos en audio local en iPhone/iPad con iOS 18+.
- Aprendizaje de idiomas (inglés): reproducción de texto en inglés con una voz natural y local, útil para ejercicios de escucha en apps educativas que requieren funcionar sin red.
- Asistentes de voz offline: generación de respuestas habladas en inglés dentro de asistentes o chatbots locales que priorizan la privacidad al no requerir servicios en la nube.
- Aplicaciones de navegación y avisos: síntesis de indicaciones o alertas breves en inglés con baja dependencia de red en dispositivos Apple.
- Prototipado de pipelines TTS en Apple Silicon: uso de los componentes Core ML como base para experimentar con decodificación en streaming y estado de Core ML en proyectos de investigación o desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa aproximadamente 0,3 GB (260 MB de artefactos según la model card).
- Compatibilidad: modelos Core ML dirigidos a iOS 18 o superior; ejecución prevista en dispositivos Apple (iPhone/iPad) con soporte de Core ML.
- VRAM/RAM de inferencia: no disponible de forma explícita; el tamaño total de los ficheros (260 MB, con pesos en float16) da una referencia aproximada del espacio de memoria necesario.
- GPU recomendadas: no disponible; el despliegue está orientado al hardware Apple con Neural Engine/GPU integrados, no a GPU de escritorio.
- Opciones de despliegue: Core ML en iOS 18+; el encoder Mimi se distribuye también como ONNX (`mimi_encoder.onnx`), utilizable con runtimes ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| singgihnn/pocket-tts-coreml | Conversión Core ML de Pocket TTS (inglés) | No disponible | No disponible | CC BY 4.0 | Hugging Face, 0 descargas, 0 likes |
| kyutai/pocket-tts | Modelo base TTS de Kyutai | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| kyutai/pocket-tts-without-voice-cloning | Variante del base sin clonación de voz | No disponible | No disponible | CC BY 4.0 | Hugging Face (origen de los pesos) |
| KevinAHM/pocket-tts-onnx | Exportación ONNX de Pocket TTS | No disponible | No disponible | CC BY 4.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento ni de parámetros para comparar con alternativas TTS independientes.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La variante base es `without-voice-cloning`: no se ofrece clonación de voz y el repositorio incluye una única voz ("Alba").
- El repositorio no está afiliado ni respaldado por Kyutai; los cambios de la conversión son responsabilidad del autor de la conversión.
- La licencia CC BY 4.0 exige atribución: si se comparten los ficheros, hay que acreditar a Kyutai e indicar los cambios realizados.
- La model card recoge el aviso de uso prohibido de Kyutai: no se permite suplantación de voz sin consentimiento explícito y lícito, desinformación, llamadas fraudulentas, contenido difamatorio, acosador, discriminatorio o invasivo de la privacidad.
- El repositorio no presenta descargas ni likes y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No hay datos publicados de benchmarks, latencia o calidad de audio que permitan evaluar el rendimiento en producción.
- La conversión está orientada a iOS 18+ con Core ML, lo que restringe su uso fuera del ecosistema Apple salvo por el componente ONNX del encoder.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/singgihnn/pocket-tts-coreml
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Variante sin clonación de voz: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Exportación ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
