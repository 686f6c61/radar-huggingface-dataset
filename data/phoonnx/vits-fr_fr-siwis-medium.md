# Phoonnx/vits-fr_FR-siwis-medium

## Resumen

vits-fr_FR-siwis-medium es un modelo de sintesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo original procede de Rhasspy, concretamente de la voz `fr_FR/siwis/medium` del repositorio piper-voices, y ha sido reconvertido al formato ONNX para su ejecucion en Python, en OVOS y en el navegador mediante phoonnx.js. La voz sintetiza habla en frances de Francia (fr-FR) a partir de texto.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar en formato ONNX y tener un tamano de repositorio de aproximadamente 0,1 GB, puede ejecutarse en CPU sin necesidad de GPU, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domoticos y aplicaciones de escritorio. La entrada de texto se convierte en fonemas mediante espeak-ng (o su port espyak) y el front-end de normalizacion de scriptconv.

Es relevante ahora porque forma parte del ecosistema phoonnx, una libreria de TTS basada en ONNX que busca ofrecer voces Piper en multiples plataformas. Conviene senalar que el propio autor indica que este repositorio ha sido reemplazado por una version retrainada sobre los modelos base de Piper 1.5 (`Phoonnx/vits-fr_fr-siwis-medium-espeak-v2`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa a partir de fonemas sin necesidad de un vocoder separado en la inferencia, lo que reduce la latencia y simplifica el despliegue.

Los datos concretos de entrenamiento (numero de horas de audio, composicion del dataset, uso de RLHF o fine-tuning) no estan disponibles en la informacion proporcionada. La model card indica que la voz fue reentrenada por el upstream sobre los modelos base de Piper 1.5, y que esa version retrainada es la que reemplaza a este repositorio. La innovacion principal del empaquetado es la conversion a ONNX y la integracion con el front-end de scriptconv, que normaliza el texto y lo convierte a fonemas espeak antes de la sintesis.

## Capacidades

- Sintesis de voz a partir de texto en frances de Francia (fr-FR).
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas espeak (IPA), con normalizacion de texto delegada a scriptconv.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- Ejecucion en CPU sin GPU, gracias al formato ONNX y al reducido tamano del modelo.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es un modelo exclusivamente de sintesis de voz.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS para responder oralmente en frances con baja latencia, al ejecutarse en CPU y no requerir GPU.
- Domotica y dispositivos embebidos: su tamano de ~0,1 GB y su formato ONNX permiten desplegarlo en Raspberry Pi u otros dispositivos de recursos limitados para anuncios de voz.
- Lectura de textos en frances: sintesis de articulos, notificaciones o contenido accesible para usuarios con discapacidad visual, usando la API de phoonnx en Python.
- Aplicaciones web de TTS: mediante phoonnx.js, se puede ofrecer sintesis de voz en el navegador sin enviar texto a servidores externos, preservando la privacidad.
- Prototipado de interfaces conversacionales: util para probar flujos de dialogo en frances antes de invertir en voces comerciales, gracias a su licencia MIT.
- Generacion de audio para contenido multimedia: narracion de videos o audiolibros en frances con un modelo ligero y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecucion en CPU mediante ONNX.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime para acelerar la inferencia.
- Cabe en GPU consumer: si, aunque su uso previsto es en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js (navegador), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Dependencias: espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]` con el port espyak).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phoonnx/vits-fr_FR-siwis-medium | VITS | fr-FR | MIT | ONNX | Version empaquetada; reemplazada por v2 |
| Phoonnx/vits-fr_fr-siwis-medium-espeak-v2 | VITS | fr-FR | MIT (upstream) | ONNX | Version retrainada sobre Piper 1.5; sustituye a este repositorio |
| rhasspy/piper-voices (fr_FR/siwis/medium) | VITS | fr-FR | MIT | Piper/ONNX | Fuente upstream original de la voz |

## Limitaciones y advertencias

- Repositorio obsoleto: el autor indica que la version v2 (`Phoonnx/vits-fr_fr-siwis-medium-espeak-v2`) reemplaza a este modelo; se recomienda usar la v2 en nuevos desarrollos.
- Solo soporta frances de Francia (fr-FR); no es multilingue.
- Dependencia de espeak-ng: sin el instalado, la calidad puede degradarse; el port espyak puede pronunciar mal algunas palabras por diferencias en los fonemas.
- Riesgo de errores de pronunciacion en palabras extranjeras, siglas o nombres propios, al depender de la fonemizacion espeak.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- No se dispone de datos sobre sesgos, calidad subjetiva (MOS) ni evaluaciones objetivas de rendimiento.
- Licencia MIT permisiva, incluido uso comercial, segun la declaracion del upstream; conviene verificar la licencia de la voz original en rhasspy/piper-voices.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fr_FR-siwis-medium
- Version retrainada (v2): https://huggingface.co/Phoonnx/vits-fr_fr-siwis-medium-espeak-v2
- Upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/siwis/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
