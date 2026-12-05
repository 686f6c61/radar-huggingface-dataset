# Phoonnx/vits-hitz-es_laura

## Resumen

`Phoonnx/vits-hitz-es_laura` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) y empaquetado por Phoonnx para su uso con la libreria ONNX del mismo nombre. El modelo toma texto en espanol de Espana (es-ES) y lo convierte en audio, empleando una representacion intermedia de fonemas en alfabeto IPA generada por el fonemizador AhoTTS.

El modelo resuelve la necesidad de disponer de TTS local, ligero y ejecutable en CPU mediante ONNX, integrable en asistentes de voz y sistemas de sintesis sin depender de APIs en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados.

Su relevancia actual radica en su integracion con el ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite incorporar voces en espanol a asistentes de codigo abierto con licencia Apache 2.0. La model card no publica detalles sobre el numero de parametros ni la longitud de contexto, ya que no se trata de un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es-ES (espanol de Espana) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor original | HiTZ Center |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un sistema de sintesis neuronal extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Esta arquitectura genera audio de forma directa a partir de fonemas sin necesidad de un vocoder separado.

El modelo original es `HiTZ/TTS-es_laura`, desarrollado por el centro HiTZ. Phoonnx se limita a empaquetar los pesos en formato ONNX y a integrar el front-end de texto mediante la libreria `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante el fonemizador `AhoTTSPhonemizer` (modulo `scriptconv_copyleft.phonemizers.eu`). La model card no proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especificas.

## Capacidades

- Sintesis de voz a partir de texto en espanol de Espana (es-ES).
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Normalizacion de texto y conversion a fonemas IPA mediante `scriptconv` y el fonemizador AhoTTS.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Integracion con el ecosistema OVOS/Mycroft a traves de `ovos-tts-plugin-phoonnx`.
- Uso programatico en Python mediante `TTSModelManager` y la voz `hitz/es_laura-vits`.
- No soporta tool calling, agentes, vision, audio de entrada ni modos de razonamiento, al ser un modelo TTS puro.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo sintetizar respuestas en espanol sin conexion a internet ni APIs externas.
- Lectura de textos en aplicaciones de accesibilidad: se puede invocar `synthesize_wav` para convertir articulos, notificaciones o documentos en audio para personas con discapacidad visual.
- Generacion de locuciones para contenido multimedia: produccion de narraciones en espanol para videos, podcasts o audiolibros de forma automatizada y local.
- Sistemas de atencion al cliente por voz: sintesis de respuestas en espanol en flujos IVR o chatbots telefonicos, ejecutandose en CPU en servidores modestos.
- Pruebas y prototipado de interfaces conversacionales: al ser un modelo ligero (~0,1 GB) y Apache 2.0, es adecuado para entornos de desarrollo y CI donde se necesita generar audio de prueba rapidamente.
- Dispositivos embebidos y edge computing: el formato ONNX y su tamano reducido permiten desplegarlo en hardware con recursos limitados, como Raspberry Pi o mini-PC, para aplicaciones de domotica con voz.
- Investigacion en TTS: sirve como linea base reproducible para comparar fonemizadores, normalizacion de texto o calidad de sintesis en espanol dentro del ecosistema phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo ONNX (~0,1 GB) requiere menos de 1 GB de memoria, aunque no se especifica el consumo exacto.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; no se requieren modelos de gama alta como A100 o H100 dada la naturaleza del modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque el modelo esta disenado para ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime mediante `phoonnx`, plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hitz-es_laura | VITS | es-ES | Apache 2.0 | ONNX | ~0,1 GB | Empaquetado para phoonnx/OVOS |
| HiTZ/TTS-es_laura | VITS | es-ES | Apache 2.0 | no disponible | no disponible | Modelo original upstream |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | Apache 2.0 | ONNX | variable | Misma libreria y pipeline |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Solo soporta espanol de Espana (es-ES); no se garantiza su funcionamiento con otras variantes del espanol ni con otros idiomas.
- Al ser un modelo TTS, no genera texto, codigo ni razonamiento; cualquier uso fuera de sintesis de voz no es aplicable.
- La calidad de la sintesis depende del fonemizador AhoTTS y de la normalizacion de `scriptconv`; textos con abreviaturas, numeros o simbolos pueden requerir preprocesado adicional.
- No se dispone de informacion sobre sesgos de generacion de voz (genero, edad, acento) ni sobre la diversidad de las voces de entrenamiento.
- Riesgo de artefactos acusticos o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento, frecuente en modelos VITS.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `HiTZ/TTS-es_laura` y de las dependencias `scriptconv_copyleft` (el sufijo "copyleft" sugiere posibles restricciones adicionales que conviene revisar).
- No se publican datos sobre el numero de parametros, por lo que no se puede estimar con precision el consumo de recursos en produccion.
- El repositorio tiene pocas descargas (137) y cero likes, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-es_laura
- Modelo upstream: https://huggingface.co/HiTZ/TTS-es_laura
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Referencia de arquitectura VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
