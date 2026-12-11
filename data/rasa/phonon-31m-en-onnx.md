# rasa/phonon-31m-en-onnx

## Resumen

Phonon 31M (English) en ONNX es una exportación del modelo de síntesis de voz gradium/phonon-31m-en, publicada por Rasa. Se trata de un modelo text-to-speech de 31 millones de parámetros, diseñado para generar voz en inglés a 24 kHz en streaming sobre CPU, sin necesidad de GPU. La exportación mantiene la licencia Apache-2.0 del modelo original y añade una salida de alineamiento que permite obtener los tiempos de inicio y fin de cada palabra mientras se sintetiza el audio.

El modelo está pensado para despliegues ligeros y de baja latencia: según la model card, en un Apple M5 Pro en fp32 el primer audio aparece 12 ms después de la llamada y el texto completo se genera a 16 veces el tiempo real. La exportación incluye dos grafos ONNX (el backbone con la cabeza de flujo y la cabeza de fin de habla, de 124 MB, y el decodificador de audio Mimi, de 42 MB), además de un runtime de referencia de unas 310 líneas que solo depende de ONNX Runtime, NumPy y Tokenizers.

La relevancia de esta ficha radica en que ofrece una alternativa práctica a las exportaciones para Transformers.js: la de onnx-community fusiona la atención en un operador único y pierde la salida de tiempos por palabra, mientras que esta exportación la conserva a costa de una llamada por cada trama de 80 ms. Es, por tanto, una opción específica para aplicaciones que necesitan sincronizar texto y audio, como subtitulado, karaoke o interfaces conversacionales con resaltado de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone autoregresivo, cabeza de flujo (flow head), cabeza de fin de habla y decodificador de audio Mimi; exportado a ONNX |
| Parametros totales | 31 M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el runtime trocea textos largos en frases completas) |
| Tipos de cuantizacion | fp32 en esta exportación; la variante de onnx-community ofrece variantes cuantizadas, pero no se detallan aquí |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/flow_lm.onnx, onnx/mimi_decoder.onnx); tokenizer.json y phonon.json como artefactos auxiliares |

## Arquitectura y entrenamiento

El modelo original es un TTS de 31 M de parámetros de Gradium. La exportación separa el sistema en dos grafos. flow_lm.onnx contiene el backbone, la cabeza de flujo y la cabeza de fin de habla: recibe input_ids, los frames de voz (voice, [1, n, 512]), el latent previo ([1, n, 32]), ruido gaussiano escalado por la raíz de la temperatura (0,3) y la caché key/value de seis capas con 8 cabezas de 64 dimensiones. Devuelve el siguiente latent, el latent en el espacio del decodificador, el logit de fin de habla, el alineamiento y la caché actualizada. La primera llamada procesa todo el prompt (125 posiciones de voz para las voces de Gradium, los tokens de texto y el id 4); las posteriores procesan una sola posición con id 6.

mimi_decoder.onnx convierte latentes de audio ([1, f, 32]) en audio mono a 24 kHz ([1, 1, f × 1920]). Es causal y sin estado, de modo que un runtime en streaming decodifica cada bloque nuevo junto con hasta 32 latentes anteriores y conserva solo las muestras nuevas, con una relación señal-ruido de 43 dB respecto a decodificar todo el texto de una vez. El fin de habla se dispara en la primera trama cuyo eos_logit supera 4,0, más 3 tramas adicionales para textos de hasta 4 palabras y 1 trama más para textos más largos; un texto de t tokens genera como máximo ceil((t / 3 + 2) × 12,5) tramas.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada. La innovación destacable de esta exportación es la salida de alineamiento: la atención de la capa 3, cabeza 0, sigue el token de texto que se está pronunciando unas 3 tramas por delante del audio, y phonon_timing.py convierte esas filas en tiempos de palabra. El método proviene de blixt/phonon (Apache-2.0), donde se compara con alineamiento forzado mediante wav2vec2.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con salida en streaming: el audio se emite a medida que se genera, trama a trama de 80 ms.
- Marcas de tiempo por palabra: inicio y fin de cada palabra, derivados de la atención de la capa 3, cabeza 0.
- Selección de voz: load_voice() descarga voces inglesas del repositorio gradium/phonon-voices; la voz por defecto es "Hadley".
- Troceado automático de textos largos en frases completas, como hace Transformers, y síntesis secuencial de los fragmentos.
- Inferencia solo en CPU con ONNX Runtime, NumPy y Tokenizers; no requiere PyTorch ni Transformers.
- Control de aleatoriedad mediante el vector de ruido (temperatura 0,3); pasar ceros produce una toma fija y determinista.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo estrictamente text-to-speech.

## Casos de uso

- Subtitulado y karaoke automáticos: la salida de tiempos por palabra permite resaltar cada palabra sincronizada con el audio generado, sin necesidad de un alineador externo como wav2vec2.
- Asistentes de voz en el navegador o en el edge: al ejecutarse solo en CPU con ONNX Runtime, puede integrarse en aplicaciones de escritorio o servidores sin GPU para leer respuestas de un chatbot.
- Lectura de notificaciones y alertas: el arranque en 12 ms y la generación a 16 veces el tiempo real permiten sintetizar mensajes cortos casi instantáneamente en un Apple M5 Pro.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, con resaltado de la palabra que se está leyendo gracias a los tiempos de alineamiento.
- Locución de contenido formativo: fragmentación en frases completas y streaming para narrar lecciones o artículos largos sin esperar a que se genere todo el audio.
- Pruebas de voz en pipelines de CI: al no depender de PyTorch, el runtime de referencia se puede ejecutar en entornos ligeros para validar la síntesis y los tiempos de palabra en tests automatizados.
- Sistemas de atención al cliente con respuesta hablada: integración en un backend que recibe texto y devuelve audio en streaming con marcas de tiempo para sincronizar la interfaz.

## Benchmarks y rendimiento

La model card incluye comprobaciones de paridad entre el runtime ONNX y el modelo PyTorch de Transformers, con el mismo ruido para cada trama:

| Texto | Tramas ONNX / PyTorch | Mayor diferencia de latent | Mayor diferencia de alineamiento | SNR de audio frente a la decodificación PyTorch |
|---|---|---|---|---|
| Hello! How can I help you today? | 39 / 39 | 5,2e-4 | 1,3e-5 | 68,4 dB |
| Your balance is $1,234.56 as of 3 PM. | 70 / 70 | 8,5e-4 | 1,9e-4 | 64,2 dB |
| Okay. | 16 / 16 | 1,4e-5 | 1,5e-6 | 83,1 dB |
| I can move your appointment to Thursday at ten, … (19 palabras) | No disponible en el fragmento | No disponible | No disponible | No disponible |

En cuanto a velocidad, la model card indica que en un Apple M5 Pro en fp32 la primera muestra de audio llega 12 ms después de la llamada y el texto completo se genera a 16 veces el tiempo real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. Los grafos suman 166 MB en fp32 (124 MB + 42 MB), por lo que la memoria RAM necesaria es moderada.
- GPU recomendadas: no aplica; el diseño es para CPU. No se documentan requisitos de GPU en la información disponible.
- Cabe en cualquier CPU de consumo moderna; la referencia medida es un Apple M5 Pro.
- Opciones de despliegue: ONNX Runtime con el runtime de referencia phonon_onnx.py (310 líneas), más NumPy, Tokenizers, safetensors y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo TTS.
- Latencia y throughput: 12 ms hasta el primer audio y 16× tiempo real en un Apple M5 Pro en fp32; el decodificador Mimi en streaming logra 43 dB de SNR frente a la decodificación completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tiempos por palabra |
|---|---|---|---|---|---|---|
| rasa/phonon-31m-en-onnx | 31 M | No disponible | Inglés | Apache-2.0 | ONNX (fp32) | Sí |
| onnx-community/phonon-31m-en-ONNX | 31 M | No disponible | Inglés | Apache-2.0 (heredada del modelo base) | ONNX con variantes cuantizadas | No (atención fusionada) |
| gradium/phonon-31m-en | 31 M | No disponible | Inglés | Apache-2.0 | Pesos originales (no detallado) | No documentado en esta ficha |

La diferencia principal frente a la conversión de onnx-community es la presencia de la salida de alineamiento y el esquema de una llamada por trama de 80 ms, a cambio de renunciar a las variantes cuantizadas. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un modelo TTS: no realiza razonamiento, tool calling ni generación de texto; no debe evaluarse con benchmarks de LLM.
- La exportación no la hizo Gradium, sino Rasa; la calidad y el mantenimiento dependen de Rasa.
- Las voces no se incluyen en el repositorio: load_voice() las descarga de gradium/phonon-voices, lo que introduce una dependencia de red en el primer uso.
- La salida de tiempos por palabra depende de una heurística de atención (capa 3, cabeza 0) y de reglas de silencio; puede desviarse en textos con números, moneda o puntuación compleja, aunque la paridad medida es alta.
- El fin de habla usa un umbral fijo (eos_logit > 4,0) y reglas de tramas adicionales; textos muy cortos o muy largos pueden requerir ajuste.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de las voces descargadas de gradium/phonon-voices, que no se detallan aquí.
- No se documentan sesgos concretos del modelo en la información disponible; al ser un TTS entrenado presumiblemente con voz inglesa, puede reflejar sesgos acentuales o de prosodia del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasa/phonon-31m-en-onnx
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Voces de Gradium: https://huggingface.co/gradium/phonon-voices
- Conversión para Transformers.js: https://huggingface.co/onnx-community/phonon-31m-en-ONNX
- Implementación del método de tiempos por palabra: https://github.com/blixt/phonon
