# pwndl11/moonshine-tiny-chess

## Resumen

Moonshine Tiny for spoken chess moves es un modelo de reconocimiento automatico del habla (ASR) especializado, desarrollado por el usuario pwndl11. Se trata de un ajuste fino de Moonshine Tiny (27 millones de parametros, aproximadamente 38 MB) orientado a transcribir jugadas de ajedrez dictadas en voz alta, con el objetivo de habilitar el control por voz de partidas de ajedrez a ciegas en el navegador. El modelo convierte una jugada hablada en palabras normalizadas (por ejemplo, "Nf3" se transcribe como "knight f three"), y esta disenado para ejecutarse de forma totalmente offline sobre CPU mediante WebAssembly.

La relevancia de este modelo radica en su caracter practico y su eficiencia: con solo 27 millones de parametros y un tamano de repositorio minimo, consigue aproximadamente un 97% de acierto exacto en voces de test no vistas durante el entrenamiento. Frente al modelo base Moonshine Tiny, que apenas acierta estas frases, este ajuste fino demuestra como un modelo pequeno y especializado puede resolver una tarea concreta con alta precision cuando se entrena con datos sinteticos bien disenados.

El modelo se distribuye en formato ONNX para su uso con transformers.js, con el encoder y el decoder cuantizados a 8 bits, lo que permite su despliegue en entornos web sin infraestructura de GPU. Esta pensado exclusivamente para clips cortos de audio (unos pocos segundos) y para el dominio cerrado de jugadas de ajedrez y unos pocos comandos de control por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine Tiny, ajustado) |
| Parametros totales | 27 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits dinamica por canal (encoder y decoder); encoder con convoluciones en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged_int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de UsefulSensors/moonshine-tiny, un reconocedor del habla en ingles con arquitectura transformer encoder-decoder de 27 millones de parametros. El ajuste fino se realizo sobre 18.887 clips sinteticos (6,6 horas de audio) de jugadas de ajedrez y comandos, generados a partir de 1.898 voces mediante TTS locales de codigo abierto (Piper y Kokoro-82M). El conjunto se dividio en entrenamiento y validacion por voz para evitar filtraciones. Se aplico aumento de datos nuevo en cada epoca: variacion de velocidad y tono entre 0,85 y 1,2, reverberacion, limitacion de banda, ruido, cambios de nivel y recorte del inicio del clip.

El entrenamiento se realizo durante 20 epocas con batch de 64, tasa de aprendizaje de 1,5e-4 y precision bf16, alcanzando la mejor epoca (la 18) un 89,9% de acierto exacto en voces sinteticas de validacion. Posteriormente se exporto a ONNX con Optimum y se cuantizaron encoder y decoder con cuantizacion dinamica de ONNX Runtime. Una decision tecnica destacable es que las tres convoluciones iniciales del encoder se mantuvieron en precision completa, ya que cuantizarlas provocaba la perdida de entre 1 y 3 clips por conjunto de test, mientras que la version actual iguala al encoder de precision completa (30,9 MB) en todos los conjuntos evaluados.

## Capacidades

- Reconocimiento automatico del habla en ingles para jugadas de ajedrez en notacion algebraica, transcritas como palabras y numeros (por ejemplo, "exd5" se convierte en "e takes d five").
- Transcripcion de jugadas especiales: enroques ("castle king side"), promociones ("e eight queen"), jaques y jaque mate ("bishop h five checkmate").
- Reconocimiento de un conjunto reducido de comandos de control por voz ("clock", "opponent time", "no").
- Tolerancia al recorte del inicio del audio: con los primeros 80 ms cortados mantiene 48 de 48 aciertos exactos, y con 160 ms cortados, 47 de 48.
- Robustez moderada frente al ruido: 108 de 111 aciertos exactos con 15 dB de SNR y 102 de 111 con 8 dB de SNR.
- Ejecucion totalmente offline sobre CPU mediante WebAssembly con transformers.js.
- No dispone de tool calling, capacidades de agente, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Control por voz de ajedrez a ciegas en el navegador: el modelo transcribe la jugada dictada por el jugador y la aplicacion la compara con las jugadas legales de la posicion actual; es adecuado por su bajo consumo y su ejecucion offline en WebAssembly.
- Aplicaciones web de ajedrez con dictado de jugadas: integrado mediante transformers.js, permite anadir entrada por voz sin backend ni GPU, con latencia de 40 a 75 ms por clip en CPU de escritorio.
- Herramientas de accesibilidad para jugadores con movilidad reducida: el dictado de jugadas sustituye al raton o al tablero fisico, con la comprobacion de legalidad como red de seguridad.
- Entrenamiento y analisis de partidas: transcripcion de secuencias de jugadas dictadas durante el estudio de posiciones, siempre que se valide cada salida contra las jugadas legales.
- Prototipos de interfaz voz-texto en dominios cerrados: sirve como ejemplo de ajuste fino de un ASR pequeno con datos sinteticos para un vocabulario restringido y verificable.
- Sistemas de doble reconocimiento: puede combinarse con un segundo reconocedor independiente para confirmar jugadas dudosas, como hace la aplicacion original, que no jugo ninguna jugada incorrecta en 773 clips.
- Demostraciones educativas de ASR especializado: util para mostrar el flujo completo de ajuste fino, exportacion a ONNX y despliegue web con cuantizacion.

## Benchmarks y rendimiento

Resultados de acierto exacto (texto de salida identico a la frase dictada) sobre tres voces de Windows no vistas en entrenamiento (George, Hazel, Zira), 37 frases cada una:

| Conjunto de test | Acierto exacto |
|---|---|
| Limpio | 108 / 111 |
| 0,5 s de silencio antes y 0,3 s despues del habla | 108 / 111 |
| Primeros 80 ms recortados | 48 / 48 |
| Primeros 160 ms recortados | 47 / 48 |
| Primeros 240 ms recortados | 26 / 48 |
| Ruido, 15 dB SNR | 108 / 111 |
| Ruido, 8 dB SNR | 102 / 111 |

En validacion con voces sinteticas, el mejor checkpoint (epoca 18) alcanzo un 89,9% de acierto exacto. La latencia medida es de aproximadamente 40 a 75 ms por clip en CPU de escritorio.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta disenado para ejecucion en CPU mediante WebAssembly.
- Tamano en disco: aproximadamente 38 MB en total (encoder de 13,2 MB, decoder de 21,0 MB, tokenizer de 3,9 MB y ficheros de configuracion).
- GPU recomendadas: no aplica; no se necesita GPU. Cabe en cualquier equipo de escritorio o portatil moderno.
- Cabe en GPU de consumo: si, aunque su uso previsto es CPU.
- Opciones de despliegue: transformers.js (probado con la version 4.3.2) en el navegador o en Node.js; los ficheros ONNX tambien pueden ejecutarse con ONNX Runtime.
- Latencia y throughput: 40 a 75 ms por clip de unos pocos segundos en CPU de escritorio; no se han publicado datos de throughput para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pwndl11/moonshine-tiny-chess | 27 M | no disponible | ~97% exacto en voces de test | MIT | ONNX en Hugging Face |
| UsefulSensors/moonshine-tiny (base) | 27 M | no disponible | Acierta casi ninguna frase de ajedrez segun la model card | MIT | Hugging Face |
| Whisper (variantes pequenas) | decenas de millones | no disponible | No disponible para esta tarea especifica | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en ajedrez por voz en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles y exclusivamente con jugadas de ajedrez y unos pocos comandos; otro tipo de habla puede producir salidas con forma de jugada (por ejemplo, "I am thinking" puede convertirse en "a three check"), por lo que nunca debe jugarse su salida sin comprobacion.
- El modelo no conoce la posicion; la aplicacion debe validar la salida contra las jugadas legales del tablero.
- Entrenado unicamente con voz sintetica; se ha probado con pocas voces reales, y acentos o microfonos alejados de la mezcla de entrenamiento pueden degradar el rendimiento.
- Cuando falta mas de aproximadamente 0,2 s del inicio de una palabra, suele perder la palabra de la pieza (26 de 48 aciertos con 240 ms recortados).
- Disenado para clips cortos de unos pocos segundos, como un pulsar-para-hablar.
- Riesgo de alucinacion inherente a los modelos ASR: puede generar texto plausible aunque el audio no lo contenga.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pwndl11/moonshine-tiny-chess
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Transformers.js: https://github.com/huggingface/transformers.js
- LibriTTS-R: https://www.openslr.org/141/
- LibriTTS: https://www.openslr.org/60/
- CSTR VCTK Corpus: https://datashare.ed.ac.uk/handle/10283/3443
- Alba voice data: https://datashare.ed.ac.uk/handle/10283/3270
- LJ Speech: https://keithito.com/LJ-Speech-Dataset/
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
