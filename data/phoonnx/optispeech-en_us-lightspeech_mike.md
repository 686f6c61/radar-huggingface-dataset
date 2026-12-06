# Phoonnx/optispeech-en_us-lightspeech_mike

## Resumen

OptiSpeech es una familia de modelos de síntesis de voz (text-to-speech) de tipo no autorregresivo y ligero, desarrollada originalmente por mush42 y empaquetada para su uso con la librería phoonnx de TigreGotico. Esta ficha concreta, `optispeech-en_us-lightspeech_mike`, es un checkpoint ONNX del backbone LightSpeech para inglés estadounidense, con una voz identificada como "mike". El modelo resuelve el problema de convertir texto en audio de forma eficiente en entornos con recursos limitados, ya que su arquitectura FastSpeech2-style evita la generación secuencial token a token y permite síntesis rápida y paralela.

El modelo se distribuye en formato ONNX, lo que facilita su despliegue en CPU y en dispositivos de borde sin necesidad de GPUs dedicadas. Su relevancia actual radica en que forma parte del ecosistema OpenVoiceOS (OVOS) y del asistente de voz abierto, donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. El soporte se limita al inglés estadounidense y requiere un front-end fonemizador basado en espeak-ng para transformar el texto en fonemas IPA antes de la inferencia.

La información pública disponible es escasa: no se detallan parámetros, contexto ni datos de entrenamiento. La model card se centra en instrucciones de uso y en la cadena de herramientas (phoonnx, scriptconv, espeak-ng), no en especificaciones técnicas cuantitativas. Esta ficha refleja esa limitación y marca explícitamente como "no disponible" todo dato no confirmado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech (no autorregresiva, estilo FastSpeech2) con backbone LightSpeech |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

OptiSpeech es un modelo TTS no autorregresivo de estilo FastSpeech2: un modelo acústico con predicción explícita de duración, tono (pitch) y energía, que genera el mel-espectrograma de forma paralela en lugar de secuencial. La familia OptiSpeech permite intercambiar distintos backbones en el codificador y el decodificador; en este caso concreto se emplea el backbone LightSpeech, orientado a reducir el coste computacional manteniendo la calidad de síntesis. El modelo se distribuye como grafo ONNX, lo que permite ejecución con ONNX Runtime en CPU.

El front-end textual no forma parte del modelo: phoonnx delega la normalización y la conversión a fonemas en la librería scriptconv, que usa el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. Por tanto, la entrada real del modelo son fonemas en alfabeto IPA generados por espeak-ng (o por el port espyak, con posibles discrepancias fonéticas). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino; la model card no los detalla.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en audio WAV mediante `voice.synthesize_wav`.
- Generación no autorregresiva: produce el audio de forma paralela, lo que reduce la latencia frente a modelos TTS autorregresivos.
- Control implícito de prosodia mediante la predicción de duración, pitch y energía propia de la arquitectura FastSpeech2.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU y en dispositivos de borde.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de TTS.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite dotar de voz a un asistente doméstico sin depender de servicios en la nube, gracias a su ejecución ONNX en CPU.
- Lectura de notificaciones y alertas: al ser un modelo ligero y no autorregresivo, puede sintetizar frases cortas con baja latencia para sistemas de avisos en tiempo real.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla a voz en aplicaciones de escritorio o móviles, con un modelo MIT que no impone restricciones de uso comercial.
- Sistemas embebidos y dispositivos de borde: el formato ONNX y el backbone LightSpeech permiten ejecutar la síntesis en hardware con recursos limitados, como Raspberry Pi o dispositivos IoT con CPU.
- Prototipado de interfaces conversacionales: los desarrolladores pueden generar audio de prueba en inglés estadounidense para validar flujos de diálogo antes de invertir en un modelo TTS de mayor calidad.
- Generación de audiolibros o contenido narrado de dominio público: la licencia MIT permite sintetizar y distribuir el audio resultante sin obligaciones de atribución adicionales más allá de las de la propia licencia.
- Pruebas de regresión en pipelines de TTS: al ser un checkpoint ONNX estable, sirve como referencia para comparar la calidad de otras voces o backbones dentro de la colección OptiSpeech.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, MCD, RTF) ni comparaciones cuantitativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo ONNX de TTS ligero, es probable que pueda ejecutarse en CPU sin GPU, pero no se confirma el consumo exacto.
- GPU recomendadas: no disponible. No se especifican requisitos de GPU; el despliegue previsto es mediante ONNX Runtime, que funciona tanto en CPU como en GPU.
- Compatibilidad con GPU de consumo: no confirmada, aunque el diseño ligero y el formato ONNX sugieren que debería caber en GPUs de consumo e incluso ejecutarse solo en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La arquitectura no autorregresiva sugiere una latencia baja en frases cortas, pero no hay cifras publicadas.
- Dependencias de sistema: es necesario instalar espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optispeech-en_us-lightspeech_mike (este) | OptiSpeech / LightSpeech | en-US | ONNX | MIT | Hugging Face (Phoonnx) |
| optispeech-en_us-lightspeech_emily-espeak | OptiSpeech / LightSpeech | en-US | ONNX | MIT (según upstream) | Hugging Face (Phoonnx) |
| optispeech-lightspeech-en-us-emilymirror | OptiSpeech / LightSpeech | en-US | ONNX | MIT (según upstream) | Hugging Face (OpenVoiceOS) |

Las alternativas de la misma colección comparten arquitectura, licencia y formato, y se diferencian únicamente por la voz y el checkpoint concreto. No se dispone de datos de rendimiento comparativo entre ellas ni con modelos TTS de otros autores (por ejemplo, Piper o Coqui TTS), por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Cobertura lingüística limitada: solo inglés estadounidense; no soporta otros idiomas ni cambio de voz.
- Dependencia de espeak-ng: la calidad de la síntesis depende de la fonemización externa; el uso del port espyak puede producir errores de pronunciación en algunas palabras, tal como advierte la model card.
- Sesgos: no se documentan sesgos de género, acento o prosodia; la voz "mike" está fijada y no es configurable.
- Riesgo de alucinación: en TTS se traduce en prosodia incorrecta, duraciones anómalas o artefactos acústicos en textos fuera de dominio; no hay evaluación publicada al respecto.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la model card remite a la licencia del modelo upstream (mush42/optispeech); conviene verificar que el checkpoint original mantiene la misma licencia.
- Caveat para producción: no hay métricas de calidad (MOS, MCD) ni garantías de estabilidad entre versiones; el repo tiene 0.0 GB reportados y muy pocas descargas (102), lo que sugiere poca validación comunitaria.
- Sin soporte de contexto largo ni de entradas multimodales: es un modelo TTS puro, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/optispeech-en_us-lightspeech_mike
- Colección OptiSpeech en Hugging Face: https://huggingface.co/collections/Phoonnx/optispeech
- Repositorio upstream de OptiSpeech: https://github.com/mush42/optispeech
- Pesos upstream (ONNX, lightspeech, en-us): https://huggingface.co/mush42/optispeech/tree/main/onnx/lightspeech/en-us
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Documentación de OptiSpeech en phoonnx: https://github.com/TigreGotico/phoonnx/blob/dev/docs/optispeech.md
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Réplica del modelo en pirateface: https://pirateface.co/Phoonnx/optispeech-en_us-lightspeech_mike-espeak
- Repositorio OpenVoiceOS con checkpoints OptiSpeech: https://huggingface.co/OpenVoiceOS/phoonnx-optispeech/tree/main
