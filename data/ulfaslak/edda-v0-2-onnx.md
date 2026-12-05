# ulfaslak/edda-v0.2-onnx

## Resumen

Edda v0.2 ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla danés `danish-foundation-models/edda-v0.2`, desarrollado por el autor independiente ulfaslak. El modelo original es un Whisper large-v3-turbo afinado por completo sobre danés y publicado con licencia Apache-2.0 por Danish Foundation Models; este repositorio se limita a convertir los pesos para que puedan ejecutarse en el navegador mediante ONNX Runtime Web, sin aportar entrenamiento adicional.

La relevancia de esta conversión radica en que permite desplegar ASR de calidad en entornos sin servidor, con ejecución local en el cliente vía WebGPU o WASM. Se incluyen variantes cuantizadas dinámicamente a int8 para encoder y decoder, además de un encoder en fp16 con pesos como datos externos, lo que reduce los requisitos de memoria y facilita la inferencia en dispositivos de consumo.

El modelo trabaja con ventanas de 30 segundos y features log-mel de 128 bins, y está especializado exclusivamente en danés: la cabeza de idioma ya no discrimina y responde "danés" incluso ante audio en inglés, por lo que no debe emplearse para identificación de idioma. El repositorio ocupa 2,3 GB y acumula 110 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) exportado a ONNX |
| Parametros totales | no disponible (hereda los del modelo base Whisper large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (features log-mel de 128 bins, `input_features [1, 128, 3000]`) |
| Tipos de cuantizacion | int8 dinámica (MatMul y Gather) en encoder y decoder; encoder en fp16 con entradas/salidas fp32 |
| Idiomas soportados | danés (da) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` y `.onnx.data` como datos externos) |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper large-v3-turbo, es decir, un transformer encoder-decoder con atención estándar, que fue afinado por completo (full fine-tuning) sobre danés por Danish Foundation Models. La conversión aquí presentada no altera la arquitectura: se exporta con `optimum-cli export onnx --task automatic-speech-recognition-with-past`, generando un encoder, un decoder para el primer paso (que recibe `encoder_hidden_states`) y un decoder con caché (`decoder_with_past_model`) para los pasos posteriores.

La cuantización se aplica de forma dinámica sobre las operaciones MatMul y Gather mediante `quantize_dynamic` de onnxruntime, mientras que la variante fp16 del encoder se obtiene con onnxconverter-common manteniendo los tipos de entrada y salida en fp32 (`keep_io_types`) y almacenando los pesos como datos externos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base a partir de la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en danés sobre ventanas de 30 segundos.
- Ejecución en navegador mediante ONNX Runtime Web, con soporte de WebGPU (encoder fp16) y WASM (variantes int8).
- Decodificación con prompt fijo `<|startoftranscript|><|da|><|transcribe|><|notimestamps|>`, orientada a transcripción sin marcas temporales.
- Inferencia con caché de decoder (`decoder_with_past_model`) para reducir el coste computacional en pasos sucesivos.
- No soporta identificación de idioma: la cabeza de idioma está desactivada en la práctica.
- No se documentan capacidades de traducción, diarización, tool calling ni razonamiento multi-paso.

## Casos de uso

- Grabación de llamadas con procesamiento local: el modelo se integra en Rescribe, una aplicación que transcribe llamadas sin enviar audio a servidores externos, aprovechando la ejecución en navegador vía ONNX Runtime Web.
- Transcripción de reuniones en danés en el cliente: al ejecutarse en WebGPU o WASM, permite procesar audio directamente en el dispositivo del usuario sin infraestructura backend.
- Subtitulado de contenido audiovisual danés: la ventana de 30 s y la decodificación sin timestamps facilitan la generación de transcripciones por segmentos.
- Aplicaciones de accesibilidad en navegador: dictado y transcripción en tiempo real para usuarios daneses sin necesidad de instalar software nativo.
- Prototipado rápido de ASR danés: la licencia Apache-2.0 y el formato ONNX permiten integrar el modelo en demos web y entornos edge sin dependencias de PyTorch.
- Procesamiento por lotes en dispositivos de consumo: las variantes int8 reducen el uso de memoria y hacen viable la transcripción en portátiles sin GPU dedicada.
- Investigación sobre ASR de bajo recurso: sirve como referencia de despliegue eficiente de un modelo Whisper afinado para un idioma específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,3 GB, y las variantes int8 reducen sustancialmente la huella frente al modelo en fp32.
- GPU recomendadas: no especificadas por el autor; la variante fp16 del encoder está pensada para WebGPU en el navegador.
- GPU de consumo: el diseño con cuantización int8 y ejecución en navegador sugiere viabilidad en equipos de consumo, aunque no se confirman modelos concretos.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM); compatible con otros runtimes de ONNX Runtime fuera del navegador, no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ulfaslak/edda-v0.2-onnx | no disponible (hereda Whisper large-v3-turbo) | ventana de 30 s | danés | Apache-2.0 | ONNX |
| danish-foundation-models/edda-v0.2 | no disponible | ventana de 30 s | danés | Apache-2.0 | safetensors (formato original, no confirmado en la informacion) |
| Whisper large-v3-turbo (OpenAI) | no disponible en la informacion | ventana de 30 s | multilingüe | MIT (no confirmado en la informacion) | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en danés; no debe usarse para otros idiomas.
- La cabeza de idioma no discrimina: transcribe audio en inglés como si fuera danés, por lo que no sirve para identificación de idioma.
- Ventana máxima de 30 segundos por segmento, sin soporte documentado de audio más largo en una sola pasada.
- Decodificación orientada a `notimestamps`; la generación de marcas temporales no está garantizada.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido o silencios.
- No se documentan sesgos específicos del modelo afinado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo convertido.
- El repositorio es una conversión de terceros; los créditos y la responsabilidad del modelo original recaen en Danish Foundation Models.

## Enlaces

- [Hugging Face: ulfaslak/edda-v0.2-onnx](https://huggingface.co/ulfaslak/edda-v0.2-onnx)
- [Modelo base: danish-foundation-models/edda-v0.2](https://huggingface.co/danish-foundation-models/edda-v0.2)
