# Suarify/kecil-tts-sean-v0.1

## Resumen

kecil-tts-sean-v0.1 es un modelo de síntesis de voz (text-to-speech) en malayo (Bahasa Melayu) desarrollado por Suarify. Se trata de la voz denominada "Sean", empaquetada en el formato que esperan los cargadores de Kecil, la librería de TTS del propio autor distribuida como paquete npm (`@suarify/kecil-tts`). El modelo no es un LLM ni un modelo de lenguaje: es un modelo acústico de TTS basado en la arquitectura StyleTTS 2, exportado a ONNX en cuantización int8 para su ejecución ligera en JavaScript (transformers.js) y Python.

El modelo resuelve un problema muy concreto: ofrecer una voz malaya utilizable directamente en el navegador o en Node.js mediante el paquete Kecil, sin necesidad de infraestructura de GPU. Los pesos son idénticos a los del candidato `Suarify/sean-for-kecil-v1` (`model_int8.onnx`), reempaquetados como `onnx/model_quantized.onnx` junto con `config.json` y `tokenizer.json` para que `StyleTextToSpeech2Model.from_pretrained()` pueda cargarlos.

Es relevante por su nicho: el malayo está poco cubierto en TTS open source y este modelo se publica con licencia Apache 2.0, con métricas de inteligibilidad medidas sobre un conjunto de validación de 60 filas y con un origen declarado de datos (voz propia aprobada del propietario, sin clonación de audio de terceros). Es una versión temprana (v0.1) publicada a petición del propietario de la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (style_text_to_speech_2), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada limitada a T <= 402 ids de fonema |
| Tipos de cuantizacion | int8 (`model_quantized.onnx`); el autor menciona fp32 sin cuantizar (noVC raw fp32) en las evaluaciones |
| Idiomas soportados | malayo (ms); no soporta Singlish ni Manglish |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), con `config.json` y `tokenizer.json` |
| Frecuencia de salida | 24000 Hz, mono, float32 |
| Entradas del grafo | `input_ids` int64 [1, T] (ids de fonema, 0 en ambos extremos, T <= 402); `speed` float32 [1] |
| Salida del grafo | `waveform` float32 [1, samples] |
| Configuracion G2P | `{"stress": false, "r": "r", "diph": "glide", "final_a": "a"}` |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2, un sistema de TTS neuronal con modelado de estilo y difusión, aquí exportado a ONNX para inferencia. La entrada es una secuencia de ids de fonema (`input_ids`) con relleno de ceros en ambos extremos y una longitud máxima de 402 tokens, más un parámetro escalar `speed` que controla la velocidad del habla. La salida es una forma de onda mono a 24 kHz. El front-end de conversión grafema-fonema (G2P) está definido por los ajustes `stress: false`, `r: "r"`, `diph: "glide"` y `final_a: "a"`, que el front-end JavaScript de `@suarify/kecil-tts` replica exactamente.

El entrenamiento se realizó destilando un modelo maestro Chatterbox con `language_id="ms"` sobre la voz propia aprobada del propietario, con 1.114 filas aceptadas. El autor declara explícitamente que no se clonó audio de hablantes terceros. No se dispone de información sobre el número total de tokens, la composición del dataset ni el uso de RLHF/DPO, que en un modelo de TTS no resultan aplicables del mismo modo que en un LLM. La innovación destacable es el empaquetado para carga directa con `StyleTextToSpeech2Model.from_pretrained()` y su integración con transformers.js, lo que permite ejecutar TTS en el navegador.

## Capacidades

- Síntesis de voz en malayo (Bahasa Melayu) a partir de texto, con salida WAV a 24 kHz.
- Control de velocidad del habla mediante el parámetro `speed`.
- Ejecución en JavaScript (transformers.js, Node.js y navegador) y en Python mediante los cargadores de Kecil.
- Carga directa vía `KecilTTS.load({ model: 'Suarify/kecil-tts-sean-v0.1' })` o mediante la función `speak()` del paquete npm.
- Voz única (Sean); no es un modelo multihablante ni permite clonación de voz.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo acústico de TTS.
- Capacidad multilingüe limitada al malayo; el autor advierte que no está pensado para Singlish ni Manglish.

## Casos de uso

- Lectura de contenido web en malayo: integrar el modelo con transformers.js para narrar artículos o interfaces en el navegador sin backend, aprovechando la cuantización int8 y su ejecución ligera.
- Asistentes de voz en aplicaciones Node.js: usar `@suarify/kecil-tts` para generar respuestas habladas en malayo en un servidor sin GPU, gracias al formato ONNX y a la licencia Apache 2.0.
- Accesibilidad para hablantes de malayo: convertir texto de pantalla en audio para usuarios con discapacidad visual, con control de velocidad para adaptarse a distintas necesidades.
- Prototipado de productos de voz: validar flujos de conversación en malayo con una voz open source antes de invertir en un proveedor comercial de TTS.
- Generación de avisos y notificaciones habladas: sintetizar mensajes cortos (recordatorios, alertas) en aplicaciones móviles o de escritorio que ejecuten JavaScript.
- Investigación en TTS de bajos recursos: servir como punto de partida o línea base para experimentos con malayo, dado que el modelo, el front-end G2P y las métricas están documentados y la licencia permite modificaciones.
- Contenido educativo localizado: narrar materiales didácticos en malayo con una voz consistente y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

El autor reporta métricas de inteligibilidad sobre un conjunto de validación de 60 filas, evaluadas con Scicom Tiny Malaysian STT (sin Whisper) y sobre pesos fp32 sin cuantizar (noVC raw fp32):

| Evaluador | CER | WER |
|---|---:|---:|
| Transducer E2E | 5,83 % | 14,26 % |
| CTC E2E | 7,28 % | 18,64 % |

No se han publicado resultados de benchmarks comparativos con otros modelos de TTS en la información disponible. La similitud de hablante no ha sido medida todavía, según el autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un modelo ONNX int8 de TTS, el consumo es bajo y apto para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime, transformers.js (JavaScript), los cargadores de Kecil para JavaScript y Python, y `StyleTextToSpeech2Model.from_pretrained()`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de TTS en malayo en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este modelo se distingue por su empaquetado ONNX int8 para ejecución en JavaScript, su licencia Apache 2.0 y su origen de datos declarado (voz propia aprobada), frente a alternativas comerciales de TTS que no ofrecen pesos abiertos.

| Modelo | Idioma | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|
| kecil-tts-sean-v0.1 | Malayo | ONNX int8 | Apache 2.0 | Sí (transformers.js) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dificultades conocidas con números, fechas, nombres propios, términos poco frecuentes y code-switching (mezcla de idiomas).
- Artefactos leves descritos por el autor: colas de palabra, sonido "aguado" y cierta roboticidad.
- No está pensado para Singlish ni Manglish.
- La similitud de hablante no ha sido medida todavía.
- Es una versión temprana (v0.1) publicada a petición del propietario de la voz; la calidad puede no ser apta para producción sin evaluación adicional.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o inteligibilidad degradada en entradas fuera del dominio de entrenamiento (1.114 filas).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del paquete `@suarify/kecil-tts` y del modelo maestro Chatterbox utilizado en la destilación.
- La entrada está limitada a 402 ids de fonema, lo que restringe la longitud de los textos sintetizados por llamada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-sean-v0.1
- Candidato original: https://huggingface.co/Suarify/sean-for-kecil-v1
- Paquete npm de Kecil TTS: https://www.npmjs.com/package/@suarify/kecil-tts
