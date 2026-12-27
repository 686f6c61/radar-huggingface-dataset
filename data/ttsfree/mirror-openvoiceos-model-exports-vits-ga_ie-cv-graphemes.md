# ttsfree/mirror-openvoiceos-model-exports-vits-ga_ie-cv-graphemes

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-ga_ie-cv-graphemes` es un espejo sin modificaciones de un modelo de síntesis de voz (text-to-speech) VITS entrenado por Coqui para gaélico irlandés (`ga-IE`), exportado a ONNX por el proyecto OpenVoiceOS-Model-Exports. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando si el repositorio original se mueve o desaparece; todos los derechos permanecen en los autores originales y el espejo no añade ninguna licencia nueva.

El modelo original procede de la distribución oficial de Coqui TTS v0.8.0 (`tts_models--ga--cv--vits.zip`) y fue entrenado sobre el corpus Mozilla Common Voice (CC0). Se empaqueta para la biblioteca de inferencia ONNX `phoonnx`, que lo ejecuta tanto en Python como en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

Es relevante porque cubre un idioma de bajos recursos (gaélico irlandés) con un artefacto ligero (~64 MB en un único `model.onnx`), licencia permisiva BSD-3-Clause y un front-end basado en grafemas, lo que permite desplegar TTS local sin GPU y sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por frase en grafemas) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ga-IE (gaélico irlandés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`model.onnx`, 64 208 023 bytes, SHA-256 `b7b0d91a120bf5b8e15ca14ebbf9f554f32f3eab268d02c838dcd5639ce47c38`) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de TTS que combina un codificador de texto, un prior variacional y un decodificador generativo (normalmente basado en flujos y un generador HiFi-GAN) entrenados con aprendizaje adversarial y estimación variacional. Produce audio directamente a partir de texto sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue. En este caso el modelo se ha exportado a un único grafo ONNX para su ejecución con `phoonnx`.

El entrenamiento upstream corresponde a Coqui TTS sobre Mozilla Common Voice para gaélico irlandés (`ga-IE`), un corpus de voz de licencia CC0. No se detalla en la información disponible el número de horas de audio, el número de pasos de entrenamiento ni si se aplicaron técnicas de ajuste adicionales (RLHF/DPO no aplican a un TTS). La entrada de texto se procesa por grafemas mediante `GraphemePhonemizer` de la biblioteca `scriptconv`, es decir, sin conversión a fonemas IPA.

## Capacidades

- Síntesis de voz (text-to-speech) en gaélico irlandés (`ga-IE`) a partir de texto en grafemas.
- Generación de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integración con el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en CPU mediante ONNX Runtime a través de `phoonnx`.
- Normalización de texto previa mediante `scriptconv` (conversión de texto a la entrada del modelo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- No se documentan modos de control de prosodia, emoción, velocidad ni clonación de voz.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se selecciona en `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y la voz `coqui/ga-cv-vits`, permitiendo respuestas habladas en gaélico irlandés sin conexión a servicios externos.
- Lectura de contenido en gaélico irlandés: conversión de artículos, avisos o notificaciones a audio WAV para aplicaciones de accesibilidad o locución.
- Señalización y anuncios en espacios públicos de Irlanda: generación de avisos pregrabados en gaélico irlandés para transporte, aeropuertos o edificios institucionales donde se requiere bilingüismo.
- Aplicaciones educativas de aprendizaje de idioma: reproducción de frases en gaélico irlandés para ejercicios de escucha y pronunciación, dado el soporte del idioma con un artefacto ligero.
- Integración en sistemas embebidos o de bajo consumo: al ser un único ONNX de ~64 MB ejecutable en CPU, encaja en Raspberry Pi y dispositivos similares sin GPU.
- Preservación y archivado de voces: el espejo garantiza la disponibilidad a largo plazo del modelo si el repositorio original cambia, útil para proyectos que dependen de una voz estable en producción.
- Prototipado de pipelines TTS multilingües: combinado con otros modelos VITS de la colección de `phoonnx`, permite construir un sistema TTS con selector de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse en ONNX sobre CPU, no requiere VRAM dedicada. El artefacto pesa ~64 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se documentan; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (incluso integradas) por el tamaño reducido del grafo, aunque no es necesario.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ga_ie-cv-graphemes (este) | ga-IE | VITS (ONNX) | ~64 MB | BSD-3-Clause | Hugging Face (espejo y origen) |
| Otros modelos VITS de la colección phoonnx | varios | VITS (ONNX) | variable | BSD-3-Clause (segun modelo) | Colección Phoennx en Hugging Face |
| Coqui TTS `tts_models--ga--cv--vits` original | ga-IE | VITS (PyTorch) | ~64 MB | BSD-3-Clause | GitHub Coqui TTS releases |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo (MOS, WER, latencia) frente a alternativas.

## Limitaciones y advertencias

- Es un espejo: no añade mejoras ni correcciones sobre el modelo original; los derechos y la responsabilidad de calidad recaen en Coqui y OpenVoiceOS-Model-Exports.
- El modelo solo cubre gaélico irlandés (`ga-IE`); introducir texto en otros idiomas producirá una síntesis incorrecta.
- La entrada se procesa por grafemas sin fonemización IPA, lo que puede degradar la pronunciación en palabras irregulares del gaélico.
- Riesgo de alucinación acústica y artefactos propios de VITS en frases largas o con caracteres fuera del conjunto de entrenamiento.
- Sesgos derivados del corpus Common Voice: predominio de determinados acentos, edades y géneros de los locutores que contribuyeron.
- Licencia BSD-3-Clause: permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no aval; conviene revisar la atribución de los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción de este espejo concreto.
- No se documentan parámetros de control de prosodia ni soporte para streaming de audio.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-ga_ie-cv-graphemes
- Repositorio origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-ga_ie-cv-graphemes
- Upstream Coqui TTS v0.8.0: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--ga--cv--vits.zip
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS para phoonnx: https://huggingface.co/collections/Phoennx/vits-6af8ea9ae9adb8b94ec31a65
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
