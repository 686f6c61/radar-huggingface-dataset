# thuongvv/wav2vec2-lv-60-espeak-cv-ft-litert

## Resumen

wav2vec2-lv-60-espeak-cv-ft-litert es una conversion al formato LiteRT (TFLite) del modelo facebook/wav2vec2-lv-60-espeak-cv-ft, un sistema de reconocimiento fonetico basado en wav2vec2 entrenado originalmente por Meta (Facebook AI) sobre el corpus Common Voice y anotado con el alfabeto fonetico eSpeak. La conversion la firma el usuario thuongvv y esta pensada para inferencia en dispositivo (on-device), concretamente en Android, como backend LiteRT de la herramienta wav2vec2.cpp del mismo autor.

El modelo no genera transcripciones ortograficas, sino secuencias de fonemas: recibe audio a 16 kHz y devuelve logits sobre un vocabulario de 392 simbolos eSpeak (el indice 0 es el token en blanco de CTC). Esta dividido en dos artefactos: un frontend en fp32 que calcula las caracteristicas y un cabezal transformer cuantizado a int8 con pesos de rango dinamico que produce los logits.

Su relevancia actual es practica: permite ejecutar un reconocedor fonetico multilingue en moviles sin conexion, con un tamano de repositorio de 0,3 GB y una degradacion muy baja respecto al modelo PyTorch original (0,39 % de fonemas alterados en una muestra de 37 clips). No es un modelo nuevo ni un entrenamiento propio: es un empaquetado optimizado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN de extraccion de caracteristicas + transformer encoder + cabeza CTC) |
| Parametros totales | no disponible (el modelo base wav2vec2 es de escala base, ~95 M, segun el modelo original; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de aproximadamente 4, 6 y 8 s (firmas w199, w299, w399) |
| Tipos de cuantizacion | int8 de rango dinamico en el cabezal; frontend en fp32 |
| Idiomas soportados | no disponible (entrenado sobre Common Voice con fonemas eSpeak, potencialmente multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (frontend.tflite, head-int8.tflite) + vocab.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2: un extractor convolucional que convierte la forma de onda en representaciones latentes, seguido de un transformer encoder y una cabeza de clasificacion CTC. En esta version LiteRT la cadena se parte en dos ficheros. El frontend (fp32) recibe audio `[1, N]` y produce caracteristicas `[1, T, 1024]`. El cabezal int8 recibe esas caracteristicas mas una mascara `[1, T, 1]` y devuelve logits `[1, T, 392]`.

El entrenamiento original corresponde a facebook/wav2vec2-lv-60-espeak-cv-ft, afinado sobre Common Voice y etiquetado con fonemas eSpeak; esta ficha no dispone de detalles sobre numero de tokens, composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion de esta version es el proceso de conversion a LiteRT: tres firmas (`w199`, `w299`, `w399`) que fijan ventanas de T frames (unos 4, 6 y 8 s de audio a 16 kHz, con `320*(T-1)+400` muestras), normalizacion del audio (media cero, varianza unitaria), relleno con ceros hasta la ventana y mascara a 1 en los frames reales (`(n-400)//320 + 1`) y a 0 despues. Con ese esquema, las ventanas rellenadas producen los mismos logits para los frames reales que una ejecucion sin relleno.

## Capacidades

- Reconocimiento fonetico a partir de audio: convierte voz en secuencias de fonemas eSpeak (392 simbolos, indice 0 reservado como blank de CTC).
- Reconocimiento automatico del habla a nivel fonetico, no transcripcion ortografica directa.
- Ejecucion en dispositivo (on-device) en Android mediante LiteRT, sin dependencia de servidor.
- Procesamiento por ventanas de audio de aproximadamente 4, 6 y 8 s con mascara para frames reales.
- Integracion con wav2vec2.cpp como backend LiteRT.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Reconocimiento fonetico en moviles sin conexion: el modelo se ejecuta en Android via LiteRT y permite obtener fonemas de una grabacion sin enviar audio a un servidor, util para privacidad y para escenarios sin red.
- Aplicaciones de pronunciacion y aprendizaje de idiomas: comparar la secuencia de fonemas producida por el alumno con la de referencia permite puntuar la pronunciacion a nivel de fonema, gracias a la salida CTC de 392 simbolos.
- Preprocesado para pipelines de sintesis de voz (TTS): los fonemas eSpeak obtenidos pueden alimentar un sintetizador fonetico, ya que el vocabulario esta alineado con eSpeak.
- Investigacion en fonetica computacional: permite extraer alineamientos foneticos de corpus de audio de forma local, con ventanas de 4 a 8 s y una degradacion minima frente al modelo PyTorch (0,39 % de fonemas alterados en la muestra publicada).
- Sistemas de busqueda por palabras clave en audio: indexar fonemas en lugar de texto para busquedas tolerantes a variaciones de pronunciacion en grabaciones largas procesadas por ventanas.
- Prototipado y validacion en dispositivos de bajo consumo: el reparto frontend fp32 y cabezal int8 reduce el coste del transformer, adecuado para pruebas en telefonos y dispositivos embebidos antes de escalar a un servidor.
- Integracion en la cadena de herramientas wav2vec2.cpp: usar este backend LiteRT como alternativa al backend PyTorch en aplicaciones C++/Android que ya dependan de dicha libreria.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision frente al modelo PyTorch sin relleno (37 clips) | 0,39 % de fonemas alterados (3 de 772) |

No se han publicado otros resultados de benchmarks (WER, PER, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en dispositivo (CPU/NPU de Android) mediante LiteRT, no para GPU de escritorio.
- GPU recomendadas: no aplica para el despliegue objetivo; no se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LiteRT/TFLite (Android), a traves de wav2vec2.cpp; el modelo base PyTorch puede desplegarse con las herramientas habituales de Hugging Face, pero esta version concreta es TFLite.
- Latencia y throughput: no disponibles; dependen del dispositivo y de la firma elegida (w199, w299 o w399).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thuongvv/wav2vec2-lv-60-espeak-cv-ft-litert | no disponible (base wav2vec2) | ventanas de ~4, 6 y 8 s | TFLite/LiteRT int8 | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible (base wav2vec2) | audio variable | PyTorch (safetensors) | Apache 2.0 | Hugging Face |
| wav2vec2 base multilingue (familia) | ~95 M (segun modelo original) | audio variable | PyTorch | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Salida fonetica, no texto: no produce transcripciones ortograficas; requiere un paso posterior de conversion a palabras si se necesita texto.
- Ventana fija: las firmas w199, w299 y w399 limitan el audio a aproximadamente 4, 6 y 8 s por inferencia; audios mas largos deben trocearse.
- Preprocesado estricto: es obligatorio normalizar el audio (media cero, varianza unitaria), rellenar a la ventana y construir la mascara correctamente; un uso incorrecto altera los logits.
- Precision medida sobre una muestra pequena (37 clips); no hay evaluacion a gran escala publicada.
- Idiomas soportados no documentados; el comportamiento fuera de los idiomas cubiertos por el modelo base no esta garantizado.
- Riesgo de alucinacion y errores en audio con ruido, acentos o solapamiento de hablantes no evaluado en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de Common Voice.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni soporte de la comunidad.
- Modelo base y fecha de creacion del repositorio (2026) deben contrastarse antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/thuongvv/wav2vec2-lv-60-espeak-cv-ft-litert
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Repositorio wav2vec2.cpp: https://github.com/thuongvovan/wav2vec2.cpp
