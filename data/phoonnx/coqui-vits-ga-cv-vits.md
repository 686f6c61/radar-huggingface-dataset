# Phoonnx/coqui-vits-ga-cv-vits

## Resumen

El modelo `coqui-vits-ga-cv-vits`, publicado por Phoonnx bajo el identificador `Phoonnx/coqui-vits-ga-cv-vits`, es un sistema de sintesis de voz (text-to-speech) basado en la arquitectura VITS original de Coqui. Phoonnx no entrena el modelo, sino que lo empaqueta en formato ONNX para su uso con su propia libreria de inferencia TTS, tambien llamada phoonnx, lo que permite ejecutar la sintesis sin depender del framework completo de Coqui TTS.

El modelo esta especializado en gaélico irlandes (etiqueta `ga-IE`) y fue entrenado originalmente sobre el corpus Common Voice. Su funcion principal es convertir texto escrito en gaélico irlandes en audio sintetizado, lo que lo hace relevante para proyectos de preservacion linguistica, accesibilidad y asistentes de voz en esa lengua, un idioma con escasos recursos TTS disponibles.

El repositorio es pequeno (0,1 GB), lo que refleja un modelo compacto y ligero, adecuado para despliegue en entornos con recursos limitados. La licencia BSD-3-Clause permite uso comercial con atribucion. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos exactos de entrenamiento mas alla de la referencia a Common Voice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | gaélico irlandes (`ga-IE`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS produce audio de forma directa a partir del texto sin necesidad de un vocoder separado, lo que simplifica el pipeline de sintesis.

El entrenamiento original lo realizo Coqui sobre el corpus Common Voice para gaélico irlandes, segun indica la model card. No se especifican el numero de horas de audio, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO (no habituales en TTS). La innovacion principal del empaquetado de Phoonnx es la conversion a ONNX y la integracion con la libreria `scriptconv` para la normalizacion del texto y el front-end de grafemas (`GraphemePhonemizer`), lo que permite inferencia ligera y portable.

## Capacidades

- Sintesis de voz a partir de texto en gaélico irlandes (`ga-IE`).
- Front-end basado en grafemas: el texto se normaliza y se convierte en la entrada del modelo mediante `GraphemePhonemizer` de `scriptconv`.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en formato ONNX, lo que facilita el despliegue en Python y en entornos OVOS.
- No soporta tool calling, agentes, vision, audio de entrada ni modo thinking (es un modelo TTS puro).
- Capacidad multilingue limitada exclusivamente al gaélico irlandes.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido textual en gaélico irlandes, permitiendo que usuarios de lectores de pantalla accedan a documentos y webs en ese idioma.
- Preservacion linguistica: integracion en aplicaciones educativas que ensenan gaélico irlandes, generando pronunciaciones sintetizadas para vocabulario y frases de ejemplo.
- Asistentes de voz en OVOS: al instalarse como plugin `ovos-tts-plugin-phoonnx`, permite dotar a asistentes domesticos de una voz en gaélico irlandes configurando el modulo TTS en `mycroft.conf`.
- Audiolibros y narracion automatizada: conversion de textos largos en gaélico a audio para su distribucion como audiolibros o podcasts, gracias a la inferencia ligera en ONNX.
- Sistemas de anuncios publicos o transporte: generacion de avisos hablados en gaélico irlandes para estaciones, aeropuertos o servicios publicos en regiones gaeltacht.
- Prototipado rapido de interfaces de voz: desarrolladores que necesiten una voz gaélica para pruebas de concepto pueden desplegar el modelo con `pip install --pre phoonnx` y la API `TTSModelManager` sin infraestructura pesada.
- Investigacion en TTS de bajos recursos: sirve como linea base para comparar y evaluar mejoras en sintesis de lenguas con pocos datos, dado su origen en Common Voice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, lo que sugiere un modelo muy ligero que probablemente cabe en CPU y en GPU de gama baja.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: muy probablemente si, dado el reducido tamano del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: libreria `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion via ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/coqui-vits-ga-cv-vits` | VITS | ga-IE | BSD-3-Clause | ONNX | Hugging Face (91 descargas) |
| Otros modelos VITS de Coqui (coleccion Phoonnx) | VITS | varios | BSD-3-Clause | ONNX | Hugging Face |
| Coqui TTS original `tts_models--ga--cv--vits` | VITS | ga-IE | BSD-3-Clause | PyTorch | GitHub Releases Coqui TTS v0.8.0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La principal diferencia frente al modelo original de Coqui es el empaquetado en ONNX y la integracion con phoonnx y OVOS.

## Limitaciones y advertencias

- El modelo solo soporta gaélico irlandes (`ga-IE`); no es multilingue.
- Al estar entrenado sobre Common Voice, puede reflejar sesgos de los hablantes del corpus (acentos, genero, edad) y limitaciones de cobertura dialectal.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras fuera del vocabulario o en textos con caracteres no normalizados por `scriptconv`.
- No se dispone de informacion sobre calidad subjetiva (MOS) ni sobre robustez ante ruido o texto mal formado.
- La licencia BSD-3-Clause permite uso comercial, pero requiere mantener el aviso de copyright y la clausula de no endorsement; conviene revisar la licencia upstream de Coqui.
- El modelo esta empaquetado por un tercero (Phoonnx); la responsabilidad sobre el entrenamiento original recae en Coqui.
- No apto para tareas de comprension, generacion de texto, codigo o vision; es exclusivamente TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-ga-cv-vits
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--ga--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Coqui TTS: https://github.com/coqui-ai/TTS
