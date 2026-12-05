# Phoonnx/mixertts-ljspeech-128

## Resumen

MixerTTS es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por el autor nipponjo en el repositorio `github.com/nipponjo/mixer-tts-pytorch` y empaquetado por Phoonnx para su librería ONNX de TTS. Esta variante concreta, `mixertts-ljspeech-128`, está entrenada sobre el corpus LJSpeech en inglés estadounidense y genera un espectrograma mel que posteriormente se convierte en audio mediante el vocoder `BSC-LT/vocos-mel-22khz` (licencia Apache-2.0).

El modelo resuelve la conversión de texto a voz en inglés con una arquitectura MixerTTS, un diseño que combina mecanismos de mezcla (mixers) en lugar de atención estándar, lo que reduce el coste computacional frente a transformadores convencionales. La entrada de texto se procesa como fonemas espeak en alfabeto IPA, por lo que requiere el binario `espeak-ng` o el port `espyak` para funcionar.

Su relevancia radica en que ofrece una alternativa ligera y desplegable en ONNX dentro del ecosistema phoonnx y OVOS (Open Voice OS), pensada para asistentes de voz locales y aplicaciones de síntesis embebida. El repositorio es de tamaño mínimo (0,0 GB reportados), lo que sugiere pesos muy compactos, aunque no se dispone de datos de parámetros ni de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (basada en mixers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Salida | espectrograma mel a 22 kHz |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

La arquitectura MixerTTS sustituye los bloques de autoatención por capas de mezcla (mixers), un enfoque que reduce la complejidad computacional y facilita el despliegue en entornos con recursos limitados. El modelo genera un espectrograma mel que se convierte en audio mediante el vocoder externo `BSC-LT/vocos-mel-22khz`. El front-end de texto se delega en la librería `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante `EspeakPhonemizer`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (más allá del corpus LJSpeech), ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo está empaquetado para ONNX, lo que permite inferencia optimizada en CPU y GPU sin dependencias de frameworks de entrenamiento.

## Capacidades

- Síntesis de voz en inglés estadounidense (en-US) a partir de texto.
- Generación de espectrogramas mel convertibles a audio de 22 kHz mediante vocoder.
- Procesamiento de texto con normalización y fonemización vía espeak-ng o espyak.
- Integración con la librería phoonnx para síntesis en Python.
- Compatibilidad con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada: solo en-US.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS mediante el plugin phoonnx, permitiendo síntesis de voz offline en dispositivos domésticos sin depender de servicios en la nube.
- Lectura de notificaciones y alertas: al ser un modelo ligero en ONNX, puede generar avisos hablados en tiempo real en aplicaciones de escritorio o sistemas embebidos.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en inglés para lectores de pantalla y aplicaciones de asistencia.
- Prototipado rápido de TTS: la instalación mediante `pip install --pre phoonnx` y la carga del modelo permiten probar síntesis en minutos, adecuado para validar flujos de voz antes de adoptar soluciones comerciales.
- Sistemas de megafonía o anuncios automatizados: generación de locuciones pregrabadas en inglés para entornos controlados donde la latencia no es crítica.
- Investigación en TTS: al ser una implementación de MixerTTS empaquetada en ONNX, sirve como referencia para estudiar arquitecturas basadas en mixers y comparar con transformadores convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio reporta 0,0 GB, lo que sugiere pesos muy compactos y posible ejecución en CPU.
- GPU recomendadas: no disponible; al ser ONNX, puede ejecutarse en GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100) o en CPU.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño mínimo del repositorio, aunque no se confirma en la información.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MixerTTS ljspeech-128 (este) | MixerTTS | en-US | no disponible | other (sin registrar) | ONNX |
| VITS (modelos TTS ligeros) | VITS | multilingüe según variante | no disponible | varía | ONNX/PyTorch |
| Piper TTS | VITS/otros | multilingüe | no disponible | MIT en muchos casos | ONNX |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- Requiere `espeak-ng` o el port `espyak`; con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se registra licencia para el modelo; es imprescindible consultar la release upstream antes de cualquier uso comercial.
- Riesgo de alucinación y errores de pronunciación en textos no normalizados o con caracteres especiales.
- No se documentan sesgos conocidos, pero al entrenarse sobre LJSpeech (audiolibros en inglés) puede presentar sesgos de dominio y estilo.
- Sin datos de benchmarks ni de parámetros, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio reporta 0,0 GB y 147 descargas, lo que indica un modelo poco validado por la comunidad.

## Enlaces

- [Hugging Face: Phoonnx/mixertts-ljspeech-128](https://huggingface.co/Phoonnx/mixertts-ljspeech-128)
- [Repositorio upstream: nipponjo/mixer-tts-pytorch](https://github.com/nipponjo/mixer-tts-pytorch)
- [Librería phoonnx](https://github.com/TigreGotico/phoonnx)
- [Librería scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección MixerTTS en Hugging Face](https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8)
- [Vocoder BSC-LT/vocos-mel-22khz](https://huggingface.co/BSC-LT/vocos-mel-22khz)
