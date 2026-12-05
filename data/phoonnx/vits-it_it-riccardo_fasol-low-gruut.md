# Phoonnx/vits-it_it-riccardo_fasol-low-gruut

## Resumen

El modelo `vits-it_it-riccardo_fasol-low-gruut` es un sistema de sintesis de voz (text-to-speech) en italiano desarrollado originalmente por Mycroft AI y empaquetado por Phoonnx para su libreria de TTS basada en ONNX. Se trata de una voz concreta, identificada como `riccardo-fasol_low`, que forma parte del catalogo de voces de Mimic3 y que ahora se distribuye como un artefacto ONNX listo para su uso con la libreria phoonnx.

La arquitectura subyacente es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial para producir audio de forma directa a partir de fonemas. El modelo es de un solo hablante y esta especializado en italiano (it-IT). El front-end de texto utiliza fonemas gruut en alfabeto IPA, lo que implica que el texto debe normalizarse y fonemizarse antes de entrar al modelo.

El interes de este modelo radica en su tamano reducido (el repositorio ocupa aproximadamente 0,1 GB) y su formato ONNX, que facilita el despliegue en entornos de produccion con requisitos de latencia y recursos modestos, asi como su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`. No se dispone de informacion sobre el numero exacto de parametros ni sobre el contexto de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con normalizing flows y aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Numero de hablantes | 1 (voz `riccardo-fasol_low`) |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que integra en un unico modelo un codificador de texto, un prior variacional condicionado por el texto, un decodificador generativo basado en normalizing flows y un discriminador que se entrena de forma adversarial junto con una funcion de perdida de reconstruccion espectral. Este diseno permite generar formas de onda directamente a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la complejidad del pipeline y mejora la naturalidad del audio resultante.

En este caso concreto, el modelo procede del repositorio `mimic3-voices` de Mycroft AI, donde se distribuye como una voz de Mimic3 para italiano. El front-end de texto utiliza el fonemizador gruut a traves de la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o fine-tuning especifico en la informacion proporcionada. Tampoco se detallan innovaciones tecnicas adicionales mas alla de las propias de la arquitectura VITS.

## Capacidades

- Sintesis de voz de un solo hablante en italiano (it-IT) a partir de texto.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Normalizacion y fonemizacion automatica del texto de entrada mediante scriptconv con el fonemizador gruut.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre runtime ONNX, lo que permite despliegue en CPU y GPU sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al italiano.

## Casos de uso

- Asistentes de voz en italiano: el modelo puede integrarse en un asistente tipo OVOS o Mycroft para sintetizar respuestas habladas en italiano con una voz concreta y predecible, aprovechando el plugin oficial y la configuracion via `mycroft.conf`.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o domotica, el modelo puede convertir mensajes cortos en audio para alertas por voz en italiano, con un coste computacional bajo gracias al formato ONNX y al tamano reducido del repositorio.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual (articulos, correos, documentos) en italiano para lectores de pantalla, con la ventaja de que el modelo es ligero y puede ejecutarse en local sin conexion.
- Generacion de audiolibros o podcasts automatizados: el modelo puede narrar textos largos en italiano fragmentando la entrada en frases y sintetizando cada una, aunque al ser un solo hablante la variedad vocal es limitada.
- Pruebas de integracion en pipelines de TTS: util para desarrolladores que necesiten validar un pipeline completo de normalizacion, fonemizacion y sintesis en italiano antes de escalar a voces de mayor calidad o modelos multi-hablante.
- Prototipado de interfaces conversacionales: en fases tempranas de desarrollo de chatbots o IVR en italiano, el modelo permite generar respuestas de voz rapidamente sin depender de servicios en la nube, manteniendo los datos en local.
- Educacion y aprendizaje de idiomas: sintesis de frases en italiano para ejercicios de pronunciacion o comprension auditiva, con la ventaja de que el modelo es gratuito y de codigo abierto bajo CC-BY-SA-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado el tamano del repositorio (~0,1 GB), el modelo es muy ligero y probablemente se ejecuta en CPU sin problemas, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria mas que suficiente, e incluso CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer, dado el tamano reducido del artefacto ONNX.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-it_it-riccardo_fasol-low-gruut (este modelo) | VITS | it-IT | ~0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces VITS de Mycroft/Mimic3 para italiano | VITS | it-IT | variable | CC-BY-SA-4.0 (segun upstream) | ONNX / otros | Repositorio mimic3-voices |
| Otras voces VITS empaquetadas por Phoonnx | VITS | varios | variable | variable | ONNX | Coleccion VITS de Phoonnx en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, etc.) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite cambiar de voz sin cargar otro modelo.
- Limitado exclusivamente al italiano (it-IT); no soporta otros idiomas.
- Requiere un front-end de fonemizacion (gruut) y la libreria scriptconv para funcionar correctamente; un uso incorrecto del pipeline puede degradar la calidad del audio.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas, numeros o nombres propios no cubiertos por el fonemizador.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia (share-alike), lo que puede ser restrictivo para productos propietarios.
- La licencia original la declara el repositorio upstream de Mycroft AI; conviene verificar los terminos exactos antes de un uso en produccion.
- No se dispone de informacion sobre sesgos, calidad subjetiva (MOS) ni robustez ante entradas ruidosas.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos, pero no se detalla el proceso de entrenamiento ni la procedencia exacta de los datos de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-riccardo_fasol-low-gruut
- Repositorio upstream (Mycroft AI mimic3-voices, voz riccardo-fasol_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/it_IT/riccardo-fasol_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
