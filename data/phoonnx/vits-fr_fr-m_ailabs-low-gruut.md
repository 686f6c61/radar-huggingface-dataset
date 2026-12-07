# Phoonnx/vits-fr_fr-m_ailabs-low-gruut

## Resumen

vits-fr_fr-m_ailabs-low-gruut es un modelo de sintesis de voz (text-to-speech) en frances de Francia basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto mimic3-voices y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en audio mediante una representacion fonetica intermedia basada en fonemas gruut en alfabeto IPA, lo que permite una pronunciacion controlada y reproducible del frances.

La relevancia de este modelo reside en su caracter ligero y su empaquetado para inferencia ONNX, pensado para entornos de asistencia por voz como OVOS/Mycroft, donde el consumo de recursos es critico. No se trata de un modelo de gran escala: es una voz compacta de calidad "low" (denominacion del autor), disenada para ejecutarse en dispositivos modestos y ofrecer sintesis en tiempo real.

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su orientacion a despliegues ligeros. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end text-to-speech, variacional con inferencia adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto fonemizado) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si existen variantes cuantizadas) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con la perdida de inferencia adversarial (adversarial inference). VITS permite generar audio de forma directa desde texto sin necesidad de un vocoder externo, lo que simplifica el despliegue y reduce la latencia frente a pipelines en cascada.

La entrada de texto no es texto crudo: phoonnx delega la conversion en la libreria scriptconv, que normaliza el texto y lo transforma en fonemas gruut en alfabeto IPA mediante `GruutPhonemizer` del modulo `scriptconv.phonemizers.mul`. Este diseno separa la normalizacion linguistica del modelo acustico. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO; estos datos no estan publicados en la model card.

## Capacidades

- Sintesis de voz en frances de Francia a partir de texto.
- Conversion texto a fonemas IPA mediante gruut y scriptconv antes de la sintesis.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre pesos ONNX, apta para inferencia ligera.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling, agentes ni vision.

## Casos de uso

- Asistentes de voz domoticos en OVOS/Mycroft: el modelo se selecciona como voz francesa en `mycroft.conf` y gestiona las respuestas habladas del asistente; su tamano reducido encaja en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas en frances: sintesis de frases cortas en sistemas de monitorizacion o domotica, con latencia baja al ejecutarse sobre ONNX.
- Accesibilidad para personas con discapacidad visual: lectura de contenido textual en frances en aplicaciones de escritorio o moviles que integren phoonnx.
- Prototipado de interfaces conversacionales: generacion rapida de audio de prueba en frances para validar flujos de dialogo antes de invertir en voces de mayor calidad.
- Sistemas de anuncios en transporte o comercio: reproduccion de mensajes pregrabados o dinamicos en frances, donde la calidad "low" es suficiente.
- Investigacion en TTS: linea base ligera para comparar tecnicas de fonemizacion, normalizacion de texto o cuantizacion sobre modelos VITS.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: generacion determinista de muestras con fonemas controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,1 GB, por lo que la huella de memoria es muy reducida y probablemente inferior a 1 GB en inferencia.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es mas que suficiente, y tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: phoonnx (Python) y el plugin OVOS `ovos-tts-plugin-phoonnx`; al ser ONNX, puede ejecutarse con ONNX Runtime. No se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vits-fr_fr-m_ailabs-low-gruut | VITS | fr-FR | ONNX | CC-BY-SA-4.0 | Voz "low" de Mycroft AI empaquetada por Phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | segun voz | Mismo pipeline phoonnx, distinta voz o idioma |
| Voces mimic3 originales | VITS | varios | formatos propios de mimic3 | segun voz | Origen upstream del modelo |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de sintesis etiquetada como "low" por el autor; no es adecuada para produccion de audio de alta fidelidad.
- Solo soporta frances de Francia (fr-FR); no cubre otros idiomas ni variantes regionales.
- Requiere el fonemizador gruut y la libreria scriptconv con el extra correspondiente; un fallo en la fonemizacion degrada la salida.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con el producto.
- Riesgo de alucinacion acustica y errores de pronunciacion en palabras fuera del vocabulario o siglas no normalizadas.
- No se documentan sesgos especificos, pero al ser una voz de un solo hablante, no representa diversidad de voces.
- No hay informacion publicada sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos y de cobertura linguistica.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fr_fr-m_ailabs-low-gruut
- Upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fr_FR/m-ailabs_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
