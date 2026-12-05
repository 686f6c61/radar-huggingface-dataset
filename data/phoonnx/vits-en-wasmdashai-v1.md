# Phoonnx/vits-en-wasmdashai-v1

## Resumen

vits-en-wasmdashai-v1 es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por wasmdashai y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo convierte texto en inglés en audio inteligible y está pensado para su integración en asistentes de voz y sistemas de síntesis dentro del ecosistema OVOS.

La relevancia de este modelo radica en su empaquetado ligero (0,1 GB) y su licencia MIT, que permite uso comercial sin restricciones significativas. Al estar exportado a ONNX, puede ejecutarse en CPU sin necesidad de GPU dedicada, lo que lo hace adecuado para despliegues en dispositivos de recursos limitados o en entornos de servidor sin aceleración hardware.

Se trata de un modelo especializado exclusivamente en inglés y con entrada basada en grafemas (caracteres del texto), sin conversión fonética compleja. No es un modelo de lenguaje generativo, sino un sistema TTS condicionado, por lo que sus capacidades se limitan a la síntesis de voz a partir de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | grafemas (caracteres) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end para síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Este diseño permite generar audio de forma directa desde texto sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia.

No se dispone de información sobre el número de horas de audio utilizadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino. El modelo card indica únicamente que la entrada es a nivel de grafemas mediante `GraphemePhonemizer` de la librería scriptconv, sin conversión a fonemas. No se documentan innovaciones técnicas adicionales más allá de las propias de VITS y del empaquetado ONNX para phoonnx.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con salida en formato WAV.
- Procesamiento de entrada a nivel de grafemas, sin necesidad de diccionario fonético externo.
- Integración con la librería phoonnx para Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en CPU gracias al formato ONNX, sin requerir GPU.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Asistentes de voz en inglés: el modelo puede integrarse en OVOS como motor TTS para leer respuestas del asistente, gracias a su plugin nativo y a su bajo consumo de recursos.
- Lectura de notificaciones y alertas: suitable para sistemas que necesitan convertir mensajes cortos en audio en tiempo real, dado su tamaño reducido y ejecución en CPU.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla o documentos a voz en aplicaciones de escritorio o web que requieran un TTS ligero y con licencia permisiva.
- Sistemas embebidos y dispositivos IoT: al ocupar 0,1 GB y ejecutarse en ONNX, puede desplegarse en dispositivos con memoria limitada para interacciones de voz básicas.
- Generación de audiolibros o contenido narrado en inglés: síntesis por lotes de textos largos, dividiendo el texto en frases y concatenando los WAV resultantes.
- Pruebas y prototipado de pipelines TTS: su licencia MIT y su integración con phoonnx lo hacen adecuado para experimentar con síntesis de voz en entornos de investigación sin restricciones legales.
- Localización de contenido: generación de pistas de audio en inglés para vídeos o tutoriales donde se requiera una voz sintética neutra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 3060 o superior) para acelerar la inferencia.
- Cabe en GPU consumer: sí, aunque su uso típico es en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| vits-en-wasmdashai-v1 | VITS | en | MIT | ONNX | 0,1 GB |
| Piper (voces en inglés) | VITS | varios (incl. en) | MIT | ONNX | variable, típicamente <0,1 GB |
| Coqui TTS (modelos VITS) | VITS | varios | MPL 2.0 / CPML | PyTorch | variable |
| ESPnet TTS (VITS) | VITS | varios | Apache 2.0 | PyTorch | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no es adecuado para otros idiomas sin un modelo específico.
- Al ser un modelo TTS y no un modelo de lenguaje, no genera texto ni razona; su única salida es audio.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos no especificados, puede heredar sesgos de pronunciación o prosodia del corpus original.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del modelo upstream (wasmdashai/vits-en-v1) por si hubiera restricciones adicionales no reflejadas en el empaquetado.
- No se dispone de información sobre la calidad subjetiva (MOS) ni sobre el rendimiento en entornos de producción con cargas altas.
- El modelo está empaquetado para phoonnx; su uso fuera de esa librería requiere adaptar la interfaz de inferencia ONNX.

## Enlaces

- [Hugging Face: Phoonnx/vits-en-wasmdashai-v1](https://huggingface.co/Phoonnx/vits-en-wasmdashai-v1)
- [Modelo upstream: wasmdashai/vits-en-v1](https://huggingface.co/wasmdashai/vits-en-v1)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS en phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
