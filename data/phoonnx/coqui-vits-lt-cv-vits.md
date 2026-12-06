# Phoonnx/coqui-vits-lt-cv-vits

## Resumen

Phoonnx/coqui-vits-lt-cv-vits es un modelo de sintesis de voz (text-to-speech) de tipo VITS entrenado originalmente por Coqui para el lituano (lt-LT) y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo procede del catalogo oficial de Coqui TTS, en concreto del paquete `tts_models--lt--cv--vits` publicado con la version 0.8.0, y fue entrenado sobre el corpus Common Voice en lituano. Su relevancia actual es practica: permite incorporar sintesis de voz en lituano a aplicaciones Python y al asistente OVOS sin depender del stack original de Coqui (ya discontinuado), gracias a una conversion a ONNX que reduce la huella de despliegue.

El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un modelo VITS de tamano contenido, adecuado para ejecucion en CPU y en dispositivos de bajos recursos. La entrada de texto es a nivel de caracteres (graphemes) mediante el `GraphemePhonemizer` de la libreria scriptconv, sin conversor fonema-a-texto externo. La licencia declarada es BSD-3-Clause.

Se trata de un modelo de nicho, con 93 descargas y sin likes en el momento de la consulta, orientado a un unico idioma y a una unica tarea. No es un modelo de lenguaje general ni soporta razonamiento, codigo o vision: es exclusivamente un sintetizador acustico VITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto por caracteres, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | lituano (lt-LT) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | caracteres (graphemes) |
| Libreria de inferencia | phoonnx |
| Corpus de entrenamiento | Common Voice (lituano) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial en entrenamiento, con alineamiento monotono aprendido (MAS) y decodificacion por HiFi-GAN integrada. El resultado es un modelo que genera forma de onda directamente a partir de la secuencia de texto, sin pipeline separado de fonemas y vocoder.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en lituano, segun indica la model card en su tabla de licencias. No se especifican en la informacion disponible el numero de horas de audio, el numero de pasos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste adicionales. La unica innovacion documentada en el reempaquetado es la conversion a ONNX y la integracion con el front-end de texto de scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres de entrada mediante `GraphemePhonemizer`.

## Capacidades

- Sintesis de voz a partir de texto en lituano (lt-LT), con salida en formato WAV.
- Entrada a nivel de caracteres (graphemes), sin necesidad de diccionario fonetico externo.
- Ejecucion sobre ONNX, lo que permite inferencia en CPU sin GPU dedicada.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programatico desde Python a traves de `TTSModelManager` y `voice.synthesize_wav`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada a un unico idioma (lituano).

## Casos de uso

- Sintesis de voz para asistentes OVOS en lituano: el modelo se configura como modulo TTS en `mycroft.conf` mediante `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en lituano en un asistente domestico sin depender de servicios en la nube.
- Lectura de contenidos en lituano: integracion en aplicaciones Python que conviertan articulos, notificaciones o mensajes en audio WAV para accesibilidad o consumo en movilidad.
- Generacion de avisos y locuciones pregrabadas: produccion por lotes de ficheros WAV para sistemas de megafonia, senaletica hablada o menus telefonicos en lituano.
- Prototipado de interfaces de voz: al ejecutarse sobre ONNX y ocupar unos 0,1 GB, permite iterar rapidamente en entornos de desarrollo sin GPU.
- Pruebas de localizacion: validacion de flujos de producto en lituano antes de contratar voces comerciales, usando el modelo como referencia funcional.
- Educacion y aprendizaje de lituano: generacion de audio de frases para materiales didacticos o ejercicios de pronunciacion, con la advertencia de que la calidad depende del corpus Common Voice.
- Integracion en pipelines de datos: sintesis masiva de texto a audio para aumentar datasets de ASR en lituano, siempre que la licencia BSD-3-Clause lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo VITS de aproximadamente 0,1 GB en ONNX, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se documentan; cualquier GPU con soporte ONNX Runtime es suficiente, aunque no es necesaria.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-lt-cv-vits | VITS | lituano (lt-LT) | caracteres | BSD-3-Clause | ONNX | Hugging Face, 93 descargas |
| Coqui TTS `tts_models--lt--cv--vits` (upstream) | VITS | lituano (lt-LT) | caracteres | BSD-3-Clause | checkpoint Coqui | GitHub releases de Coqui TTS v0.8.0 |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios idiomas | caracteres | segun modelo | ONNX | Hugging Face (coleccion VITS de Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La diferencia principal frente al modelo upstream de Coqui es el formato (ONNX frente a checkpoint nativo) y la integracion con phoonnx y scriptconv.

## Limitaciones y advertencias

- Modelo mono-idioma: solo lituano (lt-LT); no admite otros idiomas ni cambio de voz documentado.
- Entrada por caracteres: al no usar fonemas, la pronunciacion de palabras extranjeras, siglas o numeros depende de la normalizacion de scriptconv y puede ser incorrecta.
- Calidad condicionada por Common Voice: corpus de dominio publico con cobertura y calidad variables, lo que puede afectar a la naturalidad y a la prosodia.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir artefactos, ruidos o pronunciaciones anomalas en entradas fuera de distribucion.
- Sin datos de sesgos: no se documentan sesgos de genero, acento o edad en la informacion disponible.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; conviene revisar las condiciones del corpus Common Voice subyacente.
- Proyecto de nicho: 93 descargas y 0 likes, sin garantia de mantenimiento continuado por parte de Phoonnx.
- Dependencia de phoonnx y scriptconv: la API de uso requiere instalar la version preliminar (`pip install --pre phoonnx`), lo que implica menor estabilidad que una version estable.
- No apto para tareas de lenguaje: no genera texto, no razona, no ejecuta codigo ni procesa imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-lt-cv-vits
- Modelo upstream de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--lt--cv--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
