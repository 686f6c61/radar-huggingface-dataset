# Phoonnx/vits-hf_community_gyroing_Persian-Piper-Model-gyro

## Resumen

El modelo `Phoonnx/vits-hf_community_gyroing_Persian-Piper-Model-gyro` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original, `gyroing/Persian-Piper-Model-gyro`, fue desarrollado por el autor gyroing y esta orientado a la sintesis de voz en persa (fa-IR). Phoonnx se limita a convertirlo al formato ONNX y a integrarlo en su ecosistema de inferencia, que incluye el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz OVOS.

El modelo resuelve la necesidad de sintesis de voz en persa dentro de pipelines ligeros y desplegables en local. Al estar en formato ONNX y tener un tamano de repositorio de 0,1 GB, esta pensado para inferencia en CPU o GPU de gama baja, sin depender de infraestructura pesada. Su integracion con espeak-ng como fonemizador permite convertir texto persa en fonemas IPA antes de la sintesis.

La relevancia actual del modelo es limitada pero concreta: cubre un idioma con poca representacion en el ecosistema TTS open source (persa) y lo hace con una licencia MIT permisiva para uso comercial. No obstante, la informacion publica disponible es escasa: no hay datos de parametros, contexto ni benchmarks, y el modelo acumula 106 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia, lo que simplifica el despliegue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo original fue entrenado por gyroing como parte del ecosistema Piper (de ahi el nombre `Persian-Piper-Model-gyro`), y Phoonnx lo ha empaquetado para su libreria. El front-end de texto utiliza `scriptconv` con `EspeakPhonemizer` para normalizar el texto y convertirlo en fonemas IPA; es necesario instalar espeak-ng, ya que el port espyak puede producir fonemas distintos y degradar la pronunciacion.

## Capacidades

- Sintesis de voz en persa (fa-IR) a partir de texto escrito en ese idioma.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion mediante espeak-ng con salida en alfabeto IPA.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No se ha documentado soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en persa para OVOS: el modelo se selecciona en `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y la voz `piper_community/gyroing/fa-IR_gyro`, permitiendo respuestas habladas en persa en un asistente domestico local.
- Lectura de articulos y documentos en persa: integrado en un pipeline de extraccion de texto (PDF, HTML) y sintesis a WAV, sirve para generar audiolibros o versiones habladas de contenido escrito.
- Accesibilidad para personas con discapacidad visual: al ser un modelo ONNX ligero (0,1 GB), puede ejecutarse en un equipo de escritorio modesto y convertir texto en voz bajo demanda sin conexion a Internet.
- Sistemas de anuncios y notificaciones en persa: su baja latencia esperada en CPU permite generar mensajes cortos en tiempo real para aplicaciones de mensajeria o paneles de control.
- Prototipado de interfaces conversacionales en persa: investigadores que necesiten un TTS funcional para pruebas de usabilidad o evaluacion de dialogos pueden desplegarlo rapidamente con `pip install --pre phoonnx`.
- Generacion de contenido multimedia localizado: creadores que necesiten voces en persa para videos, podcasts o tutoriales pueden sintetizar narraciones sin depender de servicios en la nube.
- Pruebas de integracion en navegador: mediante phoonnx.js y la demo en tigregotico.pt/demo, se puede validar el comportamiento del modelo en un entorno web antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ONNX ocupa aproximadamente 0,1 GB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; al ser un modelo VITS de pequeno tamano, es probable que funcione en CPU y en GPUs consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (TTS en persa empaquetados para phoonnx u otras librerias).

## Limitaciones y advertencias

- La informacion publica es muy escasa: no hay datos de parametros, dataset de entrenamiento ni evaluaciones objetivas, lo que dificulta valorar su calidad frente a alternativas.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- El modelo esta especializado exclusivamente en persa (fa-IR); no se ha documentado soporte multilingue.
- Riesgo de alucinacion y artefactos de audio: como todo modelo TTS generativo, puede producir pronunciaciones incorrectas o ruido en entradas fuera de dominio, aunque no se han publicado analisis especificos.
- Sesgos: no se dispone de informacion sobre sesgos de genero, dialecto o prosodia en el dataset de entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales, ya que la model card solo declara la licencia del modelo upstream.
- El modelo tiene 106 descargas y 0 likes, lo que sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se especifican limitaciones de longitud de texto de entrada; los sistemas TTS de este tipo suelen procesar fragmentos cortos, por lo que conviene dividir textos largos en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_gyroing_Persian-Piper-Model-gyro
- Modelo upstream: https://huggingface.co/gyroing/Persian-Piper-Model-gyro
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
