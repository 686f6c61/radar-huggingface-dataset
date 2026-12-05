# Phoonnx/vits-en_us-andrew_huberman

## Resumen

vits-en_us-andrew_huberman es un modelo de sintesis de voz (text-to-speech) de la arquitectura VITS, empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo original fue entrenado por el usuario samarthshrivas como un fine-tuning de Piper sobre un corpus de audio de Andrew Huberman, y esta version lo redistribuye listo para inferencia en Python y en el ecosistema OVOS. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos TTS ligeros aptos para ejecucion en CPU.

El modelo resuelve el problema de la sintesis de voz en ingles estadounidense (en-US) a partir de texto, convirtiendo primero el texto en fonemas mediante espeak-ng (alfabeto IPA) y generando despues la forma de onda con la red VITS. Esta pensado para integrarse en asistentes de voz, sistemas de lectura en voz alta y aplicaciones de domotica o agentes conversacionales que necesiten una voz concreta y clonada estilisticamente a partir de un hablante de referencia.

Su relevancia actual radica en que forma parte de la coleccion de voces VITS empaquetadas para phoonnx, una libreria ONNX que permite ejecutar estos modelos sin depender de PyTorch en produccion, con despliegue tanto en servidor como en navegador mediante phoonnx.js. La licencia MIT facilita su uso comercial, aunque el origen de los datos de entrenamiento (voz de una persona real) plantea consideraciones que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multi-periodo entrenado con perdida adversarial. El modelo recibe fonemas en alfabeto IPA generados por espeak-ng y produce directamente la forma de onda, sin necesidad de un vocoder separado. Esta version concreta es un fine-tuning de Piper (la implementacion ligera de VITS orientada a dispositivos de borde) realizado por samarthshrivas sobre un corpus de audio de Andrew Huberman.

No se dispone de informacion sobre el numero de tokens o horas de audio empleadas en el entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste por preferencias (poco habituales en TTS). El modelo se distribuye como pesos ONNX ya exportados, por lo que no se requiere conversion adicional para su uso con phoonnx. La innovacion principal del empaquetado es la integracion con scriptconv para la normalizacion de texto y la fonemizacion, y la posibilidad de ejecucion en navegador mediante phoonnx.js.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion basada en espeak-ng con alfabeto IPA; requiere espeak-ng instalado o el extra `phoonnx[espeak]` (espyak).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador a traves de phoonnx.js (entrada espeak o unicode).
- Voz clonada estilisticamente a partir de un hablante de referencia (Andrew Huberman).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Lectura en voz alta de articulos y documentos: el modelo convierte texto en audio WAV de forma local y sin GPU, adecuado para pipelines de accesibilidad o podcasts automatizados donde se requiera una voz concreta en ingles.
- Asistentes de voz en OVOS: mediante el plugin `ovos-tts-plugin-phoonnx` se integra directamente en el asistente, permitiendo respuestas habladas en ingles con una voz personalizada y sin dependencia de servicios en la nube.
- Domotica y dispositivos de borde: al ser un modelo ligero (0,1 GB) y ejecutable en CPU via ONNX, puede desplegarse en Raspberry Pi o dispositivos similares para anuncios y notificaciones por voz.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz de referencia rapida para demos de chatbots o agentes pueden cargarla con phoonnx y sintetizar respuestas sin infraestructura pesada.
- Aplicaciones web con TTS en el navegador: gracias a phoonnx.js, se puede ofrecer sintesis de voz del lado del cliente sin enviar texto a un servidor, util para privacidad y latencia.
- Generacion de audiolibros o contenido narrado: para contenido en ingles donde se acepte una voz unica y se priorice el coste bajo frente a la variedad de locutores.
- Investigacion en clonacion de voz y TTS: sirve como punto de partida para fine-tunings adicionales sobre Piper/VITS y para comparar calidad de voces empaquetadas en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoria de despliegues; el modelo ONNX esta pensado para CPU. En GPU, el consumo seria minimo (por debajo de 1 GB) dado el tamano del repositorio (0,1 GB).
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para CPU, cualquier procesador moderno es valido.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS (`ovos-tts-plugin-phoonnx`). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto / entrada |
|---|---|---|---|---|---|
| vits-en_us-andrew_huberman | VITS (Piper fine-tune) | en-US | MIT | ONNX | Texto fonemizado con espeak-ng |
| Otras voces Piper comunitarias | VITS (Piper) | Multiples (segun voz) | MIT / otras | ONNX | Texto fonemizado con espeak-ng |
| Coqui TTS (modelos VITS) | VITS | Multiples | MPL 2.0 / otras | PyTorch | Texto con fonemizadores propios |
| Modelos TTS comerciales (p. ej. ElevenLabs) | No publica | Multiples | Propietaria | API | Texto |

La comparacion se limita a categorias generales porque no se dispone de datos de rendimiento publicados para este modelo concreto ni de una evaluacion objetiva frente a alternativas. La principal diferencia frente a otros modelos Piper es la voz especifica (Andrew Huberman) y el empaquetado para phoonnx.

## Limitaciones y advertencias

- La voz esta clonada a partir de una persona real (Andrew Huberman); el uso comercial o la redistribucion del timbre puede plantear problemas de derechos de imagen o de personalidad, independientemente de la licencia MIT del codigo y pesos.
- El modelo solo soporta en-US; no es multilingue y producira resultados deficientes con texto en otros idiomas.
- La fonemizacion depende de espeak-ng; con espyak (el port incluido en `phoonnx[espeak]`) algunos fonemas difieren y pueden provocar pronunciaciones incorrectas.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, ruidos o prosodia incorrecta en textos largos o con simbolos no normalizados.
- No se documentan sesgos especificos, pero al derivar de un unico hablante, la voz no representa diversidad de acentos ni generos.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling ni agentes; su unica funcion es TTS.
- La licencia MIT se aplica al empaquetado; la model card indica que el release upstream establece sus propios terminos, por lo que conviene revisar la procedencia original.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos y de calidad en dominios especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-andrew_huberman
- Modelo upstream (checkpoints): https://huggingface.co/samarthshrivas/piper-finetune-Andrew-Huberman/tree/main/lightning_logs/version_2/checkpoints
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
