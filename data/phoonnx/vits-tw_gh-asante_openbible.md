# Phoonnx/vits-tw_gh-asante_openbible

## Resumen

El modelo `vits-tw_gh-asante_openbible` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx para su librería ONNX de TTS. Está especializado en el idioma twi (código `tw`, variante `tw-GH` de Ghana), una lengua kwa hablada principalmente en Ghana, y toma como entrada caracteres del texto (front-end de grafemas), sin conversión fonética intermedia.

El modelo procede del catálogo de modelos preentrenados de Coqui TTS v0.6.2, concretamente del checkpoint `tts_models--tw_asante--openbible--vits`, entrenado sobre el corpus OpenBible en la variedad asante del twi. Phoonnx lo redistribuye en formato ONNX para su uso en Python y en el ecosistema OVOS (Open Voice OS), lo que facilita su despliegue en asistentes de voz y aplicaciones de síntesis embebidas.

Su relevancia radica en ser uno de los pocos modelos TTS públicos para twi con licencia CC-BY-SA 4.0, un idioma con escasa cobertura en herramientas de voz. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto apto para despliegue en CPU y dispositivos de recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | twi (tw-GH, variedad asante) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multiperiodo, junto con un decoder de waveform (HiFi-GAN). El modelo genera audio directamente a partir de la secuencia de entrada sin necesidad de un vocoder externo, lo que simplifica el pipeline de inferencia.

El entrenamiento se realizó sobre el corpus OpenBible en twi (variedad asante), según se desprende del nombre del checkpoint original de Coqui. No se dispone de información sobre el número exacto de horas de audio, la composición detallada del dataset ni si se aplicaron técnicas de fine-tuning adicionales. El front-end de texto utiliza `GraphemePhonemizer` de scriptconv, lo que implica que el modelo opera directamente sobre grafemas normalizados, sin fonemización lingüística explícita.

## Capacidades

- Síntesis de voz a partir de texto en twi (variedad asante, `tw-GH`).
- Entrada basada en grafemas normalizados mediante scriptconv.
- Generación de waveform directamente desde el modelo (sin vocoder separado).
- Integración con la librería phoonnx en Python y con el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Salida en formato WAV mediante `synthesize_wav`.
- No soporta tool calling, agentes, visión ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multilingües más allá del twi.

## Casos de uso

- Asistentes de voz en twi: el modelo puede integrarse en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para dar respuestas habladas en twi en asistentes domésticos o aplicaciones de voz, aprovechando su formato ONNX ligero y su licencia abierta.
- Lectura de textos religiosos y literatura: dado que se entrenó sobre OpenBible, es adecuado para la lectura automatizada de pasajes bíblicos y textos devocionales en asante, con una prosodia ajustada al dominio de entrenamiento.
- Accesibilidad para hablantes de twi: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad dirigidas a personas con discapacidad visual que usen twi como lengua principal.
- Aplicaciones educativas: generación de audio para materiales de aprendizaje de twi, pronunciación de vocabulario y ejercicios de lectura para estudiantes.
- Contenido multimedia localizado: doblaje y narración de vídeos, audiolibros o pódcast en twi para medios comunitarios y creadores de contenido en Ghana.
- Sistemas de información pública: anuncios automatizados y avisos hablados en twi para servicios públicos, transporte o salud en regiones de habla asante, con despliegue en CPU por el reducido tamaño del modelo.
- Prototipado de investigación en TTS de bajos recursos: base para fine-tuning o evaluación de técnicas de síntesis en lenguas con pocos datos, gracias a su licencia CC-BY-SA y su disponibilidad en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo compacto que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobradamente suficiente, aunque no se han publicado requisitos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; el formato ONNX permite su uso con runtimes ONNX estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-tw_gh-asante_openbible (este modelo) | twi (tw-GH) | VITS (ONNX) | no disponible | no aplica | CC-BY-SA 4.0 | Hugging Face (Phoonnx) |
| Coqui TTS VITS (otros idiomas) | múltiples | VITS | no disponible | no aplica | varía por checkpoint | Catálogo Coqui TTS |
| Modelos TTS multilingües genéricos | múltiples (sin twi garantizado) | varía (Tacotron, FastSpeech, etc.) | no disponible | no aplica | varía | varía |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre OpenBible, el modelo puede presentar un sesgo de dominio hacia el registro religioso y una prosodia poco natural fuera de ese contexto.
- Riesgo de alucinación: en TTS, el equivalente es la generación de pronunciaciones incorrectas o artefactos acústicos ante palabras fuera del vocabulario de entrenamiento o grafías no vistas.
- Limitaciones de contexto o idioma: solo soporta twi (tw-GH, asante); no es multilingüe y no se ha evaluado en otras variedades del twi (por ejemplo, akuapem).
- Restricciones de licencia: CC-BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial y para la distribución de audio generado.
- Caveat para producción: no se han publicado métricas de calidad (MOS, inteligibilidad) ni requisitos oficiales de hardware; conviene validar la calidad en el dominio de uso previsto antes de desplegarlo.
- El front-end de grafemas puede no manejar correctamente números, abreviaturas o signos de puntuación complejos sin una normalización previa adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-tw_gh-asante_openbible
- Checkpoint original Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--tw_asante--openbible--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
