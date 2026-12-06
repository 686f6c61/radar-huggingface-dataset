# Phoonnx/vits-hf_community_kirys79_piper_italiano_giorgio-epoch_5028-step_1098436

## Resumen

El modelo `Phoonnx/vits-hf_community_kirys79_piper_italiano_giorgio-epoch_5028-step_1098436` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con la librería `phoonnx`. El modelo original procede del repositorio `kirys79/piper_italiano`, en concreto de la voz "Giorgio", y ha sido adaptado para funcionar dentro del ecosistema Phoonnx/OVOS. Su función es convertir texto en italiano (`it-IT`) en audio inteligible, recibiendo como entrada fonemas espeak en alfabeto IPA.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a inferencia ligera en CPU o GPU modesta, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domóticos o aplicaciones de lectura en italiano. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, con muy pocas descargas (85) y sin datos publicados de benchmarks ni de composición del dataset de entrenamiento. La información disponible se limita a la model card del autor y a los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, tamaño de repo ~0,1 GB) |
| Idiomas soportados | italiano (`it-IT`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (librería `phoonnx`) |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Upstream | `kirys79/piper_italiano/Giorgio` |
| Checkpoint | epoch 5028, step 1098436 |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior normalizing flow, un decoder generativo (basado en HiFi-GAN) y un discriminador adversarial multi-periodo. El modelo aprende a mapear secuencias de fonemas a formas de onda de audio mediante inferencia variacional y entrenamiento adversarial, lo que permite generar audio de forma directa sin necesidad de un vocoder externo.

En este caso, el modelo fue entrenado originalmente por el autor `kirys79` para el proyecto `piper_italiano` y posteriormente empaquetado por Phoonnx en formato ONNX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a modelos TTS). La innovación principal del empaquetado Phoonnx es la integración con el front-end de texto `scriptconv`, que normaliza el texto y lo convierte a fonemas espeak-ng antes de la inferencia.

## Capacidades

- Síntesis de voz en italiano (`it-IT`) a partir de texto.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fino de la pronunciación si se proporcionan fonemas directamente.
- Generación de audio en formato WAV mediante la API `voice.synthesize_wav`.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante `phoonnx.js` (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo "thinking", visión ni audio de entrada.
- Capacidades multilingües: únicamente italiano.

## Casos de uso

- Asistentes de voz domóticos en italiano: el modelo puede integrarse en OVOS para leer respuestas del asistente en tiempo real, gracias a su tamaño reducido y su ejecución ligera en CPU.
- Lectura de textos en aplicaciones de accesibilidad: conversión de artículos o mensajes a audio para usuarios con discapacidad visual, usando la API `synthesize_wav` para generar archivos WAV.
- Sistemas de anuncios automáticos en italiano: generación de avisos pregrabados o dinámicos en estaciones, aeropuertos o comercios, con control de pronunciación mediante fonemas IPA.
- Integración en pipelines de CI/CD para pruebas de audio: generación de locuciones de prueba en italiano para validar sistemas de reconocimiento de voz o de subtitulado.
- Aplicaciones educativas de aprendizaje de italiano: síntesis de frases para ejercicios de pronunciación, con la posibilidad de ajustar fonemas manualmente.
- Prototipado rápido de interfaces de voz: al ser un modelo ONNX pequeño (~0,1 GB), permite iterar rápidamente en entornos de desarrollo sin GPU dedicada.
- Síntesis en el navegador: mediante `phoonnx.js`, se puede ofrecer TTS en italiano en aplicaciones web sin backend, reduciendo latencia y coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB (modelo ONNX de ~0,1 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en todas las gamas, e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS VITS).
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera latencia baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / tamaño |
|---|---|---|---|---|---|
| Este modelo (Phoonnx / kirys79 Giorgio) | VITS | it-IT | CC-BY-4.0 | ONNX | ~0,1 GB |
| Piper (voces italianas, rhasspy/piper-voices) | VITS | it-IT | MIT (mayoría) | ONNX | ~0,06–0,1 GB |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | varios | MPL-2.0 / otras | PyTorch | variable |
| MMS-TTS (facebook/mms-tts-ita) | VITS | it | CC-BY-NC-4.0 | PyTorch | ~0,1 GB |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) para este modelo concreto. La comparativa se limita a parámetros estructurales y licencia.

## Limitaciones y advertencias

- Modelo de nicho con muy pocas descargas (85) y sin validación comunitaria documentada; la calidad de la voz no está verificada por terceros.
- No se dispone de información sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de habla, acento o género.
- Riesgo de pronunciación incorrecta si se usa la implementación `espyak` en lugar de `espeak-ng`, ya que algunos fonemas difieren (advertencia explícita en la model card).
- Requiere instalar `espeak-ng` en el sistema; sin él, la calidad de la síntesis puede degradarse.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor original (`kirys79`) y al empaquetado (`Phoonnx`).
- Limitado a italiano (`it-IT`); no soporta otros idiomas.
- No es un modelo de lenguaje: no puede realizar razonamiento, tool calling ni generación de texto.
- El checkpoint corresponde a un paso concreto de entrenamiento (epoch 5028, step 1098436); no se documenta si existen versiones posteriores o mejores.
- Alucinación en TTS se traduce en pronunciaciones erróneas o ruido en el audio; no hay métricas publicadas de inteligibilidad (MOS, WER).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_kirys79_piper_italiano_giorgio-epoch_5028-step_1098436
- Repositorio upstream: https://huggingface.co/kirys79/piper_italiano/tree/main/Giorgio
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
