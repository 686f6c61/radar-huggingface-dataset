# Phoonnx/glowtts-coqui-tr-common-voice-glow-tts

## Resumen

Glow-TTS para turco (`tr-TR`) empaquetado en formato ONNX por Phoonnx a partir del modelo original de Coqui (`tts_models--tr--common-voice--glow-tts`, release v0.6.1). No es un modelo de lenguaje, sino un sistema de síntesis de voz texto-a-audio basado en la arquitectura Glow-TTS, un modelo de flujo generativo que transforma texto en espectrogramas mel y delega la generación de la forma de onda a un vocoder HiFi-GAN (`hifigan-tr_tr-common`). El repositorio pesa aproximadamente 0,1 GB.

Su relevancia es práctica: permite ejecutar TTS en turco de forma local y sin dependencias de servicios en la nube, mediante la librería `phoonnx` y su integración con el ecosistema OVOS (Open Voice OS). El modelo está entrenado sobre el corpus Common Voice en turco y usa una entrada puramente a nivel de grafemas (caracteres), sin fonemización compleja, lo que simplifica el pipeline.

La licencia declarada es MIT, lo que facilita su uso comercial y su redistribución. El modelo tiene un interés limitado para investigadores en IA generativa de texto, pero es relevante para desarrolladores que necesiten un motor TTS ligero, determinista y de bajo coste computacional para turco en asistentes de voz o aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo de flujo normalizador para síntesis texto-a-espectrograma) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada a nivel de caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | turco (`tr-TR`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para `phoonnx`); vocoder HiFi-GAN asociado |
| Entrada de texto | caracteres (grafemas) mediante `GraphemePhonemizer` de `scriptconv` |
| Vocoder | `hifigan-tr_tr-common` |
| Tamano del repositorio | ~0,1 GB |
| Libreria | `phoonnx` (Python; plugin `ovos-tts-plugin-phoonnx` para OVOS) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de flujo generativo (normalizing flow) que aprende una correspondencia biyectiva entre la distribución de espectrogramas mel y una distribución latente gaussiana, condicionada por la representación del texto. A diferencia de los modelos autorregresivos tipo Tacotron, permite síntesis paralela y por tanto inferencia rápida y determinista. La alineación texto-audio se obtiene mediante búsqueda monotónica (monotonic alignment search) durante el entrenamiento, sin necesidad de alineamientos explícitos.

El modelo original fue entrenado por Coqui sobre el corpus Common Voice en turco. La model card no detalla el número de tokens, horas de audio, ni si se aplicaron técnicas de ajuste fino adicionales. La entrada es a nivel de caracteres (grafemas turcos), sin conversión fonética, lo que reduce la complejidad del front-end pero puede limitar la precisión en palabras con pronunciación irregular. El vocoder HiFi-GAN asociado convierte el espectrograma mel en forma de onda; `phoonnx` lo descarga automáticamente junto con la voz.

## Capacidades

- Síntesis de voz texto-a-audio en turco (`tr-TR`).
- Entrada a nivel de caracteres (grafemas), sin fonemización explícita.
- Generación de espectrogramas mel seguida de vocoderización HiFi-GAN.
- Ejecución local en CPU o GPU mediante ONNX Runtime (a través de `phoonnx`).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalización de texto delegada a `scriptconv` (`GraphemePhonemizer`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un motor TTS.

## Casos de uso

- Asistentes de voz locales en turco: integrar la voz `coqui-tr-common-voice-glow-tts` en OVOS o en un asistente propio para leer respuestas generadas por un LLM en turco, con inferencia en local y sin coste por petición.
- Accesibilidad y lectura de pantalla: convertir texto de aplicaciones, documentos o notificaciones a audio en turco para usuarios con discapacidad visual, aprovechando el tamaño reducido del modelo (~0,1 GB) para ejecutarlo en dispositivos modestos.
- Sistemas de anuncios y avisos automatizados: generar mensajes de voz dinámicos (transporte, comercio, domótica) en turco, donde la síntesis paralela de Glow-TTS ofrece baja latencia.
- Audiolibros y contenido pregrabado por lotes: sintetizar grandes volúmenes de texto turco en pipelines offline, con salida WAV mediante `voice.synthesize_wav`.
- Prototipado de interfaces conversacionales: disponer de una voz turca funcional y ligera para pruebas de UX de chatbots o IVR antes de invertir en voces comerciales.
- Investigación en TTS: usar el modelo como línea base reproducible (licencia MIT, pesos ONNX) para comparar con voces neuronales más modernas en turco o para estudiar el impacto del front-end a nivel de grafemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamaño del repositorio (~0,1 GB) y la arquitectura Glow-TTS + HiFi-GAN, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, aunque no es requisito.
- GPU de consumo: el modelo está pensado para ejecutarse en entornos de bajos recursos; cabe en cualquier equipo con unos cientos de MB de RAM disponibles.
- Despliegue: `phoonnx` (Python) con ONNX Runtime; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx glowtts-coqui-tr-common-voice-glow-tts | Turco (`tr-TR`) | Glow-TTS + HiFi-GAN | ~0,1 GB | MIT | ONNX |
| Coqui `tts_models--tr--common-voice--glow-tts` (original) | Turco | Glow-TTS + HiFi-GAN | no disponible | MIT | Checkpoint PyTorch |
| Otras voces Glow-TTS empaquetadas por Phoonnx (colección) | Varios | Glow-TTS + HiFi-GAN | variable | MIT (según origen) | ONNX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo frente a alternativas como VITS o modelos TTS neuronales más recientes en turco.

## Limitaciones y advertencias

- Solo soporta turco (`tr-TR`); no es multilingüe.
- Entrada a nivel de grafemas: puede producir pronunciaciones incorrectas en palabras extranjeras, siglas o excepciones ortográficas del turco.
- Calidad de voz dependiente del corpus Common Voice (audio de voluntarios, posible ruido y desequilibrio de hablantes); no se documenta control de hablante ni emociones.
- No se publican métricas objetivas (MOS, WER) ni benchmarks; la evaluación cualitativa queda a cargo del usuario.
- Riesgo de artefactos o prosodia plana en textos largos o con puntuación atípica; conviene dividir el texto en frases.
- Licencia MIT declarada por el upstream Coqui; verificar la procedencia de los datos de Common Voice para usos comerciales concretos.
- Modelo sin mantenimiento aparente por parte de Coqui (proyecto archivado); el empaquetado depende de Phoonnx y de `scriptconv`.
- No apto para clonación de voz ni para síntesis expresiva; es un TTS de propósito general y determinista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-tr-common-voice-glow-tts
- Modelo original de Coqui (release v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--tr--common-voice--glow-tts.zip
- Vocoder HiFi-GAN asociado: https://huggingface.co/Phoonnx/hifigan-tr_tr-common
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
