# Phoonnx/vits-hf_community_BricksDisplay_vits-cmn

## Resumen

`Phoonnx/vits-hf_community_BricksDisplay_vits-cmn` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por BricksDisplay y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo convierte texto en chino mandarin (`zh-CN`) a audio, aceptando como entrada caracteres del texto o pinyin, y esta pensado para integrarse en pipelines de TTS ligeros que funcionan sobre ONNX Runtime.

El empaquetado de Phoonnx no modifica los pesos del modelo original: toma los ficheros ONNX publicados por BricksDisplay en `BricksDisplay/vits-cmn/onnx` y los envuelve con la interfaz de `TTSModelManager` de phoonnx, que se encarga de la gestion de voces, la normalizacion de texto via `scriptconv` y la sintesis a WAV. Esto lo hace directamente utilizable tanto en Python como dentro del ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

Su relevancia es practica: ofrece un TTS chino de pesos ligeros (repo de 0,1 GB) con licencia Apache 2.0, desplegable en CPU sin necesidad de GPU, y con una integracion directa en asistentes de voz open source. No es un modelo de proposito general ni compite en calidad con sistemas neuronales de gran escala, sino que cubre el nicho de sintesis embebida y de baja latencia para mandarin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | chino mandarin (`zh-CN`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por alineamientos monotonos (MAS, monotonic alignment search), un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas GAN junto con perdidas de reconstruccion espectral. El resultado es un modelo que genera waveform directamente a partir de texto sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

En este caso concreto no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el corpus de habla utilizado ni si se aplicaron tecnicas de RLHF o ajuste fino posterior. La model card de Phoonnx solo documenta el origen (los ficheros ONNX de `BricksDisplay/vits-cmn`) y el front-end de texto: `GraphemePhonemizer` de `scriptconv`, que normaliza el texto y lo convierte en la representacion de entrada del modelo (caracteres o pinyin). No hay innovaciones tecnicas adicionales declaradas mas alla del empaquetado para ONNX Runtime.

## Capacidades

- Sintesis de voz a partir de texto en chino mandarin (`zh-CN`), con salida en formato WAV.
- Acepta entrada en caracteres del texto o en pinyin, segun el front-end de `scriptconv`.
- Normalizacion de texto integrada mediante `scriptconv` (conversion de script y fonemizacion basada en graphemas).
- Inferencia sobre ONNX Runtime, lo que permite ejecucion en CPU.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidades multilingues limitadas al mandarin; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en mandarin dentro de un asistente domestico open source, sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en chino: integrado en un sistema de monitorizacion, convierte mensajes de texto en audio para avisos por altavoz en entornos donde el operador prefiere no leer pantalla.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido web o de documentos en mandarin a WAV para su reproduccion en lectores de pantalla o dispositivos de audio.
- Generacion de audiolibros o podcasts de bajo coste: al ser un modelo ligero (repo de 0,1 GB) y ejecutable en CPU, permite procesar lotes de texto en servidores sin GPU, aunque la calidad sera inferior a la de modelos neuronales grandes.
- Prototipado de interfaces conversacionales en mandarin: util para desarrolladores que necesitan un TTS funcional rapidamente en un prototipo, con instalacion via `pip install --pre phoonnx` y sin configuracion de infraestructura GPU.
- Pruebas automatizadas de pipelines de voz: sirve como voice de referencia en tests de integracion de OVOS o de sistemas de dialogo, ya que su salida WAV es determinista y facil de comparar.
- Sistemas embebidos y edge computing: al ejecutarse sobre ONNX Runtime en CPU, encaja en dispositivos con recursos limitados donde no es viable desplegar un TTS basado en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; al ser un modelo ONNX de pesos ligeros (repo de 0,1 GB), la huella en memoria es reducida, aunque no se dispone de cifras exactas de RAM.
- GPU recomendadas: no se especifican; el modelo esta disenado para ONNX Runtime y puede ejecutarse en CPU. Cualquier GPU compatible con ONNX Runtime (por ejemplo, series RTX o A100/H100) podria acelerar la inferencia, pero no hay datos publicados.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con soporte ONNX Runtime, dado el tamano reducido del repo; no se confirma con cifras.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_BricksDisplay_vits-cmn | VITS | zh-CN | no aplica | Apache 2.0 | ONNX | Hugging Face, via phoonnx |
| BricksDisplay/vits-cmn (upstream) | VITS | zh-CN | no aplica | Apache 2.0 (declarada en upstream) | ONNX | Hugging Face |
| Otros modelos VITS empaquetados en la coleccion Phoonnx | VITS | variable | no aplica | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino mandarin (`zh-CN`); no se declaran otros idiomas ni variantes dialectales.
- Es un modelo TTS: no realiza generacion de texto, razonamiento, codigo ni tool calling.
- No hay informacion sobre sesgos del corpus de entrenamiento ni sobre el hablante o hablantes utilizados, por lo que se desconoce el sesgo de voz (genero, edad, acento).
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o prosodia anomala en textos fuera del dominio de entrenamiento; no se documentan evaluaciones de calidad (MOS) ni de inteligibilidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (`BricksDisplay/vits-cmn`) y de los datos de entrenamiento originales, no documentados en esta ficha.
- El paquete `phoonnx` se instala con `pip install --pre`, lo que indica que la libreria esta en estado de preproduccion; la estabilidad de la API no esta garantizada.
- El modelo depende de `scriptconv` para la normalizacion de texto; cambios en esa libreria pueden alterar la salida.
- No se han publicado benchmarks ni metricas de latencia, por lo que no es posible garantizar un rendimiento concreto en produccion.
- Fecha de creacion del repo en Hugging Face: 2026-11-14, con actualizacion el 2026-11-16; el proyecto es muy reciente y con pocas descargas (92) y ningun "like", lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_BricksDisplay_vits-cmn
- Modelo upstream (BricksDisplay/vits-cmn, carpeta onnx): https://huggingface.co/BricksDisplay/vits-cmn/tree/main/onnx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
