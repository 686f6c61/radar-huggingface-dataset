# Phoonnx/vits-es_es-davefx-medium-espeak

## Resumen

vits-es_es-davefx-medium-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la colección piper-voices en la ruta es/es_ES/davefx/medium, y ha sido reconvertido al formato y a las convenciones de entrada de phoonnx. Su función es convertir texto en castellano de España (es-ES) en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA.

El modelo resuelve el problema de disponer de una voz TTS ligera, ejecutable en CPU mediante ONNX Runtime y con licencia MIT, pensada para asistentes de voz y aplicaciones de lectura en tiempo real. Su tamaño de repositorio es de aproximadamente 0,1 GB, lo que lo sitúa en la gama de voces "medium" de Piper, un compromiso entre calidad y velocidad de inferencia. Es relevante en el ecosistema OVOS/Mycroft, donde se integra mediante el plugin ovos-tts-plugin-phoonnx.

Conviene señalar que el propio autor indica que este repositorio está reemplazado por una versión posterior (vits-es_es-davefx-medium-espeak-v2), en la que la voz se reentrenó sobre los modelos base de Piper 1.5. Por tanto, esta ficha describe la versión original, que sigue disponible pero ya no es la recomendada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es-ES (castellano de España) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx (ONNX Runtime) |
| Pipeline | text-to-speech |
| Autor original | Rhasspy (piper-voices) |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial en entrenamiento. VITS sintetiza directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder externo separado, lo que reduce la latencia y simplifica el despliegue.

El modelo original fue entrenado por Rhasspy dentro del proyecto Piper, una iniciativa de TTS neuronal ligero orientado a asistentes de voz. La entrada no es texto crudo, sino fonemas espeak en alfabeto IPA, generados por espeak-ng o por el port espyak. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias, dado que se trata de un modelo TTS y no de un modelo de lenguaje. La innovación destacable es el empaquetado para phoonnx, que permite ejecutar la voz en Python y en OVOS, así como en el navegador mediante phoonnx.js.

## Capacidades

- Síntesis de voz a partir de texto en castellano de España (es-ES), con salida en formato WAV.
- Conversión de texto a fonemas espeak (IPA) mediante la librería scriptconv, con el fonemizador EspeakPhonemizer.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración como plugin de TTS en OVOS/Mycroft mediante ovos-tts-plugin-phoonnx.
- Ejecución en navegador mediante phoonnx.js, con demo en vivo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz domésticos: el modelo se integra en OVOS/Mycroft como módulo TTS, permitiendo respuestas habladas en castellano con baja latencia al ejecutarse en CPU mediante ONNX Runtime.
- Lectura de textos en aplicaciones de accesibilidad: convierte artículos o notificaciones en audio para personas con discapacidad visual, aprovechando su licencia MIT y su reducido tamaño (~0,1 GB).
- Sistemas de megafonía y avisos automatizados: genera anuncios pregrabados o dinámicos en es-ES para estaciones, aeropuertos o comercios, donde la naturalidad "medium" es suficiente y prima la velocidad.
- Integración en pipelines de CI/CD para pruebas de voz: permite generar audios de referencia en tests automáticos de aplicaciones de voz, al ser un modelo determinista y ligero.
- Prototipado de interfaces conversacionales: sirve para validar flujos de diálogo en castellano antes de invertir en voces comerciales de mayor calidad.
- Aplicaciones web sin backend de GPU: mediante phoonnx.js, puede sintetizar voz en el navegador del cliente, reduciendo costes de servidor y mejorando la privacidad.
- Generación de audiolibros o pódcasts de bajo coste: para contenido en castellano donde no se requiere una voz expresiva de alta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. En caso de usar GPU, no se especifican modelos compatibles.
- Cabe en GPU de consumo: sí, por su reducido tamaño (~0,1 GB), aunque su diseño es para CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS/Mycroft), phoonnx.js (navegador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia externa: requiere espeak-ng instalado (o el extra phoonnx[espeak] con espyak).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-es_es-davefx-medium-espeak (este) | VITS | es-ES | MIT | ONNX | Hugging Face, phoonnx |
| vits-es_es-davefx-medium-espeak-v2 | VITS (reentrenado Piper 1.5) | es-ES | MIT | ONNX | Hugging Face, phoonnx |
| Otras voces piper-voices es_ES | VITS | es-ES | MIT (según upstream) | ONNX | Hugging Face, rhasspy/piper-voices |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre estas variantes. La diferencia principal entre este modelo y su versión v2 es el reentrenamiento sobre los modelos base de Piper 1.5, que según el autor reemplaza a esta versión.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica que la versión v2 sustituye a este repositorio; se recomienda migrar para producción.
- Dependencia de espeak-ng: sin espeak-ng instalado, se usa espyak, cuyos fonemas difieren y pueden provocar errores de pronunciación en algunas palabras.
- Entrada restringida a fonemas espeak en IPA: no acepta texto crudo directamente sin el front-end de scriptconv.
- Solo castellano de España (es-ES): no soporta otros idiomas ni variantes regionales.
- Calidad "medium": no es una voz expresiva de alta gama; puede presentar prosodia limitada en textos largos o complejos.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero puede producir pronunciaciones incorrectas ante fonemas mal generados.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia upstream de rhasspy/piper-voices.
- Sin datos de benchmarks ni de sesgos: no se dispone de evaluaciones objetivas publicadas en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-davefx-medium-espeak
- Versión v2 (reemplazo): https://huggingface.co/Phoonnx/vits-es_es-davefx-medium-espeak-v2
- Upstream piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/es/es_ES/davefx/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
