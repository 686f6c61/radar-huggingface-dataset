# Phoonnx/vits-en_us-hfc_male-medium

## Resumen

vits-en_us-hfc_male-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original procede de Rhasspy, concretamente de la coleccion piper-voices en la ruta en/en_US/hfc_male/medium, y se distribuye como un artefacto ONNX listo para inferencia en Python y en el ecosistema OVOS. Su proposito es convertir texto en ingles estadounidense en audio inteligible con una voz masculina de calidad media, usando fonemas espeak como entrada.

El modelo no es un LLM ni un sistema generativo de proposito general: es un sintetizador neuronal de voz de un solo hablante y un solo idioma. Su relevancia practica radica en que el empaquetado para phoonnx elimina la friccion de integrar VITS en asistentes de voz locales, plugins de OVOS y aplicaciones que necesitan TTS offline sin depender de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto y desplegable en hardware modesto.

La ficha describe un artefacto de inferencia empaquetado, no un entrenamiento nuevo: la autoria del modelo subyacente es de Rhasspy y Phoonnx actua como distribuidor y mantenedor del formato ONNX y de la integracion con su libreria. Por tanto, las capacidades, limitaciones y calidad de sintesis deben atribuirse al modelo VITS original, mientras que el valor anadido del repositorio esta en la portabilidad y la API de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis de voz neuronal end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Hablantes | un solo hablante (voz masculina, calidad media) |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en un unico entrenamiento. El modelo empaquetado aqui corresponde a la variante medium de la voz hfc_male de Piper, es decir, un checkpoint ya entrenado por Rhasspy y exportado a ONNX para inferencia. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no lo documenta.

La innovacion tecnica relevante en este repositorio no esta en el entrenamiento sino en el empaquetado: Phoonnx convierte el checkpoint original en un artefacto ONNX cargable mediante TTSModelManager, con un front-end de texto basado en scriptconv que normaliza el texto y lo convierte a fonemas espeak. El modelo espera fonemas en alfabeto IPA generados por espeak-ng; si se usa la alternativa espyak, algunos fonemas difieren y pueden producir pronunciaciones incorrectas. La inferencia es puramente local y no requiere GPU dedicada.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Voz masculina de un solo hablante, calidad media, adecuada para lectura de frases y respuestas cortas.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx, seleccionable en mycroft.conf.
- Uso en navegador a traves de phoonnx.js con entrada espeak o unicode, con demo publica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es multilingue: solo en-US.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS y permite respuestas habladas sin conexion a internet, usando la voz piper/en_US-hfc_male-medium configurada en mycroft.conf.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX compacto de unos 0,1 GB, puede cargarse en segundo plano y sintetizar mensajes cortos con baja latencia en CPU.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz masculina en ingles para demos de chatbots pueden usar la API de phoonnx sin entrenar ni alojar infraestructura pesada.
- Audiolibros y contenido accesible de frases cortas: la voz medium es adecuada para lectura de parrafos y textos normativos, aunque no para narracion larga de alta fidelidad.
- Pruebas automatizadas de pipelines de audio: el modelo sirve para generar clips de referencia en tests de integracion de sistemas TTS, gracias a su tamano reducido y a la licencia MIT.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js se puede sintetizar voz en el cliente con entrada espeak o unicode, evitando llamadas a servicios externos.
- Sistemas de megafonia o avisos en ingles en entornos controlados: la voz masculina medium es suficiente para anuncios breves y repetitivos donde prima la inteligibilidad sobre la naturalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 0,1 GB, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se documentan; el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque no es necesario.
- Opciones de despliegue: phoonnx en Python, plugin ovos-tts-plugin-phoonnx para OVOS y phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Hablantes | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-hfc_male-medium (este) | VITS | en-US | 1 | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| Otras voces Piper en/en_US | VITS | en-US | 1 por voz | MIT (segun upstream) | ONNX | rhasspy/piper-voices |
| Modelos TTS comerciales en la nube | propietaria | multiples | multiples | comercial | API | servicios gestionados |

La comparativa se limita a la familia Piper y a servicios comerciales, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (en-US) y un solo hablante; no admite cambio de voz ni multilingue.
- La calidad es media: no es adecuada para narracion de alta fidelidad ni para clonacion de voz.
- Depende de espeak-ng para generar fonemas; si se usa espyak, algunas palabras pueden pronunciarse mal por diferencias en los fonemas.
- No se documentan sesgos especificos, pero al ser una voz sintetica entrenada con datos de Rhasspy puede heredar sesgos de pronunciacion y prosodia del corpus original.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero puede producir pronunciaciones erroneas en palabras fuera del vocabulario o siglas no normalizadas.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar la cadena de licencias de Piper y de los datos de entrenamiento originales antes de un despliegue en produccion.
- No hay datos publicados de benchmarks, latencia ni throughput; el rendimiento debe medirse en el hardware objetivo.
- La fecha de creacion del repositorio (2026-11-14) es posterior a la fecha actual de referencia, lo que sugiere un posible error en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-hfc_male-medium
- Modelo upstream (Piper): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/hfc_male/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
