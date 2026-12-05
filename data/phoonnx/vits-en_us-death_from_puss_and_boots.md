# Phoonnx/vits-en_us-death_from_puss_and_boots

## Resumen

El modelo `vits-en_us-death_from_puss_and_boots` es un modelo de sintesis de voz (text-to-speech) de tipo VITS, publicado por el usuario Phoonnx a partir de un fine-tuning original de drewThomasson sobre el corpus de voces Piper. No se trata de un modelo de lenguaje ni de un sistema de razonamiento: es un sintetizador neuronal que convierte fonemas del ingles estadounidense en audio, empaquetado en formato ONNX para su uso con la libreria phoonnx.

El modelo deriva del checkpoint `en_US-death-high_onnx` del repositorio de Piper de drewThomasson, un fine-tuning sobre una voz concreta del ecosistema Piper (la voz "death", asociada al personaje Death de la serie de videojuegos *Discworld*, segun la convencion de nombres del proyecto). Phoonnx se limita a reempaquetar ese checkpoint para su libreria, anadiendo la integracion con el fonemizador espeak-ng y el front-end de normalizacion de texto scriptconv.

Su relevancia es acotada: interesa a desarrolladores que construyen asistentes de voz locales con OVOS o que necesitan una voz inglesa concreta en un pipeline phoonnx. El repositorio ocupa unos 0,1 GB y acumula 117 descargas, sin likes, lo que refleja un uso de nicho dentro del ecosistema Piper/phoonnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto de texto largo como un LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX, presumiblemente float32 o float16; no se especifica) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Libreria | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto basado en transformers, un prior variacional condicionado por alineamiento monotonico (MAS), un decoder generativo basado en flujos normales y un discriminador adversarial multiperiodo para el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, y que en la practica permite sintesis de alta calidad con latencias bajas en CPU.

En este caso concreto no se dispone de informacion sobre el numero de tokens de audio empleados en el fine-tuning, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste por preferencias (no aplicables habitualmente a TTS). Lo unico documentado es que el checkpoint upstream es un fine-tuning de Piper sobre una voz concreta, exportado a ONNX en variante "high" (mayor calidad). Phoonnx anade el front-end de texto: normalizacion y conversion a fonemas IPA mediante `EspeakPhonemizer` de scriptconv, con la advertencia de que el port espyak de espeak-ng puede diferir en algunos fonemas y producir pronunciaciones incorrectas.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Entrada basada en fonemas espeak-ng (IPA), lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Integracion con la libreria phoonnx en Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con demo publica en tigregotico.pt/demo.
- Voz unica (single-speaker); no soporta cambio de hablante ni clonacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar esta voz en `mycroft.conf` y usarla como motor TTS del asistente, con sintesis en CPU y sin dependencia de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX ligero (0,1 GB), puede empaquetarse dentro de una aplicacion y generar avisos hablados en ingles sin conexion.
- Prototipado de interfaces conversacionales: util para probar rapidamente una voz concreta en demos y pruebas de usabilidad antes de decidir si se adopta una voz comercial.
- Accesibilidad en aplicaciones web: mediante phoonnx.js, la voz puede ejecutarse en el navegador para leer contenido en ingles a usuarios con discapacidad visual, sin enviar texto a un servidor.
- Generacion de audio para contenido educativo o de entretenimiento en ingles: narracion de textos cortos con una voz caracteristica, util en proyectos de fan content o videojuegos amateur.
- Pipeline de sintesis por lotes: al aceptar fonemas IPA, permite generar pronunciaciones controladas para diccionarios de pronunciacion o datasets de entrenamiento de otros modelos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MOS (mean opinion score), similitud de hablante, WER de sintesis ni latencia medidos para este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,1 GB) el modelo cabe holgadamente en cualquier GPU consumer, e incluso puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050 o superior, RTX 3060, RTX 4090) acelera la inferencia, pero no es imprescindible.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, dado el reducido tamano del modelo.
- Opciones de despliegue: phoonnx (Python), OVOS con `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador, y ONNX Runtime de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-death_from_puss_and_boots (este) | VITS | en-US | no aplica | MIT | ONNX | Hugging Face, 117 descargas |
| Piper voces oficiales (rhasspy/piper-voices) | VITS | multiples | no aplica | MIT | ONNX | Hugging Face, ampliamente usado |
| Coqui TTS (XTTS v2) | VITS/XTTS | multilingue | no aplica | Coqui Public Model License (no comercial en algunos casos) | PyTorch | Hugging Face |
| Kokoro TTS | StyleTTS2 + ISTFTNet | en, y otros | no aplica | Apache 2.0 | ONNX/PyTorch | Hugging Face |

La comparativa es orientativa: este modelo es un fine-tuning de una voz concreta de Piper, por lo que su principal diferencia frente a las voces oficiales de Piper es la identidad vocal, no la arquitectura ni el rendimiento. Frente a XTTS v2 o Kokoro, ofrece menor versatilidad (una sola voz, un solo idioma) pero mayor simplicidad de despliegue y licencia MIT sin restricciones comerciales.

## Limitaciones y advertencias

- Modelo de una sola voz y un solo idioma (en-US); no admite cambio de hablante ni otros idiomas.
- La calidad de pronunciacion depende del fonemizador: con el port espyak de espeak-ng algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras. Se recomienda instalar espeak-ng nativo.
- Riesgo de alucinacion en el sentido de prosodia incorrecta o artefactos acusticos en textos largos o con caracteres no normalizados; el front-end scriptconv mitiga parte del problema, pero no lo elimina.
- No hay datos publicados de evaluacion subjetiva (MOS) ni objetivos (WER) que permitan garantizar calidad en produccion.
- La licencia MIT se hereda del checkpoint upstream segun la model card de drewThomasson; conviene verificar la cadena de licencias del dataset de entrenamiento original antes de un uso comercial a gran escala.
- El nombre y la tematica de la voz ("death from puss and boots") pueden no ser apropiados para todos los contextos de produccion; es una voz caracteristica, no neutra.
- Sin soporte de streaming documentado ni metricas de latencia; para aplicaciones de tiempo real habria que medir el rendimiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-death_from_puss_and_boots
- Checkpoint upstream: https://huggingface.co/drewThomasson/piper_tts_finetune_death_from_puss_and_boots/tree/main/en_US-death-high_onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
