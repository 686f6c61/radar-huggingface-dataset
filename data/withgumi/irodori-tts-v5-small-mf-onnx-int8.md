# withgumi/Irodori-TTS-v5-Small-MF-ONNX-int8

## Resumen

Irodori-TTS v5-Small-MF-ONNX-int8 es una conversion a ONNX Runtime del modelo de sintesis de voz Aratako/Irodori-TTS-v5-Small-MF, publicada por el usuario withgumi. El modelo original, disenado y entrenado integramente por Aratako (Chihiro Arata), es un sistema text-to-speech en japones destilado con la tecnica MeanFlow, lo que le permite generar audio en solo 4 pasos de inferencia. Esta version concreta aplica cuantizacion dinamica INT8 por tensor a los ocho componentes del pipeline y exporta el modelo a opset 17 de ONNX con formas dinamicas.

El objetivo de esta variante es la inferencia en dispositivo (on-device), especialmente en Android mediante ONNX Runtime, sin necesidad de GPU dedicada ni de infraestructura en la nube. La conversion preserva la arquitectura completa del modelo original: frontends de texto, estilo y voz, codificador de hablante, codificador de prefijo, predictor de duracion, un transformer de difusion (DiT) y un decodificador DACVAE. El repositorio ocupa 1,7 GB y se distribuye bajo licencia MIT.

Su relevancia actual reside en la combinacion de un modelo TTS destilado de pocos pasos con una cadena de cuantizacion INT8 completa y formas dinamicas, que permite sintetizar frases de hasta 10,24 segundos por utterance a velocidades superiores al tiempo real en hardware movil de gama alta, como un Snapdragon 8 Gen 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente: frontends de texto/estilo/voz, speaker encoder, prefix encoder, duration predictor, DiT (difusion) y decodificador DACVAE; destilado MeanFlow de 4 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; limite practico de 256 frames (10,24 s) por utterance, con continuacion por prefijo para frases mas largas |
| Tipos de cuantizacion | INT8 dinamica (per-tensor) en los ocho componentes |
| Idiomas soportados | japones (ja) |
| Licencia | MIT (pesos y codec); tokenizer bajo Apache 2.0 |
| Formato de pesos | ONNX (opset 17), con ejes dinamicos en DiT y decodificador DACVAE; incluye tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura de sintesis de voz por difusion con destilacion MeanFlow, que reduce el muestreo a 4 pasos. La cadena se descompone en ocho modulos exportados de forma independiente a ONNX: tres frontends (texto, estilo y voz), un codificador de hablante que transforma un latente de referencia en condicion de speaker, un codificador de prefijo para continuacion de audio, un predictor de duracion, un DiT que modela la secuencia acustica y un decodificador DACVAE que convierte la representacion latente en forma de onda. La condicion de estilo y de voz permite controlar el habla mediante descripciones textuales y una referencia de audio.

La innovacion de esta variante es de despliegue, no de entrenamiento: la conversion aplica cuantizacion dinamica INT8 por tensor a todos los componentes y declara como ejes dinamicos la longitud de secuencia del DiT y el numero de frames del decodificador. Esto elimina el padding fijo de 256 frames y genera cada utterance exactamente a la longitud predicha, lo que reduce computo y latencia en frases cortas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto.
- Control de estilo mediante caption textual (style frontend).
- Control de timbre mediante caption de voz y referencia de hablante (voice frontend y speaker encoder).
- Prediccion de duracion para ajustar la longitud del audio generado.
- Generacion de utterances de hasta 256 frames (10,24 s); frases mas largas requieren division y continuacion por prefijo.
- Inferencia en dispositivo con ONNX Runtime, incluido Android.
- Generacion mas rapida que el tiempo real en hardware movil de gama alta.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en aplicaciones Android: el modelo se ejecuta con ONNX Runtime en el dispositivo; en un Snapdragon 8 Gen 3 con 6 hilos, una confirmacion de 1,52 s se genera en aproximadamente 1,3 s, lo que permite respuestas habladas sin conexion.
- Lectura de notificaciones y mensajes: frases cortas por debajo de 10,24 s caben en una sola utterance sin padding, con latencia baja gracias a las formas dinamicas del DiT y del decodificador.
- Audiolibros o narracion de contenido: para parrafos largos se divide el texto y se usa la continuacion por prefijo (texto original unido como condicion del DiT, duracion predicha solo con el texto nuevo) para mantener coherencia entre fragmentos.
- Accesibilidad para personas con discapacidad visual: sintesis local en japones en moviles y tablets sin depender de servicios en la nube, con licencia MIT que facilita su integracion en aplicaciones.
- Prototipado de interfaces conversacionales: el control de estilo por caption permite generar variantes de tono para pruebas de UX sin reentrenar el modelo.
- Sistemas de navegacion o avisos por voz en vehiculos: la inferencia en dispositivo evita la latencia de red y funciona con conectividad limitada.
- Generacion de voces para contenido educativo o de entretenimiento con referencia de hablante propia, respetando las restricciones eticas de no clonar voces sin consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de latencia en un Sony XQ-EC44 (Snapdragon 8 Gen 3) con 6 hilos y ONNX Runtime 1.31:

| Duracion del audio | Tiempo de generacion | Relacion con tiempo real |
|---|---|---|
| 1,52 s | ~1,3 s | mas rapido que tiempo real |
| 5,36 s | ~3,4 s | mas rapido que tiempo real |
| 9,04 s | ~5,5 s | mas rapido que tiempo real |

## Requisitos de hardware

- Inferencia en CPU movil: validado en Snapdragon 8 Gen 3 con 6 hilos y ONNX Runtime 1.31.
- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- Cabe en hardware consumer: si, en telefonos Android de gama alta; no se documentan requisitos minimos de memoria RAM.
- Opciones de despliegue: ONNX Runtime (incluido Android); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline TTS.
- Latencia y throughput: ver tabla de benchmarks; todas las mediciones superan el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Irodori-TTS v5-Small-MF-ONNX-int8 | no disponible | 256 frames (10,24 s) por utterance | ja | MIT | ONNX INT8 |
| Aratako/Irodori-TTS-v5-Small-MF | no disponible | 256 frames (10,24 s) por utterance | ja | MIT | no disponible (modelo original) |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta multilingue.
- Limite practico de 10,24 s por utterance; las frases mas largas deben dividirse y generarse con continuacion por prefijo, lo que anade complejidad al pipeline.
- La cuantizacion INT8 dinamica puede introducir perdida de calidad respecto al modelo original en FP32; no se documentan metricas de calidad (MOS u otras).
- Riesgo de alucinacion o artefactos acusticos en textos atipicos, aunque no se documenta explicitamente.
- Restricciones eticas: prohibido clonar o suplantar voces de actores, celebridades, figuras publicas o particulares sin consentimiento explicito, y crear deepfakes o desinformacion.
- Licencia MIT para pesos y codec, y Apache 2.0 para el tokenizer; revisar ambas al redistribuir.
- Es un trabajo derivado: el diseno y entrenamiento corresponden al autor original, Aratako.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/withgumi/Irodori-TTS-v5-Small-MF-ONNX-int8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
