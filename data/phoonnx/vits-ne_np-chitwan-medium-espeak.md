# Phoonnx/vits-ne_np-chitwan-medium-espeak

## Resumen

vits-ne_np-chitwan-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo original procede de Rhasspy, concretamente de la voz `ne/ne_NP/chitwan/medium` del repositorio piper-voices, y sintetiza habla en nepalí (ne-NP) a partir de texto convertido a fonemas mediante espeak-ng en alfabeto IPA. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un modelo de tamano medio de la familia Piper.

La relevancia de este modelo es acotada: se trata de un empaquetado de inferencia, no de un modelo nuevo entrenado desde cero. Su interes practico reside en que permite ejecutar sintesis de voz en nepalí sobre ONNX Runtime en Python y en el ecosistema OVOS, con una huella de disco y memoria reducida. La model card advierte explicitamente de que este repositorio ha sido reemplazado por una version retrenada sobre los modelos base de Piper 1.5 (`vits-ne_np-chitwan-medium-espeak-v2`), por lo que para nuevos desarrollos deberia considerarse la version v2.

El modelo esta pensado para integraciones de asistente de voz y sintesis embebida, no para generacion de audio de alta fidelidad ni para clonacion de voz. Su licencia MIT y su formato ONNX facilitan el despliegue en produccion sin dependencias de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si el repo incluye variantes cuantizadas) |
| Idiomas soportados | nepalí (ne-NP) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional condicionado por texto, un decoder generativo adversario y un discriminador de multiple periodo y escala. El resultado es un modelo que genera formas de onda de audio directamente desde fonemas sin necesidad de un vocoder separado. En este caso, el modelo es una voz de la familia Piper (Rhasspy), entrenada originalmente sobre el corpus nepalí `ne_NP/chitwan/medium` y empaquetada por Phoonnx en formato ONNX para su ejecucion con la libreria phoonnx.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicables habitualmente en TTS). La model card indica que el modelo upstream fue retrenado sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. El front-end de texto delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas mediante `EspeakPhonemizer` del modulo `scriptconv_copyleft.phonemizers.mul`. Es importante notar que los fonemas de espeak-ng y los del port espyak pueden diferir, lo que puede provocar errores de pronunciacion en algunas palabras si se usa espyak en lugar de espeak-ng.

## Capacidades

- Sintesis de voz en nepalí (ne-NP) a partir de texto escrito en dicho idioma.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Integracion con asistentes de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode, segun la documentacion del proyecto.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- No se documentan capacidades de clonacion de voz, control de emocion ni prosodia ajustable.

## Casos de uso

- Asistentes de voz en nepalí: el modelo puede integrarse en OVOS como modulo TTS para responder oralmente a consultas de usuario, seleccionando la voz `piper/ne_NP-chitwan-medium` en `mycroft.conf`. Su tamano reducido (0,1 GB) permite ejecutarlo en dispositivos de bajos recursos.
- Lectura de contenido en aplicaciones moviles o de escritorio: dado que los pesos son ONNX y la huella es pequena, puede embeberse en apps que necesiten leer texto en nepalí sin conexion a red.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en nepalí para lectores de pantalla y sistemas de asistencia, con latencia baja al no requerir GPU.
- Generacion de audiolibros o narraciones automatizadas en nepalí: el modelo puede procesar parrafos largos fragmentandolos en frases y sintetizando cada una por separado, dada la naturaleza no autoregresiva de VITS.
- Prototipado de interfaces conversacionales: util para validar flujos de voz en nepalí antes de invertir en modelos TTS comerciales o de mayor calidad.
- Investigacion en TTS de bajos recursos: sirve como linea base reproducible para comparar con otras voces Piper o con modelos VITS multilingues, gracias a su licencia MIT y su formato abierto.
- Integracion en sistemas de anuncios publicos o kioscos: sintesis de mensajes dinamicos en nepalí en entornos con hardware modesto, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura VITS, se espera un consumo de memoria muy bajo, del orden de cientos de MB, aunque no se confirma en la documentacion.
- GPU recomendadas: no se especifican. VITS puede ejecutarse en CPU con latencia aceptable para frases cortas; una GPU consumer como una RTX 3060 o superior aceleraria la sintesis, pero no es un requisito documentado.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque el dato no esta confirmado.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-ne_np-chitwan-medium-espeak (este modelo) | VITS | ne-NP | no aplica | MIT | ONNX | Hugging Face, 83 descargas |
| vits-ne_np-chitwan-medium-espeak-v2 | VITS (retrenado sobre Piper 1.5) | ne-NP | no aplica | MIT (presumiblemente) | ONNX | Hugging Face; reemplaza a este repositorio |
| Otras voces Piper de la coleccion VITS de Phoonnx | VITS | varios | no aplica | MIT (segun upstream) | ONNX | Hugging Face, coleccion VITS |

La comparativa con modelos de otras familias (por ejemplo, XTTS o Bark) no esta disponible en la informacion proporcionada. La alternativa mas directa y recomendada es la version v2 del mismo modelo, que segun la model card reemplaza a este repositorio.

## Limitaciones y advertencias

- Modelo obsoleto: la model card indica que este repositorio ha sido reemplazado por `vits-ne_np-chitwan-medium-espeak-v2`; para nuevos proyectos deberia usarse la version v2.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura linguistica limitada al nepalí (ne-NP); no se documenta soporte multilingue.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o con grafias no normalizadas, dado que el front-end depende de la fonemizacion automatica.
- No se documentan sesgos especificos, pero al ser una voz entrenada sobre un corpus concreto (chitwan), puede reflejar caracteristicas dialectales o de locutor de dicho corpus.
- No apta para clonacion de voz ni para control fino de prosodia o emocion.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda verificar la licencia del upstream (rhasspy/piper-voices) y de los datos de entrenamiento originales antes de un despliegue comercial.
- No se dispone de informacion sobre calidad perceptual (MOS) ni sobre robustez ante texto ruidoso o mal puntuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ne_np-chitwan-medium-espeak
- Version v2 que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-ne_np-chitwan-medium-espeak-v2
- Upstream (Piper voices, ne/ne_NP/chitwan/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/ne/ne_NP/chitwan/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
