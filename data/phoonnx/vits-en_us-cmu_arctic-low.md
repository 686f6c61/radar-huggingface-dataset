# Phoonnx/vits-en_us-cmu_arctic-low

## Resumen

vits-en_us-cmu_arctic-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su sistema de voces Mimic3 y empaquetado por Phoonnx para su biblioteca de inferencia ONNX homónima. Convierte texto en inglés estadounidense en audio, tomando como entrada fonemas IPA generados por el fonemizador gruut, y está pensado para integrarse en asistentes de voz y sistemas embebidos.

El modelo resuelve el problema de la síntesis de voz local y ligera: al distribuirse en formato ONNX y con un tamaño de repositorio de apenas 0,1 GB, puede ejecutarse sin GPU dedicada en entornos de CPU, lo que lo hace adecuado para dispositivos de borde, asistentes domésticos y pipelines de audio de baja latencia.

Su relevancia actual radica en su integración con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite desplegarlo como motor TTS en asistentes de código abierto. La variante "low" hace referencia a la calidad de la voz del corpus CMU Arctic, una de las voces de menor tamaño del catálogo de Mimic3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no detalla variantes) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Autor original | Mycroft AI |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura generativa end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial, junto con un decodificador de audio HiFi-GAN. Este diseño permite generar formas de onda directamente desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo deriva de la voz `en_US/cmu-arctic_low` del repositorio `mimic3-voices` de Mycroft AI, entrenada sobre el corpus CMU Arctic, un conjunto de datos de voz en inglés estadounidense ampliamente utilizado en síntesis de voz. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal del empaquetado es la conversión a ONNX y la integración del front-end textual mediante scriptconv y gruut, que normaliza el texto y lo convierte a fonemas IPA.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut (extra `scriptconv[gruut]`).
- Ejecución local en CPU gracias al formato ONNX y al reducido tamaño del modelo.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Carga y gestión de voces a través de `TTSModelManager` de phoonnx.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz domésticos: el modelo se integra en OVOS mediante el plugin de phoonnx y permite que un asistente de código abierto responda con voz sintetizada en inglés en dispositivos de bajos recursos.
- Sistemas embebidos y dispositivos de borde: al ejecutarse en ONNX sobre CPU y ocupar 0,1 GB, es viable en Raspberry Pi y hardware similar donde no hay GPU disponible.
- Lectura de notificaciones y alertas: puede sintetizar mensajes cortos generados por sistemas de monitorización o domótica, con baja latencia y sin dependencia de servicios en la nube.
- Accesibilidad: conversión de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual en entornos en inglés.
- Generación de audio para prototipos y pruebas: útil en el desarrollo de interfaces conversacionales donde se necesita una voz de referencia rápida y ligera antes de pasar a un modelo de mayor calidad.
- Pipelines de procesamiento por lotes: la naturaleza ONNX del modelo permite integrarlo en flujos automatizados de generación de audio sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues; el modelo está pensado para ejecución en CPU. El repositorio ocupa 0,1 GB, por lo que la memoria RAM necesaria es del orden de cientos de megabytes.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero el autor no documenta requisitos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo, aunque el caso de uso principal es CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-en_us-cmu_arctic-low (este) | VITS | en-US | 0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic3 (p. ej. cmu-arctic high) | VITS | en-US | no disponible | CC-BY-SA-4.0 | ONNX |
| Piper (voces en_US) | VITS | en-US | variable, típicamente decenas de MB | MIT / varias | ONNX |

La comparativa detallada con modelos alternativos no está disponible en la información proporcionada; los datos de la tabla se limitan a lo documentado en el repositorio y en el ecosistema de referencia.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense; no hay capacidades multilingües.
- La variante "low" del corpus CMU Arctic implica una calidad de voz inferior a la de voces de mayor tamaño del catálogo.
- El modelo requiere un front-end de fonemización (gruut) para funcionar; no acepta texto plano directamente sin el pipeline de scriptconv.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- No se dispone de información sobre sesgos de voz, robustez ante texto ruidoso ni tasas de error de pronunciación.
- Riesgo de alucinación no aplica en el sentido textual, pero sí puede producir pronunciaciones incorrectas ante palabras fuera del vocabulario o siglas no normalizadas.
- No hay datos publicados de latencia, throughput ni calidad subjetiva (MOS), lo que dificulta evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-cmu_arctic-low
- Repositorio upstream de Mimic3 voices: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/cmu-arctic_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
