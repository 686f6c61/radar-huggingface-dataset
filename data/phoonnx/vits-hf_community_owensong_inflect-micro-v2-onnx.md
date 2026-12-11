# Phoonnx/vits-hf_community_owensong_inflect-micro-v2-onnx

## Resumen

vits-hf_community_owensong_inflect-micro-v2-onnx es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por el usuario owensong y empaquetado por Phoonnx para su biblioteca de inferencia ONNX homonima. El modelo toma texto en ingles estadounidense (`en-us`), lo convierte a fonemas IPA mediante espeak-ng y genera audio de forma local sin dependencias de servicios en la nube. Su nombre comercial dentro de phoonnx es `inflect/micro-en`.

La relevancia de este modelo radica en su caracter "micro": esta pensado para ejecutarse en entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de borde o instalaciones de OVOS (Open Voice OS). Al distribuirse en formato ONNX y con licencia Apache 2.0, se integra en pipelines de Python y JavaScript (phoonnx.js) sin necesidad de GPUs dedicadas.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni el volumen del dataset de entrenamiento. El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo de nicho dentro del ecosistema Phoonnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (`en-us`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Biblioteca de inferencia | phoonnx (Python), phoonnx.js (navegador) |
| Repositorio upstream | owensong/inflect-micro-v2-onnx |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto basado en transformer, un prior variacional condicionado por alineamiento monotonico (MAS) y un decoder generativo adversarial (GAN) con discriminadores multi-periodo. Este diseno permite generar audio de forma directa desde fonemas sin necesidad de un vocoder externo, lo que reduce la latencia y simplifica el despliegue.

El modelo deriva de `owensong/inflect-micro-v2-onnx`, un checkpoint ya convertido a ONNX. No se ha publicado informacion sobre el numero de horas de audio, la composicion del dataset, el uso de RLHF/DPO (no aplica en TTS) ni detalles del proceso de entrenamiento. La unica innovacion documentada es el empaquetado para phoonnx, que anade una capa de normalizacion de texto mediante `scriptconv` y el fonemizador `EspeakPhonemizer` para producir la entrada IPA que espera el modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Inferencia local en CPU mediante ONNX Runtime, sin dependencia de GPUs.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (demo disponible en tigregotico.pt/demo).
- Normalizacion y conversion de texto delegada a `scriptconv`.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo puramente TTS).

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se selecciona como voz `inflect/micro-en` en `mycroft.conf` y sintetiza respuestas del asistente en tiempo real sobre CPU, lo que encaja en dispositivos de bajo consumo como Raspberry Pi.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo micro en ONNX, se puede invocar desde Python con `phoonnx` para convertir texto dinamico a WAV sin latencia de red.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o herramientas de escritorio que requieran una voz inglesa local y de licencia permisiva.
- Prototipado rapido de interfaces conversacionales: el pipeline `TTSModelManager` de phoonnx permite cargar la voz y generar audio en pocas lineas, ideal para validar flujos de voz antes de invertir en modelos mayores.
- Síntesis en el navegador: mediante phoonnx.js se puede generar voz en cliente sin enviar texto a servidores, util para aplicaciones web con requisitos de privacidad.
- Generacion de audiolibros o contenido narrado en ingles: al ser Apache 2.0, se puede usar comercialmente para producir locuciones automatizadas, siempre que la calidad de la voz micro sea suficiente para el caso.
- Testing automatizado de pipelines de voz: sirve como voz de referencia ligera en pruebas de integracion de sistemas TTS sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS (Mean Opinion Score), latencia, throughput ni comparativas objetivas con otros modelos TTS en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "micro" en ONNX, se espera que funcione en CPU sin GPU dedicada, pero no se confirma el consumo exacto.
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: no se documenta, pero por su naturaleza ONNX y tamano reducido deberia caber en cualquier GPU de consumo si se usa el backend CUDA de ONNX Runtime.
- Opciones de despliegue: `phoonnx` (Python), `phoonnx.js` (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos TTS comparables (Piper, Coqui TTS, VITS estandar, etc.) en la informacion de referencia, por lo que no es posible establecer una comparativa con parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (`en-us`); no hay soporte multilingue documentado.
- La entrada debe ser texto en ingles; el fonemizador espeak-ng puede pronunciar mal palabras con espyak, segun advierte la propia model card.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede producir prosodia incorrecta o pronunciaciones erroneas en palabras fuera del vocabulario de entrenamiento.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, sesgos de género o acento) ni sobre la composicion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del repositorio upstream (`owensong/inflect-micro-v2-onnx`) por si hubiera restricciones adicionales no reflejadas.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validacion comunitaria; conviene evaluar la calidad de la voz antes de usarla en produccion.
- Requiere instalar espeak-ng en el sistema o el extra `phoonnx[espeak]`; sin ello, el modelo no puede procesar texto.
- No hay garantias de mantenimiento ni actualizaciones por parte del autor original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_owensong_inflect-micro-v2-onnx
- Repositorio upstream: https://huggingface.co/owensong/inflect-micro-v2-onnx
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper original de VITS: no disponible en la informacion proporcionada
