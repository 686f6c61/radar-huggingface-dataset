# Phoonnx/vits-de_de-glados_turret-medium

## Resumen

El modelo `vits-de_de-glados_turret-medium` es un sistema de síntesis de voz (text-to-speech) en alemán, empaquetado por Phoonnx a partir de un modelo Piper original de systemofapwne. Se trata de una voz concreta del universo GLaDOS (el personaje de Portal), adaptada a la variante alemanya `de-DE` y a un estilo de "torreta" (turret), con arquitectura VITS y pesos en formato ONNX. El modelo no es un LLM: es un sintetizador acústico que convierte fonemas IPA, generados por espeak-ng, en audio.

El modelo resuelve el problema de disponer de una voz alemana concreta y de estilo característico dentro del ecosistema phoonnx y OVOS, sin necesidad de reentrenar. Su relevancia es práctica: permite a desarrolladores de asistentes de voz (Mycroft/OVOS) integrar una voz alemana lista para usar mediante un plugin, y a investigadores reproducir la voz original de Piper en un runtime ONNX ligero.

El repositorio es pequenyo (0,1 GB), lo que refleja un modelo VITS de tamano medio optimizado para inferencia en CPU o GPU modesta. La licencia MIT facilita su uso comercial, aunque el modelo hereda las condiciones de la release original de systemofapwne.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | ONNX (pesos empaquetados en ONNX; no se detallan variantes de cuantizacion) |
| Idiomas soportados | aleman (`de`, variante `de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repo | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo (normalmente basado en flujos y HiFi-GAN) y un discriminador adversarial multiperiodo para el entrenamiento. El modelo recibe fonemas IPA en lugar de texto crudo, lo que exige un front-end de fonemizacion (espeak-ng o el port espyak) antes de la inferencia.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en TTS). La model card indica que el modelo proviene de la release Piper `systemofapwne/piper-de-glados/de/de_DE/glados-turret/medium`, de la que hereda el entrenamiento original; Phoonnx se limita a empaquetarlo para su runtime ONNX y a exponerlo en su coleccion de voces VITS.

## Capacidades

- Sintesis de voz en aleman (`de-DE`) a partir de fonemas IPA.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Front-end de texto basado en scriptconv (`EspeakPhonemizer`).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un sintetizador TTS.
- No soporta otros idiomas distintos del aleman.

## Casos de uso

- Asistentes de voz OVOS/Mycroft en aleman: configurar la voz `piper_community/systemofapwne/de-DE_glados-turret_medium` en `mycroft.conf` para que el asistente responda con una voz alemana concreta sin entrenamiento adicional.
- Prototipado de interfaces conversacionales: usar la API Python de phoonnx para generar respuestas habladas en pruebas de UX de un producto en aleman.
- Demos web de TTS: desplegar la voz en el navegador con phoonnx.js y el demo de TigreGotico para mostrar sintesis alemana sin backend.
- Videojuegos y mods: incorporar la voz "turret" de GLaDOS en mods o proyectos fan en aleman, dado el caracter tematico del modelo.
- Accesibilidad: leer en voz alta contenido en aleman en aplicaciones de lectores de pantalla o asistentes de accesibilidad, con un modelo ligero de 0,1 GB.
- Generacion de audiolibros o podcasts automatizados en aleman: sintetizar guiones fonemizados mediante un pipeline que normalice texto y lo convierta a IPA antes de la inferencia.
- Pruebas de regresion de pipelines TTS: usar el modelo como referencia fija para validar cambios en el front-end de fonemizacion (espeak-ng frente a espyak).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repo (0,1 GB) y la arquitectura VITS, es esperable que quepa en GPU consumer con pocos cientos de MB, aunque no se confirma en la informacion.
- GPU recomendadas: no disponibles en la informacion; VITS suele ejecutarse en CPU sin problemas, y en GPU consumer (por ejemplo, RTX 3060 o superiores) para mayor throughput.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se detalla.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx`, phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS.
- Latencia y throughput: no disponibles.
- Dependencia obligatoria: espeak-ng instalado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-de_de-glados_turret-medium (este) | VITS | de-DE | no aplica | MIT | ONNX | Hugging Face, phoonnx |
| Otras voces Piper `de_DE` (p. ej. thorsten) | VITS | de-DE | no aplica | segun release original | ONNX | Hugging Face, Piper |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | no aplica | MIT (segun coleccion) | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada; la comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta aleman (`de-DE`); no es multilingue.
- Requiere fonemizacion previa con espeak-ng; sin el instalado, el modelo no funciona correctamente.
- El uso de espyak en lugar de espeak-ng puede producir pronunciaciones erroneas en algunas palabras, segun advierte la model card.
- Es un modelo TTS, no un LLM: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de informacion sobre sesgos, tasa de alucinacion (no aplicable en el sentido de LLM) ni evaluacion de calidad (MOS).
- La licencia es MIT, pero la model card remite a las condiciones de la release original de systemofapwne; conviene revisarlas antes de uso comercial.
- El personaje GLaDOS y el universo Portal son propiedad de Valve; el uso del estilo de voz puede tener implicaciones de propiedad intelectual no cubiertas por la licencia del modelo.
- El modelo esta empaquetado para phoonnx; usarlo fuera de ese runtime requiere adaptar la carga de pesos ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-glados_turret-medium
- Release original: https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados-turret/medium
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- VITS (paper original, referencia de arquitectura): no disponible en la informacion proporcionada
