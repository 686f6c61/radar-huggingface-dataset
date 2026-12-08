# Phoonnx/vits-ur_pk-fasih-medium-espeak

## Resumen

vits-ur_pk-fasih-medium-espeak es una voz de sintesis de voz (text-to-speech) en urdu de Pakistan, empaquetada en formato ONNX para su uso con la libreria phoonnx. No es un modelo de lenguaje: es un modelo acustico VITS de la familia Piper, convertido desde el repositorio comunitario rhasspy/piper-voices (variante ur_PK/fasih/medium), entrenado originalmente por IhorShevchuk. La conversion la publica Phoonnx (TigreGotico Lda) manteniendo los pesos intactos y la licencia MIT.

El modelo resuelve la sintesis de voz offline en urdu con un grafo de solo 64,8 MB y un pico de memoria residente de 262,7 MB, lo que permite ejecutarlo en CPU sin GPU. Usa fonemas generados por espeak-ng (voz `ur`) en alfabeto IPA como entrada de texto, una frecuencia de muestreo de 22050 Hz y un unico hablante.

Su relevancia practica esta en el ecosistema OVOS/Mycroft: phoonnx instala el plugin `ovos-tts-plugin-phoonnx`, de modo que esta voz se puede seleccionar en asistentes de voz autoalojados en urdu con un RTF medido de 0,042 sobre un Intel i9-11900H. El repositorio es pequeno (0,1 GB) y acumula 48 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica) |
| Tipos de cuantizacion | solo fp32; no se publica copia int8 (onnxruntime no pudo cuantizar: `ValueError: Expected mul_2920 to be an initializer`) |
| Idiomas soportados | urdu de Pakistan (`ur-PK`) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo de 64,8 MB) |
| Frecuencia de muestreo | 22050 Hz |
| Hablantes | 1 |
| Entrada de texto | fonemas espeak-ng (voz `ur`), alfabeto IPA |
| Puntuacion | entrenado con puntuacion de clausula `, . ! ? : ;`, preservada desde phoonnx 1.96.1a1 |
| Libreria | phoonnx (`pip install --pre phoonnx`) |
| Modelo base | rhasspy/piper-voices (relacion: quantized) |

## Arquitectura y entrenamiento

VITS es un modelo generativo de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial en entrenamiento; Piper es la implementacion ligera orientada a inferencia en tiempo real sobre CPU. En esta ficha el modelo llega ya convertido a ONNX, sin checkpoint de entrenamiento en el repositorio, por lo que no se puede inspeccionar el proceso de entrenamiento desde aqui.

La model card indica que los datos de entrenamiento no estan registrados en el repositorio upstream y que no se documenta ni dataset ni modelo base del entrenamiento original. No consta uso de RLHF ni DPO (no aplica a un modelo TTS). La unica innovacion tecnica documentada es la conversion a ONNX para phoonnx, que no altera los pesos, y la integracion del fonemizador espeak-ng. La validacion de calidad se hizo con ASR (whisper-large-v3-turbo) sobre 3 frases de FLORES-200 devtest, con un WER de 0,267.

## Capacidades

- Sintesis de voz en urdu (ur-PK) a partir de texto escrito en ese idioma.
- Fonemizacion mediante espeak-ng (voz `ur`); tambien admite el port espyak incluido en `phoonnx[espeak]`, aunque algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Respeto de puntuacion de clausula (`, . ! ? : ;`) para pausas y entonacion desde phoonnx 1.96.1a1.
- Salida de audio WAV a 22050 Hz mediante `voice.synthesize_wav(...)`.
- Un unico hablante; no hay control de estilo, emocion ni clonacion.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente TTS.
- Integracion como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).

## Casos de uso

- Asistentes de voz autoalojados en urdu: seleccionando la voz `piper/ur_PK-fasih-medium` en `mycroft.conf` a traves de `ovos-tts-plugin-phoonnx`, el asistente responde hablado sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o moviles en urdu: el grafo de 64,8 MB y el pico de 262,7 MB permiten embeberlo en dispositivos con poca memoria.
- Accesibilidad para personas con discapacidad visual: lectura de texto en urdu en pantalla con latencia baja (RTF 0,042 en CPU de 4 hilos, es decir, unas 24 veces mas rapido que tiempo real).
- Generacion de audiolibros o podcasts de bajo coste: sintesis por lotes de parrafos largos en CPU, sin GPU, manteniendo la puntuacion para pausas naturales.
- Sistemas de megafonia o avisos automatizados en entornos de Pakistan: frases cortas sintetizadas en tiempo real en hardware modesto.
- Pruebas de regresion de pipelines TTS: al ser un modelo pequeno y determinista en formato ONNX, sirve como referencia para validar integraciones de phoonnx y comparar WER mediante ASR.
- Prototipado de interfaces conversacionales en urdu antes de invertir en voces comerciales, gracias a la licencia MIT.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en un Intel Core i9-11900H a 2,50 GHz, RTF mediana de 3 ejecuciones con 4 hilos):

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado QA (ASR whisper-large-v3-turbo) | pass | no se publica |
| WER (FLORES-200 devtest, 3 frases) | 0,267 | 0,267 |
| Caracteres por segundo | 17,2 a 19,5 | - |
| Longitud int8 / fp32 | - | 1,00 a 1,00 |
| Tamano del grafo | 64,8 MB | - |
| Pico de RSS | 262,7 MB | - |
| RTF (mediana de 3, 4 hilos) | 0,042 | - |

No hay comparacion con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime.
- Memoria RAM: pico de RSS medido de 262,7 MB en fp32.
- CPU: funciona en CPU de escritorio moderna; el benchmark usa un Intel i9-11900H con 4 hilos.
- GPU: no es necesaria; no se documenta aceleracion por GPU para esta conversion.
- Cabe en cualquier equipo consumer, incluidos mini-PC y dispositivos embebidos con mas de 300 MB de RAM libre.
- Despliegue: phoonnx (`pip install --pre phoonnx`), con espeak-ng instalado (`apt install espeak-ng`) o el port espyak (`phoonnx[espeak]`); integracion en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`.
- Latencia y throughput: RTF 0,042 (sintesis unas 24 veces mas rapida que tiempo real) y 17,2 a 19,5 caracteres por segundo en el hardware citado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| vits-ur_pk-fasih-medium-espeak (este) | VITS/Piper ONNX | ur-PK | 64,8 MB (grafo) | MIT | Conversion para phoonnx, un hablante, 22050 Hz |
| rhasspy/piper-voices ur_PK/fasih/medium (upstream) | VITS/Piper | ur-PK | mismo modelo base | MIT | Pesos originales de IhorShevchuk; este repo es una conversion ONNX sin cambios de pesos |
| Otras voces Piper en urdu del mismo repositorio | VITS/Piper | ur | variable | MIT | No se dispone de datos comparativos de calidad ni rendimiento en la informacion proporcionada |

No se dispone de comparaciones con modelos TTS comerciales o de mayor tamano en la informacion disponible.

## Limitaciones y advertencias

- Un unico hablante y sin control de prosodia, emocion o velocidad mas alla de la puntuacion.
- Solo urdu de Pakistan; no soporta otros idiomas ni code-switching.
- WER de 0,267 sobre solo 3 frases de FLORES-200: muestra muy pequena, la calidad real puede variar y no debe extrapolarse.
- Dependencia critica de espeak-ng: sin el instalado, phoonnx usa el port espyak, cuyos fonemas difieren y pueden producir palabras mal pronunciadas.
- No se publica version int8 porque onnxruntime fallo al cuantizar; el despliegue es solo fp32.
- Riesgo de errores de pronunciacion en nombres propios, siglas y numeros, habitual en fonemizadores basados en reglas.
- No hay checkpoint ni datos de entrenamiento documentados, lo que dificulta auditar sesgos o composicion del corpus.
- Licencia MIT permite uso comercial, pero la model card pide atribuir a IhorShevchuk como autor original del modelo.
- No apto para clonacion de voz ni para tareas de comprension; es exclusivamente sintesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ur_pk-fasih-medium-espeak
- Modelo upstream (Piper voices, ur_PK/fasih/medium): https://huggingface.co/rhasspy/piper-voices/tree/e9c8a39444359388adaa94255becb37a5a2b8e51/ur/ur_PK/fasih/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
- ASR usado en QA: onnx-community/whisper-large-v3-turbo (referenciado en la model card)
