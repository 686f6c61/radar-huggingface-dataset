# Phoonnx/vits-hitz-eu_maider

## Resumen

vits-hitz-eu_maider es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el centro HiTZ (Universidad del País Vasco) y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo convierte texto en euskera (variedad `eu-ES`) en audio inteligible, partiendo de una representación fonémica intermedia generada por el fonemizador AhoTTS.

El modelo no es un LLM ni un transformer generativo de texto: es un sistema TTS de extremo a extremo que combina un codificador de texto, un predictor de duración y un decodificador acústico con un vocoder integrado, todo ello exportado a formato ONNX para inferencia ligera. Su relevancia radica en que cubre una lengua de bajos recursos como el euskera, para la que existen pocos sistemas TTS de calidad disponibles y menos aún con licencia permisiva.

El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace desplegable en entornos con recursos muy limitados, incluidos dispositivos de borde. Está integrado en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, lo que facilita su uso en asistentes de voz autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con vocoder integrado), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | euskera (`eu-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto basado en transformer, un predictor de duración estocástico, un decodificador acústico con normalizing flows y un vocoder basado en GAN (HiFi-GAN), todo entrenado conjuntamente con una pérdida adversarial y una pérdida de coincidencia espectral. Esta integración elimina la necesidad de un vocoder separado en tiempo de inferencia y permite generar audio de forma directa a partir de fonemas.

El modelo original fue entrenado por HiTZ Center y publicado como `HiTZ/TTS-eu_maider`. Phoonnx lo ha reempaquetado en ONNX para su librería `phoonnx`, que gestiona la carga del modelo, la selección de voces y la síntesis. El front-end textual delega en `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador `AhoTTSPhonemizer` del paquete `scriptconv_copyleft.phonemizers.eu`. No se dispone de información sobre el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de fine-tuning o adaptación de hablante.

## Capacidades

- Síntesis de voz a partir de texto en euskera (`eu-ES`), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante el fonemizador AhoTTS integrado en `scriptconv`.
- Generación de audio de una sola voz (la voz `hitz/eu_maider-vits`), sin soporte multi-hablante documentado.
- Integración con el ecosistema OVOS a través de `ovos-tts-plugin-phoonnx`, seleccionable desde `mycroft.conf`.
- Inferencia en Python mediante `TTSModelManager` y el método `synthesize_wav`.
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU sin GPU dedicada.
- No soporta tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz autoalojados en euskera: el modelo se integra como módulo TTS en OVOS mediante `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en euskera en un asistente doméstico sin depender de servicios en la nube.
- Lectura de contenido en euskera: conversión de artículos, noticias o documentación a audio para consumo pasivo, aprovechando que el modelo cabe en 0,1 GB y puede ejecutarse en CPU.
- Accesibilidad para personas con discapacidad visual: síntesis de textos en euskera en aplicaciones de lectura de pantalla, con latencia baja al no requerir GPU.
- Señalización y anuncios automatizados: generación de avisos hablados en euskera para transporte público, aeropuertos o edificios públicos, donde se requiere una voz consistente y reproducible.
- Pruebas de calidad lingüística: uso del modelo para generar corpus de audio en euskera y evaluar inteligibilidad o naturalidad en pipelines de investigación en TTS de bajos recursos.
- Prototipado de interfaces conversacionales: integración en bots de voz o sistemas IVR en euskera para validar flujos de conversación antes de invertir en un sistema TTS comercial.
- Educación y aprendizaje de euskera: generación de pronunciaciones de referencia a partir de texto para materiales didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo ONNX de ~0,1 GB, es probable que quepa en menos de 1 GB de memoria, pero no se confirma en la información proporcionada.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- ¿Cabe en GPU consumer? Sí, con alta probabilidad, dado el tamaño del repositorio (0,1 GB), aunque no se documenta oficialmente.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño repo |
|---|---|---|---|---|---|
| vits-hitz-eu_maider (este modelo) | VITS | eu-ES | Apache 2.0 | ONNX | ~0,1 GB |
| HiTZ/TTS-eu_maider (upstream) | VITS | eu-ES | Apache 2.0 | no disponible | no disponible |
| Otros VITS de la colección Phoonnx | VITS | varias lenguas | según modelo | ONNX | variable |

No se dispone de datos de rendimiento comparativo (MOS, intelligibility) entre este modelo y alternativas. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo mono-hablante y mono-idioma: solo sintetiza euskera (`eu-ES`) con una única voz; no admite cambio de hablante ni otros idiomas.
- Dependencia del fonemizador AhoTTS: la calidad de la síntesis depende de la correcta conversión texto-fonema; errores en la normalización o en palabras fuera de vocabulario pueden degradar la salida.
- Riesgo de pronunciación incorrecta en neologismos, nombres propios o siglas no cubiertos por el fonemizador.
- No se documentan sesgos de género, edad o acento de la voz, ni la composición del dataset de entrenamiento, lo que impide evaluar su representatividad.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (`HiTZ/TTS-eu_maider`) y de las dependencias (`scriptconv`, `phoonnx`) antes de desplegar en producción.
- No hay información sobre latencia, throughput ni calidad perceptual (MOS) publicada, lo que limita la evaluación previa al despliegue.
- El repositorio se actualizó por última vez en noviembre de 2026 según los metadatos; conviene comprobar la vigencia del empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-eu_maider
- Modelo upstream: https://huggingface.co/HiTZ/TTS-eu_maider
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
