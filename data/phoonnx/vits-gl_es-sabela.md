# Phoonnx/vits-gl_es-sabela

## Resumen

vits-gl_es-sabela es un modelo de sintesis de voz (text-to-speech) en gallego, empaquetado en formato ONNX por Phoonnx a partir del modelo original HiTZ/TTS-gl_sabela desarrollado por el HiTZ Center. Emplea la arquitectura VITS, un sistema de sintesis neuronal de extremo a extremo que combina un codificador de texto, un predictor de duraciones, un normalizing flow y un decodificador generativo (HiFi-GAN) para producir audio de forma directa a partir de fonemas, sin necesidad de un vocoder externo. El modelo cubre la variante linguistica `gl-ES` y su entrada de texto se procesa mediante el fonemizador Cotovia, integrado en la libreria scriptconv.

La relevancia de este modelo reside en su empaquetado para produccion: Phoonnx lo distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que permite inferencia ligera en CPU o GPU sin depender del framework de entrenamiento original. Se integra con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, lo que facilita su uso en asistentes de voz y sistemas embebidos. Al estar bajo licencia Apache 2.0, es apto para uso comercial sin restricciones adicionales mas alla de la atribucion.

La informacion publica disponible es limitada: no se detallan el numero de parametros, la composicion del dataset de entrenamiento ni resultados de benchmarks. La ficha refleja esta escasez de datos de forma explicita en cada seccion afectada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis TTS end-to-end con normalizing flow y decoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz condicional variational autoencoder con normalizing flows y un discriminador adversarial. El modelo aprende a mapear secuencias de fonemas a formas de onda mediante un entrenamiento adversarial con multiples discriminadores, lo que produce audio de alta fidelidad sin necesidad de un vocoder separado. La entrada del modelo son fonemas Cotovia (alfabeto Cotovia), generados por el fonemizador `CotoviaPhonemizer` de `scriptconv_copyleft.phonemizers.gl`, que el usuario instala con el extra `scriptconv[gl]`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en TTS de forma convencional). El modelo upstream es HiTZ/TTS-gl_sabela, del HiTZ Center, y el empaquetado lo realiza Phoonnx para su libreria homonima. No se documentan innovaciones tecnicas adicionales mas alla del propio pipeline VITS.

## Capacidades

- Sintesis de voz en gallego (gl-ES) a partir de texto plano.
- Entrada basada en fonemas Cotovia, lo que exige el uso del fonemizador Cotovia para convertir texto a la representacion interna.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en ONNX, compatible con entornos Python ligeros y despliegue en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues mas alla del gallego.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS mediante `ovos-tts-plugin-phoonnx` para dotar de voz a asistentes domesticos o de escritorio en gallego, con una huella de almacenamiento de unos 0,1 GB y ejecucion en CPU.
- Lectura de contenido web o documentos: sintesis de articulos, noticias o textos largos en gallego para aplicaciones de accesibilidad visual o consumo en audio, dividiendo el texto en frases y llamando a `synthesize_wav` por cada una.
- Sistemas de navegacion o avisos por voz: generacion de locuciones dinamicas en gallego para transporte publico, senaletica interactiva o aplicaciones de movilidad, donde el modelo ligero en ONNX se ejecuta en dispositivos de bajos recursos.
- Audiolibros y podcasts automatizados: produccion de audio narrado en gallego a partir de texto, con la ventaja de que el pipeline VITS genera audio de forma determinista y sin necesidad de vocoder externo.
- Videojuegos y experiencias interactivas: sintesis de dialogos de personajes no jugadores en gallego, con latencia baja al ejecutarse en ONNX y sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales: evaluacion rapida de flujos de voz en gallego en entornos de investigacion, gracias a la instalacion sencilla via `pip install --pre phoonnx "scriptconv[gl]"` y a la API de alto nivel de `TTSModelManager`.
- Localizacion de contenido multimedia: doblaje o voice-over de material formativo en gallego, usando el modelo como motor TTS dentro de un pipeline de postproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, se estima un consumo de memoria en el rango de cientos de MB, aunque el autor no lo documenta.
- GPU recomendadas: no disponible; al ser un modelo VITS ligero en ONNX, puede ejecutarse en CPU y en GPUs consumer de gama baja, pero no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no hay confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y cualquier runtime compatible con ONNX (ONNX Runtime). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-gl_es-sabela (este modelo) | no disponible | no aplica | gl-ES | Apache 2.0 | ONNX | Hugging Face (Phoonnx) |
| HiTZ/TTS-gl_sabela (upstream) | no disponible | no aplica | gl-ES | Apache 2.0 | no disponible | Hugging Face (HiTZ) |
| Otros modelos VITS de la coleccion Phoonnx | no disponible | no aplica | varios | variable | ONNX | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre una voz concreta (Sabela), la variabilidad de hablantes y estilos es limitada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir pronunciaciones incorrectas ante texto fuera de dominio, neologismos o abreviaturas no normalizadas por el fonemizador Cotovia.
- Limitaciones de contexto o idioma: el modelo solo soporta gallego (gl-ES); no se documentan otras lenguas ni variantes dialectales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, el empaquetado depende de `scriptconv_copyleft.phonemizers.gl`, cuyo nombre sugiere componentes con licencia copyleft, lo que conviene verificar antes de un despliegue comercial.
- Dependencia del front-end: el rendimiento depende de la calidad del fonemizador Cotovia; textos mal normalizados o con caracteres especiales pueden degradar la sintesis.
- Caveat para produccion: el modelo se distribuye con la etiqueta `--pre` en phoonnx, lo que indica que la libreria y el empaquetado pueden estar en fase de desarrollo; conviene fijar versiones en entornos productivos.
- No se documentan pruebas de robustez, evaluaciones MOS ni comparativas objetivas de calidad de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-gl_es-sabela
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_sabela
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
