# Phoonnx/vits-es_es-m_ailabs-low-espeak

## Resumen

vits-es_es-m_ailabs-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en castellano de Espana (es-ES) en audio, tomando como entrada fonemas espeak en alfabeto IPA en lugar de texto plano, lo que lo hace dependiente de una etapa previa de fonemizacion.

El modelo forma parte de la coleccion de voces VITS que Phoonnx distribuye para su ecosistema, que incluye la libreria Python phoonnx, el plugin ovos-tts-plugin-phoonnx para asistentes de voz OVOS y la version JavaScript phoonnx.js para ejecucion en navegador. Su orientacion es la sintesis ligera y local: el repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato ONNX, lo que facilita el despliegue en entornos con recursos limitados.

La relevancia de este modelo radica en su caracter abierto (licencia CC-BY-SA-4.0) y en su integracion con un stack de codigo abierto para asistentes de voz, lo que permite incorporar sintesis en castellano en aplicaciones de domotica, accesibilidad o agentes conversacionales sin depender de servicios en la nube. La etiqueta "low" del nombre sugiere una variante de calidad o tamano reducido dentro del catalogo de voces de Mycroft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya empaquetados) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial, entrenada con perdidas de reconstruccion, adversariales y de alineamiento monotono. Esta disenada para generar audio de forma directa a partir de fonemas sin necesidad de un modelo acustico y un vocoder separados. El modelo concreto deriva de la voz es_ES/m-ailabs_low del repositorio mimic3-voices de Mycroft AI.

La entrada del modelo son fonemas espeak en alfabeto IPA, generados por la herramienta espeak-ng o por el port espyak incluido en el extra `phoonnx[espeak]`. La card advierte que algunos fonemas de espyak difieren de los de espeak-ng y que, en ese caso, la voz puede pronunciar mal algunas palabras. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO, dado que es un modelo TTS y no un modelo de lenguaje.

## Capacidades

- Sintesis de voz a partir de texto en castellano de Espana (es-ES).
- Entrada basada en fonemas espeak en alfabeto IPA, no en texto plano directo.
- Normalizacion y conversion de texto delegadas a la libreria scriptconv, que incluye el fonemizador `EspeakPhonemizer`.
- Generacion de audio WAV mediante la API `voice.synthesize_wav(text, wav_file)`.
- Integracion como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con entrada espeak o unicode.
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking, al ser un modelo exclusivamente de sintesis.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` como modulo TTS y permite que un asistente domestico responda en castellano sin enviar texto a servicios externos.
- Domotica y dispositivos embebidos: al ocupar 0,1 GB y ejecutarse sobre ONNX, es viable en Raspberry Pi u otros equipos de bajos recursos para anuncios de estado y alertas.
- Accesibilidad: lectura en voz alta de contenido textual en castellano para aplicaciones de lectores de pantalla o interfaces para personas con discapacidad visual.
- Sintesis en navegador: mediante phoonnx.js se puede generar voz en el cliente sin backend, util para demos, tutoriales o aplicaciones web con privacidad de datos.
- Generacion de audiolibros y podcasts automatizados: integrado en un pipeline que normalice texto con scriptconv y fonemice con espeak-ng antes de sintetizar.
- Prototipado de agentes conversacionales: combinado con un LLM que genere respuestas, este modelo aporta la capa de voz en castellano para pruebas de concepto de bajo coste.
- Sistemas de megafonia o avisos automatizados en entornos controlados, donde la licencia CC-BY-SA-4.0 sea compatible con la distribucion del producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente cabe en memoria de CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna es suficiente e incluso innecesaria.
- Cabe en GPU consumer: si, aunque el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS) y phoonnx.js (navegador). Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-es_es-m_ailabs-low-espeak | VITS | es-ES | ONNX | CC-BY-SA-4.0 | Hugging Face, phoonnx, OVOS |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | ONNX | variable | Hugging Face |
| Voces de mimic3-voices (Mycroft AI) | VITS | varios | varios | variable | GitHub |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de espeak-ng: sin esta herramienta instalada, la fonemizacion puede diferir y producir pronunciaciones incorrectas de algunas palabras.
- Entrada restringida a fonemas espeak en IPA; no acepta texto plano directamente sin la etapa de normalizacion y fonemizacion de scriptconv.
- Ambito limitado al castellano de Espana (es-ES); no cubre otras variantes del espanol ni otros idiomas.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Riesgo de alucinacion acustica o pronunciacion erronea en palabras fuera del vocabulario de entrenamiento, siglas o nombres propios.
- No se dispone de informacion sobre sesgos de voz (genero, edad, acento) ni sobre la composicion del dataset de entrenamiento.
- La etiqueta "low" indica una variante de menor calidad o tamano; no se detalla su impacto en la naturalidad del audio.
- Modelo de fecha futura en los metadatos (creado en 2026 segun la informacion proporcionada), lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-m_ailabs-low-espeak
- Repositorio upstream (MycroftAI/mimic3-voices, voz es_ES/m-ailabs_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/es_ES/m-ailabs_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
