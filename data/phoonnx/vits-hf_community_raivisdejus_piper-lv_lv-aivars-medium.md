# Phoonnx/vits-hf_community_RaivisDejus_Piper-lv_LV-Aivars-medium

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su uso con su librería ONNX de TTS. El modelo original es obra de RaivisDejus, que lo publicó como `Piper-lv_LV-Aivars-medium` para el ecosistema Piper; Phoonnx lo redistribuye en formato ONNX con la integración necesaria para su propio runtime y para el asistente OVOS.

La voz sintetiza texto en letón (`lv-LV`) y recibe como entrada fonemas generados por espeak-ng en alfabeto IPA, no texto plano directamente. Por tanto, el pipeline completo requiere un front-end de fonemización (la librería `scriptconv` con el extra `espeak`) antes de invocar la síntesis. El identificador de voz dentro de phoonnx es `piper_community/RaivisDejus/lv-LV_Aivars`.

Su relevancia es acotada pero práctica: cubre una lengua de bajos recursos como el letón en un stack de TTS ligero, ejecutable en CPU y con licencia CC0, lo que facilita su incorporación en asistentes de voz autoalojados sin restricciones de atribución. El repositorio ocupa 0,1 GB, coherente con un modelo VITS de tamaño medio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, extremo a extremo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | letón (`lv-LV`) |
| Licencia | CC0 1.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Librería de inferencia | phoonnx |
| Tamaño del repositorio | 0,1 GB |
| Pipeline declarado | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional de tipo variational autoencoder con modelado adversarial, que combina un encoder de texto, un predictor de duración, un decoder generativo y un discriminador de múltiples periodos y escalas durante el entrenamiento. Genera audio de forma directa y no autorregresiva, lo que permite inferencia rápida en CPU. Este repositorio es una conversión del checkpoint original de Piper (`Piper-lv_LV-Aivars-medium`), no un reentrenamiento: Phoonnx empaqueta los pesos en ONNX y añade la integración con su runtime.

No se dispone de información sobre el número de horas de audio, la composición del corpus de entrenamiento, los hablantes utilizados ni si hubo ajuste fino adicional. La model card solo indica la procedencia (RaivisDejus), el idioma y el front-end fonético (espeak-ng con fonemas IPA). El sufijo "medium" del nombre original sugiere una variante de tamaño medio dentro de la familia Piper, pero no se especifican parámetros ni dimensiones de capas.

## Capacidades

- Síntesis de voz en letón (`lv-LV`) a partir de fonemas espeak en IPA.
- Generación de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable mediante `mycroft.conf`.
- Ejecución en el navegador a través de phoonnx.js, con demo pública.
- Inferencia en CPU sin GPU dedicada, gracias al formato ONNX y a la arquitectura VITS no autorregresiva.
- Normalización y conversión de texto delegadas a `scriptconv` antes de la fonemización.
- No soporta tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `piper_community/RaivisDejus/lv-LV_Aivars` en `mycroft.conf` y obtener respuestas habladas en letón sin depender de servicios en la nube.
- Lectura de contenidos en letón: artículos, notificaciones o mensajes que deban convertirse a audio para usuarios letones, con la ventaja de una licencia CC0 que elimina fricciones legales en la redistribución.
- Síntesis en el navegador: mediante phoonnx.js se puede generar voz letona del lado del cliente para aplicaciones web accesibles, sin enviar texto a un servidor.
- Sistemas de accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de lectura que necesiten una voz letona ligera y ejecutable en hardware modesto.
- Prototipado de interfaces conversacionales en letón: al ser un modelo de 0,1 GB y ejecutable en CPU, sirve para validar flujos de voz en entornos de desarrollo sin infraestructura GPU.
- Generación de avisos y anuncios automatizados: sistemas de megafonía, transporte público o domótica que requieran mensajes hablados en letón generados dinámicamente.
- Pruebas de pipelines TTS multilingües: como pieza letona dentro de un stack que combine varias voces phoonnx, útil para evaluar cobertura de idiomas en un mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, un modelo VITS de 0,1 GB en ONNX requiere típicamente menos de 1 GB de memoria, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; la arquitectura VITS y el formato ONNX están pensados para ejecución en CPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del repositorio (0,1 GB); no se detallan modelos concretos.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` para OVOS y phoonnx.js para navegador. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.
- Dependencia externa: es necesario instalar espeak-ng en el sistema o el extra `phoonnx[espeak]`; con el port espyak algunos fonemas difieren y pueden producir pronunciaciones incorrectas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Phoonnx / RaivisDejus lv-LV_Aivars) | VITS | letón (lv-LV) | CC0 1.0 | ONNX | Hugging Face, phoonnx, OVOS |
| RaivisDejus/Piper-lv_LV-Aivars-medium | VITS (Piper) | letón (lv-LV) | CC0 1.0 (según la model card upstream) | Piper (ONNX) | Hugging Face, Piper |
| Otras voces VITS de la colección Phoonnx | VITS | varios | variable según el modelo original | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER de fonemización) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo sintetiza letón (`lv-LV`); no es multilingüe.
- Requiere fonemización previa con espeak-ng; sin esa dependencia el modelo no funciona. Con el port espyak pueden aparecer errores de pronunciación en algunas palabras.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de pronunciación incorrecta en nombres propios, siglas, números y palabras extranjeras, dado que la normalización depende de `scriptconv` y espeak.
- No hay información publicada sobre sesgos, calidad subjetiva (MOS) ni robustez ante dominios específicos.
- La licencia CC0 1.0 permite uso comercial y redistribución sin atribución, pero conviene verificar la declaración de licencia del modelo upstream, ya que este repositorio la hereda.
- El número de descargas (99) y de likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad; conviene probar la calidad de audio antes de usarlo en producción.
- No se especifican limitaciones de longitud de texto; los modelos VITS suelen procesar fragmentos cortos y requieren troceado para textos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_RaivisDejus_Piper-lv_LV-Aivars-medium
- Modelo upstream: https://huggingface.co/RaivisDejus/Piper-lv_LV-Aivars-medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
