# Phoonnx/vits-nl-pmk-low-gruut

## Resumen

vits-nl-pmk-low-gruut es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic 3 y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo convierte texto en neerlandés (`nl`), fonemizado con gruut en alfabeto IPA, en audio sintetizado. Su propósito es ofrecer una voz neerlandesa ligera y desplegable en entornos con recursos limitados, como asistentes de voz locales.

El modelo se distribuye como pesos ONNX dentro del ecosistema phoonnx, lo que permite su ejecución en Python y en el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un diseño compacto orientado a inferencia rápida en CPU.

Es relevante para desarrolladores que necesiten TTS neerlandés de código abierto con licencia CC-BY-SA-4.0, sin dependencia de servicios en la nube. No se trata de un modelo de lenguaje generativo, sino de un sistema acústico especializado en una única tarea y un único idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | neerlandes (`nl`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. Genera audio de forma directa a partir de fonemas, sin necesidad de un vocoder externo en la inferencia. El modelo aquí empaquetado corresponde a la voz `pmk_low` del repositorio mimic3-voices de Mycroft AI, convertida a ONNX para su uso con phoonnx.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste adicionales. La model card solo indica el origen upstream y el front-end de texto (gruut, alfabeto IPA). El sufijo `low` sugiere una variante de calidad o tamaño reducido dentro del catálogo de voces de Mimic 3, pero no se detalla su significado técnico.

## Capacidades

- Síntesis de voz (text-to-speech) en neerlandés a partir de texto plano.
- Fonemización automática mediante gruut en alfabeto IPA antes de la inferencia.
- Generación de audio WAV directamente a través de la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en el asistente OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución local en ONNX, sin dependencia de servicios externos.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No soporta visión, audio de entrada ni otros idiomas distintos del neerlandés.

## Casos de uso

- Asistentes de voz locales en neerlandés: el modelo se integra en OVOS mediante el plugin phoonnx y permite respuestas habladas sin conexión a internet, adecuado para dispositivos domésticos con recursos limitados.
- Lectura de notificaciones y alertas: un sistema domótico puede convertir mensajes de texto en audio neerlandés para avisos por altavoz, aprovechando el tamaño reducido del modelo (~0,1 GB).
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido textual en neerlandés en aplicaciones de escritorio o móviles que ejecuten ONNX Runtime.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz neerlandesa gratuita para pruebas de usabilidad o demos de chatbots, sin coste de API.
- Generación de audio para contenido educativo: creación de narraciones en neerlandés para cursos, audiolibros o material didáctico, con la salvedad de la licencia CC-BY-SA-4.0.
- Sistemas de información pública: anuncios automatizados en estaciones, aeropuertos o edificios públicos donde se requiera TTS neerlandés embebido en hardware modesto.
- Pruebas de pipelines TTS multilingües: uso como componente neerlandés dentro de un sistema que seleccione voces por idioma, gracias a la integración con phoonnx y scriptconv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo ONNX de ~0,1 GB, es probable que la inferencia se realice en CPU sin GPU dedicada, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles; el modelo no requiere GPU para funcionar según el enfoque de phoonnx (inferencia ONNX).
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del repositorio, aunque no se especifica oficialmente.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-nl-pmk-low-gruut | VITS | nl | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (p. ej. en_US) | VITS | en, otros | variable | CC-BY-SA-4.0 (upstream) | ONNX / otros |
| Piper (voces neerlandesas) | VITS | nl | variable | MIT (mayoria) | ONNX |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada. La comparación se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- Modelo mono-idioma: solo sintetiza neerlandés; no admite otros idiomas.
- Requiere fonemización previa con gruut; un texto mal normalizado o con caracteres no soportados puede degradar la calidad del audio.
- No se dispone de información sobre sesgos acústicos, calidad subjetiva (MOS) ni robustez ante dominios específicos.
- Riesgo de pronunciación incorrecta en nombres propios, siglas o términos extranjeros, habitual en sistemas TTS basados en fonemas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir al autor original (Mycroft AI). Revisar implicaciones antes de integrar en productos propietarios.
- El modelo es una conversión de un upstream de Mycroft AI; no se garantiza soporte ni mantenimiento por parte de Phoonnx más allá del empaquetado.
- No apto para tareas de razonamiento, generación de texto ni procesamiento multimodal.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-nl-pmk-low-gruut)
- [Repositorio upstream mimic3-voices (voz pmk_low)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/pmk_low)
- [Librería phoonnx](https://github.com/TigreGotico/phoonnx)
- [Librería scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
