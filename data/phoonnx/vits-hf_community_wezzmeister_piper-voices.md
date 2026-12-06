# Phoonnx/vits-hf_community_wezzmeister_piper-voices

## Resumen

`Phoonnx/vits-hf_community_wezzmeister_piper-voices` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el autor wezzmeister dentro del proyecto Piper Voices y reempaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo genera audio a partir de texto en sueco de Suecia (`sv-SE`) y se distribuye en formato ONNX, lo que permite ejecutarlo sin depender de PyTorch en el entorno de producción.

La relevancia de este modelo es fundamentalmente práctica: forma parte del ecosistema de voces Piper reempaquetadas para phoonnx, una librería que integra síntesis de voz en asistentes como OVOS (Open Voice OS). Su tamaño de repositorio es de solo 0,1 GB, lo que lo hace adecuado para despliegues ligeros en CPU o en dispositivos de borde. El modelo no es un LLM ni un modelo multimodal: es un sistema TTS condicionado por fonemas.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a TTS) ni los datos exactos de entrenamiento en la información proporcionada. La ficha se limita, por tanto, a los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | sueco de Suecia (`sv-SE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. El modelo acepta fonemas IPA generados por espeak-ng (o por el port espyak) y produce directamente la forma de onda, sin necesidad de un vocoder separado. Esta característica es la que permite empaquetar la voz completa en un único grafo ONNX de pequeño tamaño.

El modelo original fue entrenado por wezzmeister dentro del proyecto `wezzmeister/piper-voices`, orientado a voces Piper. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La model card tampoco documenta innovaciones técnicas adicionales más allá de la propia arquitectura VITS y el front-end fonemizador basado en espeak-ng.

## Capacidades

- Síntesis de voz a partir de texto en sueco de Suecia (`sv-SE`).
- Conversión de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Normalización y conversión de texto delegada a la librería scriptconv.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en sueco: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en `sv-SE` en asistentes domésticos con un consumo de recursos mínimo (repositorio de 0,1 GB).
- Síntesis en dispositivos de borde: al distribuirse como ONNX y no requerir PyTorch, puede ejecutarse en Raspberry Pi o dispositivos similares con CPU, útil para terminales de información pública en sueco.
- Lectura de contenido accesible: conversión de artículos, notificaciones o mensajes de interfaz a voz para aplicaciones de accesibilidad en sueco, aprovechando la inferencia rápida de VITS.
- Prototipado de interfaces conversacionales: equipos que desarrollan productos para el mercado sueco pueden validar flujos de voz sin depender de servicios en la nube, gracias a la licencia MIT y a la ligereza del modelo.
- Síntesis en el navegador: mediante phoonnx.js, el modelo puede ejecutarse en cliente para demos o aplicaciones web que necesiten leer texto en sueco sin enviar datos a un servidor.
- Integración en pipelines de generación de audio por lotes: la API de phoonnx permite sintetizar frases de forma programática, útil para generar avisos, audiolibros cortos o mensajes pregrabados en sueco.
- Pruebas de regresión de TTS: al ser una voz empaquetada con metadatos claros (upstream, fonemizador, idioma), sirve como referencia para comparar calidad entre distintas voces Piper en evaluaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de métricas MOS (Mean Opinion Score), WER ni comparativas objetivas de calidad de audio para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no es necesario GPU; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de memoria libre es más que suficiente.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia adicional: es necesario instalar espeak-ng en el sistema (o el extra `phoonnx[espeak]` con el port espyak).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (vits-hf_community_wezzmeister_piper-voices) | VITS | sv-SE | 0,1 GB (repo) | MIT | Hugging Face, phoonnx |
| Otras voces de `wezzmeister/piper-voices` | VITS | multiples | variable | MIT (upstream) | Hugging Face |
| Coleccion VITS de Phoonnx | VITS | multiples | variable | variable | Hugging Face |
| Piper TTS (proyecto original) | VITS | multiples | variable | MIT | GitHub |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza voz en sueco de Suecia (`sv-SE`); no soporta otros idiomas.
- La calidad de pronunciación depende del fonemizador: con espyak algunos fonemas difieren de espeak-ng y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng en el sistema (o el extra `phoonnx[espeak]`) para funcionar correctamente.
- No se dispone de información sobre sesgos acústicos, variedad de hablantes ni cobertura de registros (formal, coloquial).
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con métricas de LLM.
- La licencia es MIT, lo que permite uso comercial, pero la model card remite a los términos del release upstream (`wezzmeister/piper-voices`); conviene verificar dichos términos antes de un despliegue comercial.
- No se documentan límites de longitud de entrada; en la práctica VITS sintetiza por frase, por lo que textos largos deben segmentarse.
- No se han publicado benchmarks objetivos de calidad de audio, por lo que la evaluación subjetiva (MOS) queda pendiente de pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_wezzmeister_piper-voices
- Upstream (voces Piper de wezzmeister): https://huggingface.co/wezzmeister/piper-voices
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
