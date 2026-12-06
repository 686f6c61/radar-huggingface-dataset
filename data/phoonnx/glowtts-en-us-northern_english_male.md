# Phoonnx/glowtts-en-us-northern_english_male

## Resumen

Glow-TTS en inglés estadounidense (variante northern english male) empaquetado en formato ONNX por Phoonnx para su librería de síntesis de voz `phoonnx`. El modelo original procede de Rhasspy/Larynx v1.0, un proyecto de TTS neuronal ligero pensado para asistentes de voz locales. Phoonnx se limita a convertir los pesos originales a ONNX y a integrarlos en su ecosistema (scriptconv para fonemización, OVOS como destino de despliegue).

La arquitectura es Glow-TTS, un modelo de síntesis no autorregresivo basado en normalizing flows que genera espectrogramas mel a partir de fonemas IPA. La conversión a audio la realiza un vocoder externo HiFi-GAN (hifigan-multi-vctk-small), que phoonnx descarga junto con la voz. El repositorio ocupa 0,1 GB, lo que da una idea del tamaño compacto del modelo.

Es relevante para quien necesite TTS local, sin dependencias de nube, integrable en asistentes tipo OVOS/Mycroft y con licencia permisiva heredada del upstream (aunque la model card no la registra explícitamente). No es un modelo de propósito general: es una voz concreta dentro de un pipeline TTS completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, no autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | en-US |
| Licencia | other (la model card indica que no hay licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz que combina un encoder de texto con un decoder basado en normalizing flows y un mecanismo de alineamiento monotónico (MAS, monotonic alignment search) que evita el alineamiento autorregresivo típico de Tacotron. El resultado es un espectrograma mel que se convierte en audio mediante un vocoder HiFi-GAN. La entrada de texto no es texto plano: el modelo consume fonemas IPA generados por gruut, el fonemizador del ecosistema Rhasspy.

El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx v1.0, orientado a voces de baja latencia para asistentes de voz en dispositivos modestos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino; la model card no los detalla. Phoonnx no reentrena: solo exporta a ONNX y publica la integración.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto plano.
- Fonemización previa mediante gruut (IPA), integrada en el pipeline de scriptconv.
- Generación de espectrogramas mel que un vocoder HiFi-GAN convierte en audio WAV.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programático en Python a través de `TTSModelManager` y `voice.synthesize_wav`.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente TTS.
- No es multilingüe: solo en-US.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: se configura la voz en `mycroft.conf` con el módulo `ovos-tts-plugin-phoonnx` y el modelo sintetiza respuestas sin enviar texto a servicios externos, lo que preserva la privacidad y elimina la latencia de red.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domótica: el modelo es lo bastante pequeño (repo de 0,1 GB) para incluirse en una instalación local y sintetizar frases cortas bajo demanda.
- Generación de audiolibros o contenido narrado en inglés estadounidense: el pipeline texto → fonemas gruut → espectrograma → HiFi-GAN permite procesar lotes de frases de forma no autorregresiva, lo que resulta más rápido que los TTS autoregresivos para volúmenes grandes.
- Pruebas de accesibilidad en interfaces: sintetizar etiquetas, mensajes de error y descripciones de UI para validar la experiencia de usuarios con discapacidad visual en entornos de desarrollo.
- Prototipado de pipelines TTS en investigación: al ser ONNX y de tamaño reducido, sirve como baseline reproducible para comparar vocoders, fonemizadores o técnicas de cuantización sin depender de infraestructura pesada.
- Integración en dispositivos embebidos o de bajos recursos: la combinación Glow-TTS + HiFi-GAN small está pensada para CPU, por lo que puede ejecutarse en Raspberry Pi o mini-PC sin GPU dedicada.
- Generación de avisos pregrabados dinámicos en sistemas de megafonía o call centers internos, donde se necesita una voz masculina en inglés estadounidense y no se quiere depender de APIs comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repo (0,1 GB) y la arquitectura Glow-TTS + HiFi-GAN small, es esperable que quepa en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, GTX 1060 en adelante) sería suficiente, aunque no hay datos oficiales.
- Consumer GPU: sí, previsiblemente cualquiera; el modelo está diseñado para ejecución en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en-us-northern_english_male | Glow-TTS + HiFi-GAN | en-US | no aplica | other (sin registrar) | Hugging Face, ONNX |
| Rhasspy Larynx v1.0 (upstream) | Glow-TTS + HiFi-GAN | múltiples (voces) | no aplica | permisiva (ver repo) | GitHub releases |
| Piper (rhasspy/piper) | VITS | múltiples | no aplica | MIT (ver repo) | Hugging Face, ONNX |
| Coqui TTS (XTTS v2) | GPT + flow | multilingüe | limitado | Coqui Public Model License | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no registrada en la model card: indica explícitamente que hay que consultar el release upstream antes de usarlo comercialmente. Riesgo legal si se asume permisividad sin verificarla.
- Solo inglés estadounidense; no soporta otros idiomas ni acentos.
- Requiere fonemización previa con gruut; no acepta texto plano directamente sin el pipeline de scriptconv.
- Es una voz concreta (masculina, northern english), no un modelo multi-hablante.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de artefactos acústicos o pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- Sin datos de benchmarks ni de calidad subjetiva (MOS) publicados; la evaluación cualitativa queda a cargo del usuario.
- Dependencia de un vocoder externo (hifigan-multi-vctk-small) que phoonnx descarga por separado; si falla la descarga, el pipeline no produce audio.
- Proyecto con muy baja tracción (86 descargas, 0 likes en el momento de la consulta); soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-northern_english_male
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_northern_english_male-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS en Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
