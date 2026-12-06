# Phoonnx/vits-it_it-aurora

## Resumen

vits-it_it-aurora es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede del repositorio kirys79/piper_italiano, en concreto de la voz "Aurora", y ha sido adaptado para ejecutarse mediante el runtime phoonnx con pesos en formato ONNX. Está especializado exclusivamente en italiano (it-IT) y su entrada de texto se realiza a través de fonemas espeak en alfabeto IPA.

El modelo resuelve el problema de la síntesis de voz offline en italiano dentro del ecosistema OVOS (Open Voice OS), permitiendo integrar una voz neuronal en asistentes locales sin dependencia de servicios en la nube. Su empaquetado como ONNX facilita el despliegue en entornos con recursos limitados, y el tamaño del repositorio (aproximadamente 0,1 GB) indica un modelo compacto orientado a inferencia en CPU o GPU modesta.

La relevancia actual del modelo radica en su integración con la cadena de herramientas de Phoonnx (scriptconv para normalización y fonemización, phoonnx.js para ejecución en navegador) y en su licencia CC-BY-4.0, que permite uso comercial con atribución. No obstante, se trata de un modelo de nicho con escasa tracción (91 descargas, 0 likes) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si existen variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue. En este caso, la entrada son fonemas espeak en IPA, producidos por el fonemizador `EspeakPhonemizer` de la librería scriptconv.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. El modelo original (kirys79/piper_italiano/Aurora) fue entrenado presumiblemente con el pipeline de Piper, pero la model card no detalla el proceso de entrenamiento. La innovación técnica destacable es el empaquetado en ONNX para inferencia portable y la integración con el ecosistema phoonnx/OVOS, que permite ejecución tanto en Python como en navegador mediante phoonnx.js.

## Capacidades

- Síntesis de voz en italiano (it-IT) a partir de texto escrito, con salida en formato WAV.
- Fonemización mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`), con entrada en alfabeto IPA.
- Ejecución offline en Python mediante `phoonnx.model_manager.TTSModelManager`.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en navegador mediante phoonnx.js (demo en tigregotico.pt/demo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS puro).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al italiano.

## Casos de uso

- Asistentes de voz locales en italiano: integración en OVOS como módulo TTS para responder a comandos de voz sin conexión a internet, usando el plugin `ovos-tts-plugin-phoonnx` y seleccionando la voz `piper_community/kirys79/it-IT_Aurora` en `mycroft.conf`.
- Lectura de textos en aplicaciones de accesibilidad: conversión de documentos o notificaciones a audio en italiano para usuarios con discapacidad visual, gracias a la inferencia ONNX ligera (~0,1 GB) que cabe en dispositivos de gama baja.
- Generación de audiolibros o pódcasts en italiano: síntesis por lotes de guiones largos con la API de Python de phoonnx, escribiendo la salida en ficheros WAV mediante `voice.synthesize_wav`.
- Sistemas de megafonía y anuncios automatizados: generación dinámica de avisos en italiano (estaciones, aeropuertos, comercios) con latencia baja al ejecutarse en CPU mediante ONNX Runtime.
- Prototipado de interfaces conversacionales en italiano: uso en entornos de desarrollo para validar flujos de voz antes de contratar un servicio TTS comercial, aprovechando la licencia CC-BY-4.0.
- Educación y aprendizaje de italiano: generación de pronunciaciones de frases para aplicaciones de idiomas, con entrada fonémica IPA que permite control preciso de la pronunciación.
- Integración web sin backend: uso de phoonnx.js para sintetizar voz en el navegador en aplicaciones web en italiano, evitando enviar texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (~0,1 GB) se estima un consumo inferior a 1 GB, apto para CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en dispositivos embebidos tipo Raspberry Pi.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-it_it-aurora (este modelo) | VITS | it-IT | no aplica | CC-BY-4.0 | ONNX | Hugging Face, 91 descargas |
| Piper voces italianas (kirys79/piper_italiano) | VITS | it-IT | no aplica | no disponible en la informacion | ONNX | Hugging Face (upstream) |
| Coqui TTS (modelos VITS multilingues) | VITS / otros | varios | no aplica | MPL-2.0 (segun version) | varios | GitHub / Hugging Face |
| Meta MMS-TTS (italiano) | VITS | it | no aplica | CC-BY-NC-4.0 | varios | Hugging Face |

La comparativa se limita a alternativas de la misma categoría (TTS neuronal ligero). No se dispone de datos de rendimiento comparativo (MOS, WER) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en italiano (it-IT); no sintetiza otros idiomas.
- La fonemización depende de espeak-ng; si se usa el port espyak, algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- No se han publicado métricas de calidad (MOS, intelligibility) ni benchmarks, por lo que la calidad subjetiva no está verificada de forma independiente.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir pronunciaciones erróneas en palabras fuera del dominio de entrenamiento o en siglas y extranjerismos.
- Licencia CC-BY-4.0: permite uso comercial con atribución al autor original (kirys79) y a Phoonnx; es obligatorio citar la fuente.
- El modelo tiene escasa tracción (91 descargas, 0 likes) y no ha sido actualizado desde noviembre de 2026, lo que puede indicar falta de mantenimiento.
- No apto para clonación de voz ni control de estilo/emoción (VITS estándar no expone estas capacidades en este empaquetado).
- Requiere instalar espeak-ng en el sistema o el extra `phoonnx[espeak]`; sin ello, el modelo no puede procesar texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-aurora
- Modelo upstream (kirys79/piper_italiano/Aurora): https://huggingface.co/kirys79/piper_italiano/tree/main/Aurora
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
