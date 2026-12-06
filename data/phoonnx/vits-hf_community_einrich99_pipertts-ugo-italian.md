# Phoonnx/vits-hf_community_Einrich99_PiperTTS-UGO-Italian

## Resumen

El modelo `vits-hf_community_Einrich99_PiperTTS-UGO-Italian` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Einrich99 como parte del proyecto PiperTTS-UGO-Italian y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en italiano (it-IT) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA.

Se trata de un modelo compacto (el repositorio completo ocupa aproximadamente 0,1 GB) orientado a la inferencia ligera mediante ONNX, lo que lo hace adecuado para despliegues en entornos con recursos limitados, asistentes de voz locales y sistemas embebidos. Su integración con el ecosistema OVOS y con la librería phoonnx permite su uso tanto en Python como en el navegador mediante phoonnx.js.

La relevancia de este modelo radica en su carácter abierto (licencia CC-BY-4.0), su reducido tamaño y su integración con herramientas de código abierto para TTS, lo que facilita la creación de voces italianas personalizadas en aplicaciones de asistencia por voz sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference for Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Tamaño del repositorio | ~0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador generativo basado en flujos normalizadores y un decoder de audio (típicamente HiFi-GAN). El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia.

El modelo original fue entrenado por Einrich99 como parte del proyecto PiperTTS-UGO-Italian (variante "medium"). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. El empaquetado realizado por Phoonnx se limita a convertir los pesos a formato ONNX y a preparar la integración con la librería phoonnx y el front-end de texto scriptconv, que utiliza el fonemizador espeak-ng para normalizar el texto y generar los fonemas IPA de entrada.

## Capacidades

- Síntesis de voz a partir de texto en italiano (it-IT).
- Generación de audio en formato WAV mediante la API de phoonnx.
- Entrada basada en fonemas espeak-ng (IPA), lo que permite un control preciso de la pronunciación.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Inferencia ligera en CPU gracias al formato ONNX y al reducido tamaño del modelo.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS o en aplicaciones Python para convertir respuestas de texto en audio italiano, gracias a su reducido tamaño y a la inferencia ONNX en CPU.
- Lectura de textos en italiano: útil para convertir artículos, noticias o documentos en audio para aplicaciones de accesibilidad o consumo de contenido.
- Sistemas embebidos y dispositivos de bajo consumo: al ocupar ~0,1 GB y ejecutarse con ONNX, puede desplegarse en Raspberry Pi u otros dispositivos con recursos limitados.
- Aplicaciones web de TTS: mediante phoonnx.js se puede ofrecer síntesis de voz italiana directamente en el navegador, sin enviar texto a servidores externos.
- Generación de audiolibros o pódcast automatizados: el modelo permite sintetizar grandes volúmenes de texto en italiano con una voz consistente.
- Pruebas y prototipado de interfaces de voz: desarrolladores que necesiten una voz italiana para validar flujos de conversación pueden usar este modelo sin coste de licencia (CC-BY-4.0) ni dependencia de API.
- Integración en pipelines de accesibilidad: conversión de contenido textual italiano a audio para usuarios con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo de ~0,1 GB en ONNX, la huella de memoria es muy reducida (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no es necesario GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero resulta sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS `ovos-tts-plugin-phoonnx`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos TTS VITS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamaño | Licencia | Formato |
|---|---|---|---|---|---|
| vits-hf_community_Einrich99_PiperTTS-UGO-Italian | VITS | it-IT | ~0,1 GB | CC-BY-4.0 | ONNX |
| PiperTTS-UGO-Italian (upstream) | VITS | it-IT | no disponible | CC-BY-4.0 | no disponible |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta italiano (it-IT); no está diseñado para otros idiomas.
- La calidad de la síntesis depende de la corrección de los fonemas generados por espeak-ng; el uso de espyak (puerto de espeak-ng) puede provocar errores de pronunciación en algunas palabras, según advierte la model card.
- No se dispone de información sobre sesgos en el dataset de entrenamiento ni sobre la diversidad de voces o acentos cubiertos.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero pueden producirse artefactos de audio o pronunciaciones incorrectas en textos complejos.
- La licencia CC-BY-4.0 permite uso comercial siempre que se atribuya la autoría; es necesario conservar la atribución a Einrich99 y a Phoonnx.
- No se han publicado métricas objetivas de calidad (MOS) ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.
- El modelo requiere la instalación de espeak-ng o del extra `phoonnx[espeak]` para funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_Einrich99_PiperTTS-UGO-Italian
- Modelo upstream: https://huggingface.co/Einrich99/PiperTTS-UGO-Italian/tree/main/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
