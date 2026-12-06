# Phoonnx/vits-ur-mahwizzzz

## Resumen

vits-ur-mahwizzzz es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario mahwizzzz y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en urdu (`ur`) a audio inteligible, tomando como entrada caracteres (graphemes) del texto y produciendo formas de onda directamente, sin necesidad de un vocoder separado.

El empaquetado de Phoonnx anade una capa de compatibilidad con su ecosistema: el modelo se distribuye en formato ONNX dentro de un repositorio de solo 0,1 GB, lo que lo hace extremadamente ligero y apto para despliegues en entornos con recursos limitados. Se integra con la libreria `phoonnx` y con el plugin `ovos-tts-plugin-phoonnx` de OVOS, el asistente de voz open source.

Su relevancia actual radica en la escasez de modelos TTS open source para urdu y en su licencia MIT, que permite uso comercial sin restricciones. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, tamano de parametros ni resultados de evaluacion, por lo que debe considerarse un modelo de nicho con documentacion minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | urdu (`ur`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas GAN, junto con alineamiento monotonico aprendido (MAS). El resultado es un modelo que genera audio directamente desde texto sin vocoder externo, con inferencia rapida y calidad razonable en corpus limitados.

En el caso de este modelo, la model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el tamano del modelo ni si se aplicaron tecnicas de RLHF o ajuste fino. El front-end de texto utiliza `GraphemePhonemizer` de la libreria `scriptconv`, es decir, el modelo opera directamente sobre grafemas del urdu sin conversion fonetica explicita, lo que simplifica el pipeline pero puede limitar la precision en palabras con ortografia irregular.

## Capacidades

- Sintesis de voz a partir de texto en urdu, con entrada por caracteres (graphemes).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre runtime ONNX, lo que permite inferencia en CPU sin GPU.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multimodales.
- Cobertura linguistica limitada exclusivamente al urdu.

## Casos de uso

- Lectura de contenido en urdu: el modelo puede narrar articulos, noticias o documentacion en urdu para aplicaciones de accesibilidad, aprovechando su ligereza para ejecutarse en servidores modestos.
- Asistentes de voz en OVOS: al integrarse mediante `ovos-tts-plugin-phoonnx`, permite dotar de voz en urdu a un asistente domestico open source configurando la voz en `mycroft.conf`.
- Sistemas de anuncios publicos automatizados: sintesis de mensajes cortos en urdu para estaciones, aeropuertos o comercios, con generacion bajo demanda y latencia baja al ser un modelo ONNX pequeno.
- Aplicaciones educativas de aprendizaje de urdu: reproduccion de vocabulario y frases para estudiantes, generando audio al instante desde texto sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: al tener licencia MIT y un repositorio de 0,1 GB, es adecuado para pruebas rapidas de TTS en urdu dentro de pipelines de desarrollo.
- Generacion de audiolibros o podcasts en urdu: sintesis por lotes de textos largos divididos en frases, con la salvedad de que la calidad y naturalidad no estan documentadas.
- Integracion en sistemas de respuesta vocal interactiva (IVR) para mercados de habla urdu, donde las alternativas comerciales tienen coste por caracter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU dedicada, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; por el tamano del repositorio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente si se usa aceleracion.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque el dato no esta confirmado.
- Opciones de despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-ur-mahwizzzz (este) | VITS | urdu | MIT | ONNX | grafemas | Hugging Face, 88 descargas |
| mahwizzzz/vits-ur (upstream) | VITS | urdu | MIT | no disponible | no disponible | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | segun modelo | ONNX | grafemas/fonemas | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a aspectos de licencia, formato e idioma.

## Limitaciones y advertencias

- Documentacion muy escasa: no se publican parametros, datos de entrenamiento ni evaluaciones, lo que dificulta valorar su calidad real.
- Riesgo de pronunciacion incorrecta al usar un front-end basado en grafemas, sin conversion fonetica, especialmente en palabras con ortografia ambigua del urdu.
- Cobertura limitada a un unico idioma (urdu); no soporta otros idiomas ni code-switching.
- No hay informacion sobre sesgos del corpus de entrenamiento ni sobre voces o acentos representados.
- La licencia MIT permite uso comercial, pero el autor original del modelo upstream es un usuario individual y no se detallan garantias ni mantenimiento.
- Al ser un empaquetado de terceros, la calidad final depende del modelo upstream `mahwizzzz/vits-ur`, cuyas condiciones no se verifican en esta ficha.
- No apto para tareas fuera de TTS: no genera texto, no razona, no procesa imagenes ni audio de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ur-mahwizzzz
- Modelo upstream: https://huggingface.co/mahwizzzz/vits-ur
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
