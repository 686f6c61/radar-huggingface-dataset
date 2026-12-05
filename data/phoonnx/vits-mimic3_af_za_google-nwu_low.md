# Phoonnx/vits-mimic3_af_ZA_google-nwu_low

## Resumen

vits-mimic3_af_ZA_google-nwu_low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI dentro del proyecto Mimic 3 y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en afrikaans sudafricano (af-ZA) a audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que permite incorporar una voz en afrikaans a asistentes de voz open source (OVOS, Mycroft) sin depender de servicios en la nube.

Se distribuye en formato ONNX dentro de un repositorio de apenas 0,1 GB, lo que lo hace ligero y apto para despliegue en dispositivos con recursos limitados. La voz procede del catalogo de voces de Mimic 3 (variante "google-nwu_low") y esta publicada bajo licencia CC-BY-SA-4.0. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los datos exactos de entrenamiento en la documentacion proporcionada.

El modelo esta pensado para integrarse en pipelines de sintesis de voz mediante la libreria phoonnx, que gestiona la normalizacion del texto y la fonemizacion previa. No es un modelo de lenguaje generativo ni un sistema multimodal: su unica funcion es la conversion texto-a-habla en un unico idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo indica formato ONNX) |
| Idiomas soportados | afrikaans sudafricano (af-ZA) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variational, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado. En este caso, la entrada son fonemas espeak en alfabeto IPA, que phoonnx obtiene mediante la libreria scriptconv y el fonemizador de espeak-ng.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF/DPO (no aplicable a TTS) ni innovaciones tecnicas adicionales mas alla de las propias de VITS. El modelo original fue publicado por Mycroft AI en el repositorio mimic3-voices y Phoonnx lo ha reempaquetado para su libreria.

## Capacidades

- Sintesis de voz (text-to-speech) en afrikaans sudafricano (af-ZA).
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que requiere instalar espeak-ng o el extra `phoonnx[espeak]`.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js (soporta entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada: es exclusivamente TTS.
- Capacidad multilingue: no, unicamente af-ZA.

## Casos de uso

- Asistentes de voz open source: integrar la voz en OVOS o Mycroft mediante el plugin de phoonnx para que el asistente responda en afrikaans, aprovechando la configuracion declarativa en `mycroft.conf`.
- Lectura de contenido en afrikaans: convertir articulos, noticias o documentacion a audio para usuarios sudafricanos, usando la API de phoonnx para generar ficheros WAV por lotes.
- Accesibilidad: proporcionar lectura en voz alta de texto en afrikaans para personas con discapacidad visual, desplegando el modelo ONNX en local sin depender de la nube.
- Sistemas de anuncios automatizados: generar avisos hablados en afrikaans para transporte publico, comercios o aeropuertos, donde el modelo ligero (0,1 GB) puede ejecutarse en hardware modesto.
- Prototipado rapido de interfaces de voz: usar la voz como base para experimentar con pipelines TTS en Python gracias a la instalacion sencilla de phoonnx y espeak-ng.
- Aplicaciones web de TTS: emplear phoonnx.js para sintetizar voz en afrikaans directamente en el navegador, sin backend, mediante la demo de TigreGotico.
- Educacion de idiomas: generar pronunciaciones de referencia en afrikaans a partir de texto para materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo VITS de 0,1 GB en ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-mimic3_af_ZA_google-nwu_low | VITS | af-ZA | CC-BY-SA-4.0 | ONNX | Este modelo; empaquetado para phoonnx |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | segun voz | ONNX | Misma libreria, distintos idiomas |
| Voces de Mimic 3 (MycroftAI) | VITS | varios | segun voz | ONNX | Origen upstream del modelo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta afrikaans sudafricano (af-ZA); no es multilingue.
- La entrada debe ser texto en af-ZA fonemizado con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No es un modelo de lenguaje: no razona, no genera codigo ni mantiene conversaciones; solo sintetiza voz.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si puede producir pronunciaciones incorrectas ante texto mal normalizado o fuera de dominio.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir-al-igual; las obras derivadas deben distribuirse bajo la misma licencia.
- No se dispone de informacion sobre sesgos, calidad subjetiva (MOS) ni cobertura de vocabulario.
- Para produccion, conviene verificar la calidad de la fonemizacion con espeak-ng frente a espyak y validar el audio generado en el dominio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_af_ZA_google-nwu_low
- Upstream (MycroftAI mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/af_ZA/google-nwu_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
