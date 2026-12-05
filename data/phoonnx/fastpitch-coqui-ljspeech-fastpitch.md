# Phoonnx/fastpitch-coqui-ljspeech-fastpitch

## Resumen

FastPitch es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura FastPitch desarrollada originalmente por Coqui. Esta ficha concreta, publicada por Phoonnx, es un empaquetado en formato ONNX del modelo `tts_models--en--ljspeech--fast_pitch` de Coqui TTS v0.6.1, entrenado sobre el corpus LJSpeech en inglés estadounidense. El modelo genera espectrogramas mel a partir de fonemas IPA y delega la síntesis de audio final en el vocoder HiFi-GAN `hifigan-en_us-ljspeech-v2`, que phoonnx descarga automáticamente junto con la voz.

El modelo resuelve el problema de disponer de un TTS ligero, determinista y ejecutable en CPU mediante ONNX Runtime, sin depender de PyTorch en tiempo de inferencia. Está integrado en el ecosistema phoonnx y en OVOS (OpenVoiceOS) a través del plugin `ovos-tts-plugin-phoonnx`, lo que lo hace relevante para asistentes de voz autoalojados y pipelines de audio en producción con requisitos de recursos modestos.

La relevancia actual reside en su licencia Apache 2.0, su tamaño reducido (repositorio de 0,3 GB) y su naturaleza ONNX, que facilita el despliegue en entornos sin GPU. No obstante, su cobertura lingüística se limita al inglés (en-US) y a una única voz femenina derivada de LJSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (transformer no autorregresivo de síntesis de espectrogramas) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; sin variantes cuantizadas publicadas) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-en_us-ljspeech-v2 |
| Tamano del repositorio | 0,3 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

FastPitch es un modelo de síntesis no autorregresivo que transforma una secuencia de fonemas en un espectrograma mel. A diferencia de Tacotron 2, elimina la recurrencia y predice la duración de cada fonema de forma explícita, lo que permite un paralelismo completo durante la inferencia y una mayor estabilidad en secuencias largas. La entrada se compone de fonemas IPA generados por el fonemizador gruut a través de la librería scriptconv, que también realiza la normalización de texto.

El modelo original fue entrenado por Coqui sobre el corpus LJSpeech, un conjunto de aproximadamente 24 horas de audio de una única hablante en inglés estadounidense, con transcripciones alineadas a nivel de fonema. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de LJSpeech, ni sobre si se aplicaron técnicas de RLHF o ajuste fino con preferencias, dado que se trata de un modelo TTS y no de un modelo de lenguaje. El empaquetado de Phoonnx no reentrena el modelo: únicamente convierte los pesos originales a ONNX y los integra en su gestor de voces.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Generación de espectrogramas mel mediante FastPitch y conversión a audio mediante el vocoder HiFi-GAN.
- Fonemización de entrada mediante gruut en alfabeto IPA.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con asistentes OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Gestión automática de la descarga del vocoder asociado por parte de phoonnx.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo thinking ni de capacidades multimodales.
- Capacidad multilingüe: únicamente inglés (en-US).

## Casos de uso

- Asistentes de voz autoalojados: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en inglés sin depender de servicios en la nube y con ejecución en CPU.
- Lectura de notificaciones y alertas: su bajo coste computacional permite sintetizar mensajes cortos en tiempo real dentro de sistemas domóticos o de monitorización.
- Generación de audiolibros o podcasts en inglés: al estar entrenado sobre LJSpeech, produce una voz femenina consistente adecuada para narración de textos largos, aunque con prosodia limitada.
- Pruebas automatizadas de pipelines de audio: al ser un modelo ONNX determinista y ligero, resulta útil para validar cadenas de procesamiento TTS en CI/CD sin requerir GPUs.
- Prototipado de interfaces conversacionales: permite disponer rápidamente de una voz en inglés para demos y pruebas de usabilidad antes de invertir en modelos comerciales.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de asistencia en entornos con recursos limitados, gracias a su reducido tamaño (0,3 GB) y a la licencia Apache 2.0.
- Sistemas embebidos o de borde: la inferencia ONNX en CPU facilita el despliegue en dispositivos sin acelerador hardware, como Raspberry Pi o mini-PCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo ONNX ocupa del orden de 0,3 GB, por lo que cabría en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: no es necesario GPU; cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, pero el modelo está optimizado para CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, e incluso en CPU sin aceleración.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phoonnx/fastpitch-coqui-ljspeech-fastpitch | FastPitch + HiFi-GAN | en-US | ONNX | Apache 2.0 | Empaquetado ONNX para phoonnx/OVOS |
| Coqui TTS fast_pitch (original) | FastPitch + HiFi-GAN | en-US | PyTorch | Apache 2.0 | Requiere PyTorch; origen del modelo empaquetado |
| Coqui TTS Tacotron 2 LJSpeech | Tacotron 2 + HiFi-GAN | en-US | PyTorch | Apache 2.0 | Autorregresivo, mayor latencia y menos estable en secuencias largas |
| Piper (voces en-US) | VITS | en-US | ONNX | MIT / varias | Alternativa ONNX ligera para CPU con múltiples voces |

La comparación con Piper es la más relevante en términos de despliegue, ya que ambos apuntan a inferencia ONNX en CPU; sin embargo, no se dispone de datos de benchmarks objetivos para comparar calidad (MOS) ni latencia entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada exclusivamente al inglés estadounidense (en-US); no soporta otros idiomas.
- Una única voz (femenina) derivada de LJSpeech, sin control de estilo, emoción ni hablante.
- La calidad prosódica está acotada por el corpus LJSpeech (aproximadamente 24 horas de audio de una sola hablante).
- Riesgo de pronunciación incorrecta en palabras fuera de vocabulario, siglas o nombres propios, dependiente del fonemizador gruut.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de LJSpeech (dominio público) para usos sensibles.
- El repositorio tiene pocas descargas (183) y ningún like, lo que sugiere una validación comunitaria limitada.
- No se han publicado métricas de calidad (MOS), latencia ni throughput, lo que dificulta evaluar su idoneidad en producción frente a alternativas.
- Dependencia del ecosistema phoonnx y scriptconv para el preprocesado de texto y la fonemización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/fastpitch-coqui-ljspeech-fastpitch
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-en_us-ljspeech-v2
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Colección FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
- Modelo original Coqui TTS v0.6.1: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--fast_pitch.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
