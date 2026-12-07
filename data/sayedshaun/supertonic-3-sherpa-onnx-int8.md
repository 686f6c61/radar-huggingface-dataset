# SayedShaun/supertonic-3-sherpa-onnx-int8

## Resumen

Supertonic 3 es un modelo de síntesis de voz (text-to-speech) desarrollado por Supertone Inc. que funciona íntegramente en el dispositivo, sin necesidad de GPU ni de llamadas a la nube. Esta ficha concreta, publicada por SayedShaun, es una copia lista para ejecutar del paquete oficial de k2-fsa para sherpa-onnx, con los pesos cuantizados a int8 y el diseño de ficheros que espera dicha librería. El resultado es un conjunto de aproximadamente 145 MB que genera audio a 44,1 kHz mono en 31 idiomas con 10 voces predefinidas.

El modelo resuelve el problema de incorporar TTS de calidad en aplicaciones móviles y de escritorio con recursos limitados: al estar cuantizado a int8 y empaquetado en ONNX, se ejecuta en CPU con un rendimiento declarado de unas 4 veces más rápido que el tiempo real en un escritorio con 4 hilos. La selección de idioma se hace por frase mediante un código, de modo que los mismos ficheros sirven para todas las lenguas soportadas.

Es relevante ahora porque permite integrar voz sintética en apps Android, herramientas de accesibilidad o asistentes offline sin depender de servicios externos ni de hardware especializado, con un despliegue de pocas líneas de código mediante sherpa-onnx 1.13.8 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con componentes separados: duration_predictor, text_encoder, vector_estimator y vocoder, en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frase; se recomienda procesar el texto en fragmentos de una o dos frases) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | openrail |
| Formato de pesos | ONNX (int8) más ficheros auxiliares `tts.json`, `unicode_indexer.bin` y `voice.bin` |
| Frecuencia de muestreo de salida | 44.1 kHz, mono |
| Voces predefinidas | 10 (sid 0-4 femeninas F1-F5, sid 5-9 masculinas M1-M5) |
| Tamano del repositorio | 0.1 GB (unos 145 MB en total) |
| Pasos de denoising | configurable (5 por defecto; menos es más rápido, más es algo más limpio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Supertone/supertonic-3 ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí se documenta es el pipeline de inferencia empaquetado para sherpa-onnx, que se compone de cuatro redes ONNX: un predictor de duración, un codificador de texto, un estimador de vectores y un vocoder, acompañados de un indexador Unicode y un fichero de estilos de voz.

La innovación práctica de este paquete es la cuantización int8 realizada por k2-fsa y la conversión a `.bin`, que reducen el modelo a unos 145 MB y permiten ejecución en CPU. El proceso de síntesis es iterativo: el parámetro `num_steps` controla los pasos de denoising, de forma que se puede intercambiar velocidad por limpieza del audio. La velocidad del habla y la voz se seleccionan en tiempo de generación mediante `speed` y `sid`.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, con selección de idioma por frase mediante el código `lang`.
- Diez voces predefinidas: cinco femeninas (F1-F5, tono típico de 160 a 200 Hz) y cinco masculinas (M1-M5, de 90 a 120 Hz).
- Control de velocidad del habla mediante el parámetro `speed`.
- Control de calidad/velocidad mediante el número de pasos de denoising (`num_steps`).
- Ejecución totalmente en el dispositivo, sin GPU y sin conexión a internet.
- Salida de audio a 44,1 kHz mono en formato de muestras float en el rango -1 a 1.
- Integración con Python mediante sherpa-onnx y con Android mediante la librería Kotlin de sherpa-onnx.
- No se documentan capacidades de clonación de voz, control emocional, tool calling ni razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura por voz en aplicaciones Android: integrando la librería sherpa-onnx y los ficheros del repositorio, la app puede narrar contenido sin conexión y sin coste de API, con un modelo de 145 MB que cabe en el almacenamiento del dispositivo.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla y de documentos en 31 idiomas en un portátil o teléfono sin GPU, manteniendo la privacidad al no enviar texto a la nube.
- Asistentes de voz offline: un asistente local puede convertir sus respuestas en audio en tiempo real (unas 4 veces más rápido que el tiempo real en CPU de escritorio con 4 hilos) sin depender de servicios externos.
- Audiolibros y podcasts automatizados: procesando el texto frase a frase se puede generar narración con progreso y cancelación, seleccionando voz y velocidad según el contenido.
- Aprendizaje de idiomas: pronunciación de frases en cualquiera de los 31 idiomas con una voz concreta, útil para apps de vocabulario y práctica auditiva.
- Sistemas de anuncios y señalización: generación de mensajes hablados en kioscos, transporte o domótica con hardware de bajo coste, ya que no requiere GPU.
- Prototipado rápido de interfaces de voz: el ejemplo de Python permite validar una idea de TTS en pocas líneas antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es una medición propia: en CPU de escritorio con 4 hilos, la generación de voz en inglés es aproximadamente 4 veces más rápida que el tiempo real; la velocidad en teléfono depende del dispositivo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- Almacenamiento: unos 145 MB para el conjunto completo de ficheros.
- GPU recomendadas: no aplica; el proveedor configurado en el ejemplo de Android es `"cpu"`.
- Cabe en cualquier dispositivo con CPU moderna, incluidos teléfonos Android y portátiles de gama baja.
- Opciones de despliegue: sherpa-onnx (Python y Android/Kotlin, versión 1.13.8 o superior). No se documentan otros runtimes en la información disponible.
- Latencia y throughput: aproximadamente 4 veces más rápido que el tiempo real en escritorio con 4 hilos (medición del autor); el rendimiento en móvil no está cuantificado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos TTS comparables (parámetros, contexto, rendimiento o licencia), por lo que la comparativa se limita a los datos de esta ficha.

| Modelo | Tipo | Idiomas | Voces | Tamano | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| Supertonic 3 int8 (esta ficha) | TTS ONNX int8 | 31 | 10 predefinidas | ~145 MB | openrail | CPU, on-device |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base; al ser un sistema TTS, puede reproducir sesgos presentes en los datos de entrenamiento de Supertone, que no se detallan.
- Riesgo de pronunciación incorrecta en textos con mezcla de idiomas, ya que el idioma se selecciona por frase y se recomienda mantener el texto en el idioma indicado.
- El texto largo debe sintetizarse en fragmentos de una o dos frases para poder mostrar progreso y permitir cancelación; no hay una ventana de contexto definida.
- La licencia openrail impone condiciones para uso comercial; conviene revisar sus términos antes de desplegar en producción.
- Este repositorio es una copia no modificada del paquete de k2-fsa; la cuantización y conversión son responsabilidad de dicho proyecto y el modelo base es de Supertone.
- El fichero `config.json` es solo un stub para que Hugging Face cuente descargas; no debe usarse como configuración real.
- El motor mantiene los modelos en memoria, por lo que en Android debe liberarse con `release()` cuando no se use y ejecutarse fuera del hilo principal.
- No se dispone de información sobre latencia en dispositivos móviles ni sobre límites máximos de longitud de texto por llamada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SayedShaun/supertonic-3-sherpa-onnx-int8
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
