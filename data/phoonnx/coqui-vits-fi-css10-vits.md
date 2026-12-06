# Phoonnx/coqui-vits-fi-css10-vits

## Resumen

El modelo `Phoonnx/coqui-vits-fi-css10-vits` es un sistema de síntesis de voz (text-to-speech) en finlandés, derivado del modelo VITS original de Coqui publicado en su release v0.8.0 bajo el identificador `tts_models--fi--css10--vits`. Phoonnx lo redistribuye empaquetado en formato ONNX para su uso con su propia librería de inferencia TTS, también llamada phoonnx, lo que permite ejecutarlo en Python y como plugin de OVOS (`ovos-tts-plugin-phoonnx`).

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema condicional VAE con normalizing flows, decoder basado en HiFi-GAN y alineamiento monotónico, que sintetiza audio de forma end-to-end a partir de texto. Está entrenado sobre el corpus CSS10 finlandés, un dataset multilingüe de audio único por hablante, por lo que la voz resultante es de un solo locutor.

Su relevancia es acotada: se trata de un empaquetado de inferencia para un modelo ya existente, orientado a entornos de asistentes de voz (OVOS/Mycroft) que necesiten TTS finlandés ligero y ejecutable en CPU. El repositorio ocupa 0,1 GB y no incluye información sobre parámetros, contexto ni datos de entrenamiento más allá de la referencia al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (VAE condicional con normalizing flows y decoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | finlandes (fi-FI) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor del empaquetado | Phoonnx |
| Autor del modelo original | Coqui |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un encoder de texto, un prior condicional con normalizing flows, un decoder generativo basado en HiFi-GAN y un alineamiento monotónico aprendido (MAS) para obtener alineamientos texto-audio sin supervisión explícita. El entrenamiento original de Coqui se realizó sobre el corpus CSS10 finlandés, que consiste en grabaciones de un único hablante con transcripciones a nivel de carácter.

No se dispone de información detallada sobre número de tokens de audio, composición exacta del dataset ni procesos de RLHF o ajuste fino adicional en la información proporcionada. El front-end de texto de phoonnx delega la normalización y conversión en la librería scriptconv, que aplica un `GraphemePhonemizer` (entrada directa por grafemas, sin fonemización lingüística). No se documentan innovaciones técnicas adicionales en el empaquetado.

## Capacidades

- Síntesis de voz en finlandés (fi-FI) a partir de texto plano, con salida en formato WAV.
- Entrada por grafemas (caracteres), sin conversión fonética explícita.
- Voz de un único hablante (single-speaker) derivada del corpus CSS10.
- Ejecución en CPU mediante ONNX, sin requerir GPU.
- Integración con OVOS/Mycroft como plugin TTS (`ovos-tts-plugin-phoonnx`).
- API Python mediante `TTSModelManager` y el objeto `voice.synthesize_wav`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- No se documenta soporte multilingüe más allá del finlandés.

## Casos de uso

- Asistentes de voz en finlandés sobre OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite configurar la voz `coqui/fi-css10-vits` en `mycroft.conf` y obtener respuestas habladas en fi-FI sin infraestructura GPU.
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse en CPU vía ONNX y ocupar 0,1 GB, es viable en dispositivos de recursos limitados (Raspberry Pi, routers, domótica) que necesiten locución finlandesa.
- Accesibilidad para usuarios finlandeses: conversión de texto a voz para lectores de pantalla o interfaces de usuario donde se requiera una voz sintética en fi-FI con licencia permisiva.
- Prototipado de aplicaciones de voz en finlandés: la API Python de phoonnx permite integrar síntesis en pipelines de investigación o demos sin depender de servicios en la nube.
- Generación de audio para contenidos localizados: narración de textos breves en finlandés para vídeos, tutoriales o audiolibros de dominio público, dado que la licencia BSD-3-Clause permite uso comercial.
- Testing de sistemas de reconocimiento de voz (ASR): generar corpus sintéticos en fi-FI para evaluar modelos ASR o pipelines de diálogo en ese idioma.
- Automatización de respuestas en centros de contacto finlandeses: locución de mensajes predefinidos en sistemas IVR, aunque limitado a una única voz y sin control emocional documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está empaquetado en ONNX y está pensado para ejecución en CPU.
- GPU recomendadas: no se documentan; al ser un modelo VITS de pequeño tamaño (repo de 0,1 GB), no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no es el escenario objetivo.
- Cabe en CPU: sí; es el modo de despliegue previsto (phoonnx en Python y en OVOS).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-fi-css10-vits | VITS | fi-FI | no disponible | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Coqui tts_models--fi--css10--vits (original) | VITS | fi-FI | no disponible | BSD-3-Clause | checkpoint Coqui (PyTorch) | GitHub Coqui TTS releases |
| Otros modelos VITS empaquetados por Phoonnx | VITS | varios | no disponible | segun modelo | ONNX | Coleccion VITS de Phoonnx en Hugging Face |

La diferencia principal frente al original de Coqui es el empaquetado en ONNX y la integración con phoonnx/OVOS, que simplifica el despliegue en producción sin PyTorch. No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite selección de voz ni control de estilo o emoción.
- Entrada por grafemas sin fonemización: la calidad de pronunciación en finlandés puede ser inferior a la de modelos con front-end fonético, especialmente en palabras ambiguas o extranjerismos.
- No hay información sobre sesgos acústicos, pero al entrenarse con un único corpus (CSS10) la voz refleja las características del hablante original.
- Riesgo de artefactos y alucinaciones acústicas en textos largos, números, siglas o caracteres no vistos durante el entrenamiento.
- Limitación de idioma: solo finlandés (fi-FI); no se documenta soporte para otros idiomas.
- La licencia BSD-3-Clause permite uso comercial, pero conviene verificar las condiciones del corpus CSS10 subyacente, no detalladas en la información disponible.
- No apto para tareas de lenguaje (razonamiento, código, tool calling); es exclusivamente un modelo TTS.
- El repositorio tiene pocas descargas (76) y ningún "like", lo que sugiere poca validación comunitaria; conviene evaluar la calidad de audio antes de usarlo en producción.
- La fecha de creación indicada (2026) resulta anómala; verificar la procedencia real del empaquetado antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-fi-css10-vits
- Modelo original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--fi--css10--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
