# Phoonnx/vits-it_it-paola-espeak

## Resumen

vits-it_it-paola-espeak es un modelo de sintesis de voz (text-to-speech) de tipo VITS, empaquetado en formato ONNX para la libreria phoonnx por el usuario Phoonnx. La voz original, denominada paola, fue entrenada por paolapersico1 a partir del proyecto Piper-TTS-Italian y publicada en el subdirectorio `paola/medium` de su repositorio. Este paquete no es un entrenamiento nuevo, sino una conversion y empaquetado del modelo upstream para que pueda ejecutarse con la libreria phoonnx, que actua como runtime de inferencia TTS en Python y en el ecosistema OVOS.

El modelo resuelve la sintesis de voz en italiano (it-IT) a partir de texto, convirtiendo primero el texto a fonemas mediante espeak-ng (alfabeto IPA) y generando despues la onda de audio. Su relevancia es practica: permite anadir una voz italiana femenina a asistentes de voz, lectores de pantalla o sistemas de respuesta por voz que usen el stack de phoonnx/OVOS, con un peso de repositorio muy reducido (0,1 GB) y licencia CC0-1.0, lo que facilita su uso comercial sin restricciones.

Es importante senalar que el propio autor indica que este repositorio ha sido reemplazado por una version retrenada sobre los modelos base de Piper 1.5, publicada como Phoonnx/vits-it_it-paola-espeak-v2. Por tanto, este paquete debe considerarse una version heredada dentro de la coleccion VITS de Phoonnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto/fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria / runtime | phoonnx (Python, OVOS) |
| Pipeline | text-to-speech |
| Autor upstream | paolapersico1 |
| Repositorio upstream | paolapersico1/Piper-TTS-Italian (subdirectorio paola/medium) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por alineamiento monotono, un decoder generativo y un discriminador adversarial entrenado de forma conjunta. El resultado es un modelo que genera directamente la forma de onda a partir de la secuencia de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia. En este paquete, la entrada no es texto en crudo, sino fonemas en alfabeto IPA producidos por espeak-ng, lo que fija el front-end fonetico y hace que la calidad dependa de la correspondencia entre los fonemas de espeak-ng y los usados en el entrenamiento.

Los detalles de entrenamiento (numero de tokens, horas de audio, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que la voz fue entrenada por paolapersico1 dentro del proyecto Piper-TTS-Italian y que posteriormente el upstream reentreno la voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto, con salida en fichero WAV.
- Conversion texto a fonemas mediante espeak-ng (alfabeto IPA) a traves del front-end scriptconv.
- Generacion de audio de una sola voz (paola), de tipo femenino segun la denominacion del proyecto upstream.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python a traves de `TTSModelManager` y de la clase de voz correspondiente.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode, segun la documentacion del proyecto relacionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues mas alla del italiano.

## Casos de uso

- Asistentes de voz en italiano: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y permite que un asistente domotico o de escritorio responda en italiano con una voz femenina concreta, seleccionandola en `mycroft.conf`.
- Lectura de contenido en pantalla: bibliotecas y aplicaciones de accesibilidad pueden convertir texto de articulos, notificaciones o menus en audio italiano usando la API `synthesize_wav`, con un coste de almacenamiento minimo (0,1 GB).
- Generacion de audiolibros o podcasts en italiano: el modelo permite sintetizar parrafos largos dividiendolos en frases y concatenando los WAV resultantes, adecuado para prototipos y contenido de bajo coste.
- Avisos y anuncios automatizados: sistemas de megafonia, transporte publico o comercio electronico pueden generar mensajes hablados en italiano de forma dinamica a partir de plantillas de texto.
- Pruebas de integracion en pipelines TTS: al ser un paquete ONNX pequeno y con licencia CC0, sirve como voz de referencia para validar el front-end de fonemas espeak y el runtime phoonnx antes de desplegar otras voces.
- Demos web de sintesis de voz: mediante phoonnx.js, la voz puede ejecutarse en el navegador para demostraciones de TTS sin backend, usando la demo publica del proyecto.
- Prototipado de interfaces conversacionales en italiano: equipos que desarrollan chatbots de voz pueden usar esta voz para generar respuestas rapidas en pruebas de usabilidad sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (mean opinion score), MCD, WER de sintesis ni comparaciones numericas con otras voces. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1050 o superiores, RTX 2060/3060/4090; tambien es viable en CPU para sintesis por frases.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas e incluso en hardware integrado, dado el reducido tamano del modelo.
- Opciones de despliegue: phoonnx en Python (runtime principal), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Requisito adicional: es necesario instalar espeak-ng en el sistema (`apt install espeak-ng`) o la extra `phoonnx[espeak]` con el port espyak; esta ultima opcion puede producir errores de pronunciacion porque algunos fonemas difieren de los de espeak-ng.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/vits-it_it-paola-espeak (este) | VITS | it-IT | 0,1 GB | CC0-1.0 | ONNX | Version heredada, reemplazada por v2 |
| Phoonnx/vits-it_it-paola-espeak-v2 | VITS | it-IT | no disponible | no disponible | ONNX | Voz retrenada sobre Piper 1.5, reemplaza a este repositorio |
| paolapersico1/Piper-TTS-Italian (paola/medium) | VITS (Piper) | it-IT | no disponible | CC0-1.0 segun model card upstream | no disponible | Modelo upstream original del que deriva este paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparacion se limita a procedencia, licencia y formato.

## Limitaciones y advertencias

- Modelo reemplazado: el autor indica explicitamente que este repositorio ha sido sustituido por Phoonnx/vits-it_it-paola-espeak-v2; para nuevos despliegues conviene evaluar la version v2.
- Dependencia del front-end: la calidad depende de espeak-ng; con el port espyak algunos fonemas difieren y la voz puede pronunciar mal ciertas palabras.
- Una sola voz y un solo idioma: no hay variantes de hablante ni soporte multilingue; solo italiano (it-IT).
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas, numeros o nombres propios, ya que el modelo recibe fonemas y no texto en crudo.
- No se documentan sesgos especificos, pero al ser una voz unica entrenada con datos no descritos, pueden existir sesgos de prosodia o de registro asociados al corpus original.
- No aplica el riesgo de alucinacion textual, pero si el riesgo de artefactos acusticos (ruidos, entonacion anomala) en frases largas o con fonemas fuera de distribucion.
- Licencia CC0-1.0 segun la model card upstream, lo que en principio permite uso comercial sin restricciones; conviene verificar la declaracion de licencia en el repositorio upstream antes de un despliegue en produccion.
- No se documentan requisitos de atribucion ni restricciones de uso adicionales.
- El rendimiento en produccion (latencia, estabilidad) no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-paola-espeak
- Version que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-it_it-paola-espeak-v2
- Repositorio upstream: https://huggingface.co/paolapersico1/Piper-TTS-Italian/tree/main/paola/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Runtime en navegador phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
