# Phoonnx/vits-hf_community_superkeka_piper-tts-luka

## Resumen

vits-ru_ru-luka-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario superkeka y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo sintetiza voz en ruso (variante ru-RU) a partir de texto convertido a fonemas mediante espeak-ng, y forma parte de la coleccion de voces VITS que Phoonnx distribuye para su ecosistema, incluyendo integracion con OVOS (Open Voice OS).

El modelo procede del repositorio superkeka/piper-tts-luka, en la ruta ru/ru_RU/luka/medium, lo que indica que deriva del ecosistema Piper TTS y que la voz se entreno en variante "medium". Phoonnx lo redistribuye en formato ONNX con una interfaz de uso simplificada a traves de su clase TTSModelManager, y con un front-end de texto basado en la libreria scriptconv que normaliza el texto y lo convierte a fonemas IPA mediante espeak-ng.

Su relevancia es practica: ofrece una voz rusa lista para desplegar en aplicaciones de asistencia por voz, lectores de pantalla o agentes conversacionales dentro del ecosistema OVOS, con licencia Apache 2.0 y un tamano de repositorio de 0,1 GB, lo que lo hace ligero y apto para entornos con recursos limitados. No se dispone de informacion publica sobre el numero de parametros ni sobre el volumen de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Front-end de texto | scriptconv con EspeakPhonemizer (extra scriptconv[espeak]) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python), phoonnx.js (navegador) |
| Integracion | plugin ovos-tts-plugin-phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y de matching temporal. Este diseno permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, con una calidad natural y una latencia baja en comparacion con pipelines en cascada.

El modelo deriva de la voz luka del proyecto superkeka/piper-tts-luka, en su variante medium para ru-RU. No se dispone de informacion publica sobre el numero de horas de audio, la composicion del corpus, el numero de pasos de entrenamiento ni sobre si se aplicaron tecnicas de ajuste fino adicionales. La unica innovacion documentada por el empaquetador es la conversion a ONNX y la integracion de un front-end de fonemizacion basado en espeak-ng a traves de scriptconv, que normaliza el texto y lo transforma a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto plano, con salida en formato WAV mediante la API synthesize_wav de phoonnx.
- Conversion texto a fonemas IPA mediante espeak-ng, con soporte del puerto espyak como alternativa cuando no se instala espeak-ng.
- Ejecucion en Python a traves de phoonnx y en navegador mediante phoonnx.js, con demo en vivo disponible.
- Integracion con OVOS como plugin de TTS configurable mediante mycroft.conf.
- Inferencia sobre pesos ONNX, lo que permite despliegue en CPU y en entornos sin GPU.
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo de sintesis de voz.
- No se documentan capacidades multilingues mas alla del ruso.

## Casos de uso

- Asistentes de voz en ruso sobre OVOS: el modelo se integra como plugin ovos-tts-plugin-phoonnx y permite que un asistente domestico responda en ru-RU con una voz neural ligera, sin necesidad de GPU.
- Lectores de pantalla y accesibilidad: al ser un modelo ONNX de 0,1 GB, puede ejecutarse en equipos modestos para leer en voz alta contenido textual en ruso, con latencia baja por frase.
- Sistemas de anuncios y avisos automatizados: integracion en pipelines que generan mensajes hablados (transporte, comercio, telefonia) donde se requiere una voz rusa consistente y despliegue sencillo en contenedores.
- Prototipado de interfaces conversacionales: el uso via phoonnx en Python permite incorporar sintesis rusa en cuadernos y scripts de investigacion sin depender de servicios en la nube.
- Aplicaciones web con sintesis en el cliente: mediante phoonnx.js, la voz puede ejecutarse en el navegador con entrada espeak o unicode, adecuada para demos y herramientas educativas.
- Generacion de audiolibros o contenido formativo en ruso a partir de texto: la salida WAV por frase facilita el troceado y la concatenacion en pipelines de produccion de audio.
- Pruebas de calidad y evaluacion de TTS: util como voz de referencia en comparativas de sintesis en ruso dentro de entornos de investigacion con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo ONNX de aproximadamente 0,1 GB de repositorio, la huella de memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Compatibilidad con GPU consumer: si, por el tamano reducido del modelo; tambien es viable la inferencia en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-ru_ru-luka-espeak (este modelo) | VITS | ru-RU | no aplica | Apache 2.0 | ONNX | Hugging Face, phoonnx, OVOS |
| superkeka/piper-tts-luka (upstream) | VITS (Piper) | ru-RU | no aplica | Apache 2.0 | pesos Piper | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | no aplica | segun modelo | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso (ru-RU); no se documentan otros idiomas.
- La calidad de pronunciacion depende de espeak-ng: si se usa el puerto espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Es un modelo exclusivamente de sintesis de voz: no realiza comprension de texto, razonamiento ni generacion de lenguaje.
- No se dispone de informacion sobre sesgos acusticos, voces de referencia ni diversidad de hablantes del corpus de entrenamiento.
- Riesgo de artefactos o prosodia incorrecta en textos con numeros, abreviaturas o dominios especializados, ya que la normalizacion depende de scriptconv y espeak.
- No se documentan restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 declarada por el upstream; conviene verificar la licencia en el repositorio original de superkeka antes de un despliegue en produccion.
- El modelo se distribuye como empaquetado de terceros (Phoonnx); la responsabilidad sobre el entrenamiento y los datos originales recae en el autor upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_superkeka_piper-tts-luka
- Upstream (superkeka/piper-tts-luka): https://huggingface.co/superkeka/piper-tts-luka/tree/main/ru/ru_RU/luka/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
