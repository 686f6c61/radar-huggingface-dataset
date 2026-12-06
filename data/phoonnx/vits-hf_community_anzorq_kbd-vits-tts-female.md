# Phoonnx/vits-hf_community_anzorq_kbd-vits-tts-female

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, entrenado originalmente por el usuario anzorq para el idioma kabardiano (codigo ISO `kbd`), una lengua circasiana hablada principalmente en Kabardino-Balkaria (Rusia) y en la diaspora circasiana. El modelo se distribuye empaquetado por Phoonnx, un proyecto que adapta modelos VITS al formato ONNX para su uso con su libreria de TTS homonima, orientada tanto a Python como al ecosistema de asistentes de voz OVOS.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con 98 descargas y ningun "like" en el momento de la consulta, pensado para dar soporte de voz a un idioma de bajos recursos. No es un modelo de lenguaje generativo ni un sistema multimodal, sino un sintetizador acustico que convierte texto en audio. Su interes tecnico reside en la combinacion de una arquitectura VITS clasica con un front-end basado en grafemas (sin fonemizacion linguistica especifica) y en su empaquetado ONNX listo para produccion.

El modelo no dispone de parametros de contexto, ventana de tokens ni capacidades de razonamiento: es un modelo de sintesis condicionado por texto. Cualquier evaluacion debe hacerse en terminos de calidad de audio, naturalidad y cobertura del inventario grafematico del kabardiano, no en terminos de benchmarks de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es una frase en `kbd`) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | kabardiano (`kbd`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multiperiodo para el entrenamiento. El modelo genera directamente la forma de onda o un espectrograma condicionado por la representacion textual, sin necesidad de un vocoder externo separado en el pipeline clasico de VITS. En este caso, el autor original es anzorq y el modelo se distribuye a traves del repositorio `anzorq/kbd-vits-tts-female`, del que Phoonnx ha generado una version ONNX para su libreria.

El front-end de texto es deliberadamente simple: se usa un `GraphemePhonemizer` de la libreria `scriptconv`, lo que significa que el modelo consume caracteres del texto kabardiano en lugar de una representacion fonemica derivada de un lexico o de reglas especificas del idioma. Este enfoque reduce la dependencia de recursos linguisticos (diccionarios de pronunciacion, reglas de G2P) pero puede limitar la precision en palabras con ortografia ambigua o en prestamos. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning por preferencias (no aplicables de forma estandar en TTS).

## Capacidades

- Sintesis de voz a partir de texto en kabardiano (`kbd`), con voz femenina.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto de entrada mediante `scriptconv` (front-end de grafemas).
- Ejecucion en ONNX Runtime, lo que permite despliegue en CPU y GPU sin dependencias de PyTorch en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo "thinking": es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistentes de voz para comunidades kabardianas: el modelo puede integrarse en OVOS como modulo TTS para responder en kabardiano, aprovechando el plugin oficial y la configuracion via `mycroft.conf`.
- Lectura de contenido en voz alta: articulos, noticias o documentacion en kabardiano pueden convertirse a audio para accesibilidad o consumo pasivo, usando la API de phoonnx en un script Python.
- Preservacion linguistica: generacion de material audio para aprendizaje del kabardiano, dado el limitado numero de hablantes y la escasez de recursos TTS para lenguas circasianas.
- Sistemas de anuncios o senalizacion: sintesis de mensajes cortos en entornos publicos o transporte donde se requiera kabardiano, con latencia baja al ejecutarse en ONNX Runtime.
- Prototipado de interfaces de voz: desarrolladores que quieran evaluar la viabilidad de un asistente en `kbd` pueden desplegar el modelo rapidamente con `pip install --pre phoonnx` y el `TTSModelManager`.
- Investigacion en TTS de bajos recursos: sirve como linea base para comparar enfoques de front-end (grafemas frente a fonemas) en lenguas con ortografia cirilica adaptada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se documentan metricas objetivas (MOS, MCD, WER de ASR sobre el audio sintetizado) ni comparaciones con otros sistemas TTS para `kbd`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno que probablemente cabe en menos de 1 GB de memoria en FP32.
- GPU recomendadas: no se especifican; por el tamano del artefacto, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, y probablemente tambien CPU.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano del repositorio (0,1 GB).
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_anzorq_kbd-vits-tts-female | kbd | VITS | MIT | ONNX | Hugging Face |
| anzorq/kbd-vits-tts-female (upstream) | kbd | VITS | no disponible en la informacion | no disponible | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | varios | VITS | variable | ONNX | Hugging Face |

No se dispone de informacion sobre modelos TTS alternativos especificos para kabardiano ni de comparaciones de calidad objetiva con otros sistemas.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (`kbd`); no es multilingue.
- El front-end basado en grafemas puede producir pronunciaciones incorrectas en palabras con ortografia irregular o prestamos, al no emplear un G2P especifico del kabardiano.
- Riesgo de artefactos acusticos y prosodia limitada, habitual en modelos VITS entrenados con datos escasos; no se documenta la calidad subjetiva.
- No se especifican sesgos de genero o de hablante mas alla de la voz femenina declarada; la variabilidad de voces es nula (una sola voz).
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar los terminos del repositorio upstream (`anzorq/kbd-vits-tts-female`) por si imponen condiciones adicionales.
- Modelo de nicho con muy baja adopcion (98 descargas, 0 likes): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No apto para tareas de comprension, razonamiento, codigo o generacion de texto; cualquier uso fuera de TTS es inadecuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_anzorq_kbd-vits-tts-female
- Modelo upstream: https://huggingface.co/anzorq/kbd-vits-tts-female
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
