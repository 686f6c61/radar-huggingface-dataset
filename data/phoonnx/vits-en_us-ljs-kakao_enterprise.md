# Phoonnx/vits-en_us-ljs-kakao_enterprise

## Resumen

`Phoonnx/vits-en_us-ljs-kakao_enterprise` es un modelo de síntesis de voz (text-to-speech) de tipo VITS empaquetado en formato ONNX por Phoonnx para su uso con la librería `phoonnx`. El modelo original procede de `kakao-enterprise/vits-ljs`, desarrollado por Kakao Enterprise, y está diseñado para generar audio a partir de texto en inglés estadounidense (`en-US`).

Este paquete no aporta un modelo nuevo: es una conversión y empaquetado del checkpoint original de Kakao Enterprise para que pueda ejecutarse en el ecosistema de Phoonnx, tanto en Python como en el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. La entrada de texto se convierte a fonemas IPA mediante espeak-ng (a través de la librería `scriptconv`) antes de alimentar al modelo.

Su relevancia es práctica: ofrece una voz TTS en inglés lista para desplegar en entornos ligeros (el repositorio ocupa unos 0,1 GB) y con licencia MIT, lo que facilita su integración en asistentes de voz, aplicaciones de accesibilidad o pipelines de generación de audio sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de ejecucion | phoonnx |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo end-to-end de síntesis de voz que combina un codificador variacional, un generador condicionado por normalizing flows y un discriminador adversarial entrenado de forma conjunta. Este diseño permite generar formas de onda directamente a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o pasos de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional en el paquete de Phoonnx. El modelo upstream es `kakao-enterprise/vits-ljs`, del que este paquete hereda los pesos; Phoonnx se limita a la conversión y empaquetado ONNX y a la integración con su front-end de texto basado en espeak-ng.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense (`en-US`).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemización automática del texto de entrada mediante espeak-ng e IPA.
- Integración con el asistente OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python y en el navegador mediante `phoonnx.js`.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No soporta visión, audio de entrada ni otras modalidades.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en inglés con una voz preentrenada.
- Lectura de textos en aplicaciones de accesibilidad: se puede invocar `voice.synthesize_wav(text, wav_file)` para convertir artículos o notificaciones en audio para usuarios con discapacidad visual.
- Generación de audiolibros o pódcast automatizados: el modelo produce audio WAV a partir de texto normalizado, adecuado para pipelines por lotes de contenido en inglés.
- Locuciones para vídeos y demos: al ocupar ~0,1 GB y ejecutarse en ONNX, puede desplegarse en servidores modestos para generar voces en off bajo demanda.
- Pruebas de integración de TTS en CI: la librería phoonnx permite cargar la voz y sintetizar frases de prueba en pipelines automatizados sin depender de APIs externas.
- Prototipado de interfaces conversacionales: sirve como voz por defecto en entornos de desarrollo con OVOS o scripts Python antes de sustituirla por una voz específica de dominio.
- Síntesis en el navegador: mediante `phoonnx.js` se puede generar audio en cliente con entrada espeak o unicode, útil para demos web sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo TTS de ~0,1 GB en ONNX, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, aunque no es necesaria.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-ljs-kakao_enterprise | VITS | en-US | MIT | ONNX | Hugging Face |
| kakao-enterprise/vits-ljs | VITS | en-US | MIT | PyTorch (checkpoint original) | Hugging Face |
| Otras voces VITS empaquetadas por Phoonnx | VITS | varios | según upstream | ONNX | colección VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (`en-US`); no es multilingüe.
- La fonemización depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Es un modelo TTS: no razona, no genera código ni texto, y no admite tool calling.
- Riesgo de alucinación no aplica en el sentido habitual, pero puede producir prosodia incorrecta o pronunciaciones erróneas en textos no normalizados.
- La licencia MIT se hereda del modelo upstream; conviene verificar los términos del checkpoint original de Kakao Enterprise antes de uso comercial.
- No se dispone de información sobre sesgos vocales (género, acento, etc.) ni sobre la composición del dataset de entrenamiento.
- El paquete tiene pocas descargas (99) y ningún like, por lo que su validación comunitaria es limitada.

## Enlaces

- [Hugging Face: Phoonnx/vits-en_us-ljs-kakao_enterprise](https://huggingface.co/Phoonnx/vits-en_us-ljs-kakao_enterprise)
- [Modelo upstream: kakao-enterprise/vits-ljs](https://huggingface.co/kakao-enterprise/vits-ljs)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en navegador](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
