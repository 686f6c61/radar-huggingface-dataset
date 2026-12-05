# Phoonnx/matcha-ca-multispeaker_acoustic

## Resumen

matcha-ca-multispeaker_acoustic es un modelo acústico de síntesis de voz (text-to-speech) en catalán, empaquetado en formato ONNX por el proyecto Phoonnx a partir del modelo original `projecte-aina/matxa-tts-cat-multispeaker` desarrollado por Projecte AINA. Su función es convertir fonemas IPA (obtenidos mediante espeak-ng) en un espectrograma mel que posteriormente se transforma en audio mediante un vocoder externo. No genera audio directamente: es la primera etapa de un pipeline de dos fases.

El modelo emplea la arquitectura Matcha-TTS, un modelo de difusión condicional basado en flow matching (conditional flow matching) para la generación de espectrogramas, diseñado para ser ligero y rápido en inferencia. Al estar empaquetado en ONNX y distribuido a través de la librería phoonnx, está pensado para su integración en asistentes de voz y sistemas embebidos, incluyendo el ecosistema OpenVoiceOS (OVOS).

Es relevante para desarrolladores que necesitan TTS en catalán con soporte multihablante, en un formato portable (ONNX) y con una cadena de herramientas abierta. El repositorio ocupa 0,1 GB y acumula 160 descargas, lo que refleja un uso nicho pero activo dentro de la comunidad de asistentes de voz en catalán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching condicional para espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, sin contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos ONNX; cuantizacion no especificada) |
| Idiomas soportados | catalán (`ca`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Vocoder asociado | vocos-multi-alvocat-22khz / wavenext-ca-bsc_lt-22khz |
| Frecuencia de muestreo | 22 kHz (segun vocoder) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo generativo de difusión basado en conditional flow matching que produce espectrogramas mel a partir de fonemas. A diferencia de los modelos autorregresivos, Matcha-TTS genera el espectrograma completo mediante un proceso de integración de flujo, lo que permite una síntesis rápida y de calidad razonable con un número reducido de pasos. El modelo acústico es multihablante, es decir, condiciona la generación sobre una identidad de voz seleccionable.

El entrenamiento original corresponde a Projecte AINA, que publicó el modelo base `matxa-tts-cat-multispeaker`. Los detalles sobre el número de tokens, composición del dataset, horas de audio y si se aplicaron técnicas de RLHF o ajuste fino no están disponibles en la información proporcionada. La innovación destacable del empaquetado es la exportación a ONNX y la integración con un front-end de fonemización basado en espeak-ng (o su port espyak), lo que permite ejecutar el pipeline sin dependencias de frameworks de deep learning pesados.

## Capacidades

- Síntesis de voz en catalán a partir de texto, con conversión previa a fonemas IPA mediante espeak-ng o espyak.
- Soporte multihablante: permite seleccionar distintas voces dentro del mismo modelo acústico.
- Generación de espectrogramas mel que se convierten en audio mediante vocoders compatibles (Vocos o WaveNeXt a 22 kHz).
- Integración con la librería phoonnx y el plugin `ovos-tts-plugin-phoonnx` para asistentes OpenVoiceOS.
- Normalización de texto y conversión de script mediante la librería scriptconv.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente un modelo acústico de TTS.

## Casos de uso

- Asistentes de voz en catalán: integración en OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz en `mycroft.conf` para respuestas habladas en catalán.
- Lectura de textos y notificaciones: síntesis de frases para sistemas de accesibilidad o lectores de pantalla en catalán, con la ventaja de ejecutarse en formato ONNX ligero.
- Aplicaciones de domótica con voz: generación de respuestas habladas en dispositivos embebidos, aprovechando el bajo peso del repositorio (0,1 GB) y la portabilidad de ONNX.
- Generación de audiolibros o contenido pregrabado: síntesis por lotes de textos largos divididos en frases, con selección de voz multihablante para dar variedad.
- Prototipado de interfaces conversacionales: uso en pipelines de investigación de TTS en catalán donde se necesita una etapa acústica intercambiable con distintos vocoders (Vocos o WaveNeXt).
- Sistemas de anuncios públicos o kioscos: síntesis de mensajes dinámicos en catalán en entornos con recursos limitados, al no requerir GPUs dedicadas para la inferencia ONNX.
- Evaluación comparativa de vocoders: al ser un modelo acústico puro, permite emparejarlo con distintos vocoders para medir calidad y latencia en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se especifican cifras.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido del repositorio, aunque no se confirma en la información.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS.
- Latencia y throughput estimados: no disponibles.
- Dependencias: espeak-ng (o el extra `phoonnx[espeak]` con espyak), vocoder compatible descargado automáticamente por phoonnx.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| matcha-ca-multispeaker_acoustic (este) | ca | Matcha-TTS | no disponible | GPL-3.0 | ONNX |
| projecte-aina/matxa-tts-cat-multispeaker | ca | Matcha-TTS | no disponible | GPL-3.0 | no disponible |
| Otros TTS multihablante en catalán | ca | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo genera espectrogramas; requiere un vocoder externo para producir audio, lo que añade una dependencia adicional en el pipeline.
- La fonemización depende de espeak-ng; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo soporta catalán (`ca`); no es multilingüe.
- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft sobre el software que lo integre; conviene revisar la compatibilidad con el producto.
- No hay información sobre sesgos de voz, cobertura de acentos o variedades dialectales del catalán.
- Riesgo de alucinación acústica: como todo modelo generativo de TTS, puede producir artefactos o prosodia incorrecta en textos con abreviaturas, números o símbolos no normalizados.
- No se han publicado benchmarks ni métricas de calidad (MOS) en la información disponible.
- El modelo está empaquetado por un tercero (Phoonnx) a partir del original de Projecte AINA; la licencia upstream se declara GPL-3.0 y debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/matcha-ca-multispeaker_acoustic
- Modelo original: https://huggingface.co/projecte-aina/matxa-tts-cat-multispeaker
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
- Vocoder Vocos: https://huggingface.co/Phoonnx/vocos-multi-alvocat-22khz
- Vocoder WaveNeXt: https://huggingface.co/Phoonnx/wavenext-ca-bsc_lt-22khz
