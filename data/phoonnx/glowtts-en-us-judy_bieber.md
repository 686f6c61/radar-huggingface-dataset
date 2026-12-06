# Phoonnx/glowtts-en-us-judy_bieber

## Resumen

Glow-TTS en inglés estadounidense con la voz "judy_bieber", empaquetado en formato ONNX por Phoonnx para su librería de síntesis de voz `phoonnx`. El modelo original procede del proyecto Rhasspy Larynx (versión 1.0), un conjunto de voces TTS de código abierto pensado para asistentes de voz locales y sistemas de domótica. Phoonnx se limita a convertir los pesos originales a ONNX y a publicarlos con un envoltorio que facilita su uso en Python y en el ecosistema OVOS/Mycroft.

Se trata de un modelo acústico Glow-TTS: recibe fonemas IPA generados por el fonemizador gruut y produce un espectrograma que después se convierte en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, también alojado en Hugging Face. No es un modelo de lenguaje ni un sistema TTS de extremo a extremo basado en transformers generativos; es una arquitectura flow-based específica para síntesis de voz, con un tamaño de repositorio de 0,1 GB y una única voz en inglés de EE. UU.

Su relevancia es acotada: sirve para quienes necesitan una voz TTS ligera, ejecutable en CPU, integrable en asistentes de voz offline (OVOS, Rhasspy) y con un pipeline reproducible. No obstante, la licencia no está registrada, el modelo tiene un uso muy limitado (84 descargas, 0 likes) y la voz concreta puede plantear problemas de derechos de imagen o nombre, por lo que conviene revisar el origen antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico flow-based) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | inglés estadounidense (`en-US`) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela la distribución del espectrograma mel condicionado a una secuencia de fonemas. A diferencia de los TTS autorregresivos, permite alineamiento monotónico mediante atención con máscara y decodificación paralela, lo que reduce la latencia. El modelo aquí publicado es el checkpoint `en-us_judy_bieber-glow_tts` de Rhasspy Larynx v1.0, entrenado originalmente por Rhasspy sobre datos de voz en inglés de EE. UU. No se dispone de información sobre el número de horas de audio, la composición del dataset ni si hubo ajuste fino con RLHF o DPO (no aplica en TTS clásico).

El pipeline completo consta de dos etapas: (1) el texto se normaliza y se convierte a fonemas IPA mediante `scriptconv` con el fonemizador gruut; (2) el modelo Glow-TTS genera el espectrograma y el vocoder HiFi-GAN `hifigan-multi-vctk-small` lo transforma en forma de onda. Phoonnx descarga automáticamente el vocoder junto con la voz. No se documentan innovaciones técnicas adicionales más allá del empaquetado ONNX y la integración con OVOS.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto plano.
- Fonemización IPA mediante gruut, con normalización de texto previa por `scriptconv`.
- Generación de espectrogramas mel y conversión a audio WAV mediante HiFi-GAN.
- Integración con el ecosistema OVOS/Mycroft a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en CPU o GPU mediante ONNX Runtime (no requiere infraestructura de gran escala).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No soporta visión, audio de entrada ni modo thinking.
- No es multilingüe: únicamente `en-US`.

## Casos de uso

- Asistentes de voz offline en el hogar: el modelo se integra en OVOS/Mycroft para leer respuestas del asistente sin conexión a Internet, gracias a su tamaño reducido (0,1 GB) y a la ejecución vía ONNX Runtime en CPU.
- Domótica y sistemas embebidos: al ser un modelo ligero y ONNX, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para anuncios de estado, alarmas o confirmaciones por voz.
- Lectura de notificaciones y alertas: síntesis de frases cortas en inglés para sistemas de monitorización, con latencia baja por la decodificación paralela de Glow-TTS.
- Pruebas de integración TTS en pipelines de CI: el paquete `phoonnx` permite generar audios de referencia de forma reproducible para tests de regresión de voz.
- Generación de audiolibros o contenido narrado en inglés de EE. UU. con una única voz, siempre que se respeten los términos del upstream (Rhasspy Larynx v1.0).
- Prototipado de interfaces conversacionales: sirve como voz de sustitución en demos de asistentes antes de migrar a un TTS comercial o a un modelo multilingüe.
- Investigación en TTS: comparación de la calidad de Glow-TTS frente a modelos más recientes (VITS, FastSpeech 2) usando el mismo vocoder HiFi-GAN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0,1 GB) se espera que quepa holgadamente en GPUs de gama baja e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA o DirectML) es suficiente. Para CPU, un procesador moderno de 4 núcleos debería bastar para frases cortas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-en-us-judy_bieber (este) | Glow-TTS + HiFi-GAN | en-US | no aplica | other (sin registrar) | Hugging Face, ONNX |
| Otras voces Rhasspy Larynx v1.0 | Glow-TTS + HiFi-GAN | varios (en-US, etc.) | no aplica | según upstream (MIT en el proyecto Larynx, verificar) | GitHub Rhasspy, Hugging Face |
| Piper (rhasspy/piper) | VITS | múltiples | no aplica | MIT (proyecto) | GitHub, Hugging Face |
| Coqui TTS (voces XTTS/vITS) | VITS/XTTS | multilingüe | variable | MPL 2.0 / Coqui CPML | GitHub, Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la información proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible revisar el release upstream de Rhasspy Larynx v1.0 antes de cualquier uso comercial.
- El nombre de la voz ("judy_bieber") puede implicar riesgos de derechos de imagen o de marca; no se documenta el origen del consentimiento de la voz.
- Modelo monolingüe (`en-US`); no apto para otros idiomas sin un fonemizador y un modelo acústico distintos.
- Calidad de síntesis limitada por la arquitectura Glow-TTS y el vocoder HiFi-GAN small; puede presentar artefactos en frases largas o con puntuación compleja.
- Sin soporte de control de prosodia avanzado, emociones ni estilos.
- Riesgo de pronunciación incorrecta de nombres propios, siglas y términos técnicos no cubiertos por gruut.
- Repositorio con muy poca tracción (84 descargas, 0 likes) y sin mantenimiento documentado; la fecha de creación indicada (2026) es inconsistente con el resto de metadatos.
- No se documentan sesgos específicos, pero al ser una única voz en inglés de EE. UU. no representa diversidad lingüística ni acentual.
- No apto para clonación de voz, diálogo multi-turno ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-judy_bieber
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_judy_bieber-glow_tts.tar.gz
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Proyecto Rhasspy Larynx: https://github.com/rhasspy/larynx
