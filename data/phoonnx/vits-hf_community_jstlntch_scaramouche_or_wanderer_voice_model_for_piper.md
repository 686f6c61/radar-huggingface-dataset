# Phoonnx/vits-hf_community_jstlntch_Scaramouche_or_Wanderer_voice_model_for_piper

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario jstlntchh y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo reproduce la voz del personaje Scaramouche o Wanderer, y esta pensado para integrarse en asistentes de voz y aplicaciones de sintesis en ingles.

El modelo original estaba orientado a Piper (el motor de TTS ligero de Rhasspy), y esta version lo adapta al ecosistema phoonnx, que lo ejecuta mediante ONNX Runtime tanto en Python como en el asistente OVOS. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto apto para despliegue en entornos con recursos limitados.

La relevancia de esta ficha es acotada: se trata de una voz concreta de un personaje, con licencia no comercial, sin benchmarks publicados y con soporte unicamente para ingles. Es util para quien busque una voz especifica para un proyecto personal o de investigacion, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y de enfrentamiento. Genera audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que explica su tamano reducido y su baja latencia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, el hablante de referencia ni si se aplicaron tecnicas de ajuste fino o de condicionamiento por hablante. La model card solo indica que la entrada de texto son fonemas espeak en alfabeto IPA, procesados por el fonemizador `EspeakPhonemizer` de la libreria scriptconv. No se documentan innovaciones tecnicas adicionales mas alla del empaquetado para ONNX.

## Capacidades

- Sintesis de voz a partir de texto en ingles, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak).
- Reproduccion de una voz concreta de personaje (Scaramouche o Wanderer).
- Integracion con el gestor de voces de phoonnx (`TTSModelManager`).
- Uso como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion en navegador mediante phoonnx.js.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Do-blaje de personajes en proyectos de fan: el modelo genera locuciones en ingles con la voz del personaje para mods, animaciones o videos no comerciales, aprovechando su licencia CC BY-NC-SA.
- Asistente de voz personal en OVOS: se configura como modulo TTS en `mycroft.conf` y permite que el asistente responda con una voz distintiva, con baja carga de CPU al ser un modelo ONNX compacto.
- Prototipado de interfaces conversacionales: sirve para validar flujos de voz en aplicaciones de escritorio antes de invertir en voces comerciales, dado su tamano de 0,1 GB.
- Demos web interactivas: mediante phoonnx.js se puede ejecutar en el navegador para demostraciones de sintesis sin backend.
- Generacion de audiolibros o podcast de fan de caracter no comercial: la voz del personaje permite narrar contenido creativo, siempre respetando la clausula no comercial.
- Investigacion en TTS: util como caso de estudio de empaquetado ONNX de modelos VITS y de integracion con fonemizadores espeak.
- Pruebas de integracion en pipelines de audio: al aceptar texto por frase y devolver WAV, encaja en scripts de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,1 GB) se espera un consumo muy bajo, inferior a 1 GB en inferencia.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU de portatil.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere espeak-ng instalado en el sistema, o la extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Scaramouche, phoonnx) | VITS | en | cc-by-nc-sa-4.0 | ONNX | Voz de personaje, empaquetado para phoonnx |
| jstlntch/Scaramouche_or_Wanderer_voice_model_for_piper | VITS | en | cc-by-nc-sa-4.0 | Piper | Modelo upstream para Piper |
| Otras voces de la coleccion VITS de Phoonnx | VITS | variable | variable | ONNX | Mismo pipeline de empaquetado |

No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, requiere atribucion y compartir bajo la misma licencia.
- Solo soporta ingles; no hay soporte multilingue.
- Depende de espeak-ng; con el port espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Al ser una voz de personaje, puede plantear cuestiones de derechos de imagen o de voz si se usa fuera de contextos de fan.
- Riesgo de prosodia limitada y artefactos en frases largas o textos fuera del dominio de entrenamiento.
- No hay informacion sobre sesgos del hablante ni sobre la calidad del dataset original.
- Sin benchmarks publicados: la calidad debe evaluarse manualmente antes de usarla en produccion.
- El modelo no es adecuado para tareas de razonamiento, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_jstlntch_Scaramouche_or_Wanderer_voice_model_for_piper
- Modelo upstream: https://huggingface.co/jstlntch/Scaramouche_or_Wanderer_voice_model_for_piper
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
