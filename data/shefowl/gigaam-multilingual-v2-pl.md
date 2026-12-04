# shefowl/gigaam-multilingual-v2-pl

## Resumen

GigaAM Multilingual v2 — Polish es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla ai-sage/GigaAM-Multilingual-v2, especializado en polaco. Lo publica el usuario shefowl y mantiene intacta la arquitectura original: un encoder Conformer con dos cabezas RNN-T (raw y e2e) y un total de 776 millones de parametros. Su proposito es mejorar la transcripcion de habla conversacional (dialogos telefonicos, entrevistas, conversaciones y dictado medico) sin degradar el habla leida.

La relevancia del modelo esta en que reduce entre un 30% y un 50% los errores en habla conversacional respecto al modelo base, manteniendo el soporte de streaming con look-ahead de 160, 320 o 640 ms. Ademas incluye exportaciones ONNX int8 para inferencia en CPU y archivos GGUF para audio.cpp, lo que facilita su despliegue en entornos sin GPU.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors y ONNX, y esta pensado para pipelines de transcripcion en produccion donde el habla espontanea y ruidosa es la norma, no la excepcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con dos cabezas RNN-T (raw y e2e) |
| Parametros totales | 776.477.605 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana por segmento, streaming con look-ahead de 160/320/640 ms) |
| Tipos de cuantizacion | fp32, fp16 (encoder), int8 (ONNX dynamic quantization), Q8_0 (GGUF) |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye `onnx_stream_int8/`), GGUF (repo aparte) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base sin cambios: un encoder Conformer con dos cabezas RNN-T (una raw, que produce texto en minusculas y sin puntuacion, y otra e2e, que produce texto con mayusculas y puntuacion). Ambas cabezas se entrenan de forma conjunta, con peso 1 para la perdida e2e y 0,5 para la raw. El modelo admite reconocimiento con contexto completo y en streaming con tres niveles de look-ahead (160, 320 y 640 ms); en cada batch se elige aleatoriamente uno de los cuatro modos, de modo que un unico modelo sirve para todos.

El entrenamiento consistio en un fine-tune completo (encoder, decoders y joints) sobre 768 horas de habla en polaco durante una epoca: YODAS2 pl (456 h), sesiones de comisiones del Sejm (200 h), Multilingual LibriSpeech pl (89 h), dictado medico ADMEDVOICE (19 h, con las frases de test eliminadas) y dialogos telefonicos LUNA (4 h). Se uso AdamW con learning rate pico de 2e-5, 100 pasos de warm-up, decaimiento coseno hasta el 5%, batches de unos 80 s de audio y 38.400 pasos. La mitad de las utterances se aumentaron con salas simuladas, ruido, musica, cambios de nivel y banda estrecha de 8 kHz. El entrenamiento se hizo en una Radeon RX 7900 XTX (ROCm) en 8,6 horas.

## Capacidades

- Reconocimiento automatico del habla en polaco, con contexto completo o en streaming.
- Dos salidas por transcripcion: `raw` (minusculas, sin puntuacion) y `e2e` (con mayusculas y puntuacion).
- Streaming con look-ahead configurable de 160, 320 o 640 ms mediante `create_stream` y `transcribe_partial`.
- Escritura de numeros como digitos en la cabeza e2e (por ejemplo, "611").
- Robustez mejorada frente a habla conversacional, telefonica y ruidosa, y frente a dictado medico.
- Inferencia en CPU sin Python mediante los GGUF para audio.cpp.
- Exportacion ONNX int8 para streaming en CPU con onnxruntime.
- Soporte de audio de campo lejano simulado (salas y ruido).

## Casos de uso

- Transcripcion de dialogos telefonicos: el modelo reduce el WER del 28,6% al 16,6% en contexto completo (y del 35,1% al 19,9% en streaming de 640 ms) en el conjunto LUNA, por lo que es adecuado para centros de llamadas y analisis de calidad.
- Actas y subtitulado de sesiones parlamentarias: las 200 horas de sesiones del Sejm en el entrenamiento y el buen rendimiento en habla espontanea lo hacen util para transcripcion de reuniones largas con multiples hablantes.
- Dictado medico en consulta: en ADMEDVOICE baja el WER del 32,3% al 15,1% en contexto completo, lo que permite integrarlo en sistemas de documentacion clinica.
- Entrevistas y periodismo: en PELCRA SpokesMix el WER pasa del 29,7% al 15,0%, adecuado para transcripcion de entrevistas y generacion de articulos.
- Subtitulado en tiempo real en polaco: el streaming con 640 ms de look-ahead y la exportacion int8 ONNX permiten desplegar en CPU con latencia controlada.
- Analitica de conversaciones (SpokesBiz): con WER del 16,5% en contexto completo, sirve para mineria de temas, resumenes y deteccion de intenciones en conversaciones grabadas.
- Despliegue en dispositivos sin GPU: los GGUF Q8_0 para audio.cpp corren a 0,07x tiempo real en 4 hilos de CPU, utiles para aplicaciones de escritorio o servidores modestos.
- Transcripcion de habla leida: mantiene un WER de 4,75% en FLEURS pl, por lo que tambien vale para audiolibros y locuciones.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor). Texto en minusculas y sin puntuacion antes de puntuar; cabeza e2e, idioma `pl`.

| Conjunto de test | Base, contexto completo | Este modelo, contexto completo | Base, streaming 640 ms | Este modelo, streaming 640 ms |
|---|---|---|---|---|
| Dialogos telefonicos (LUNA) | 28,6 | 16,6 | 35,1 | 19,9 |
| Conversaciones (PELCRA SpokesBiz) | 23,4 | 16,5 | 29,2 | 20,8 |
| Entrevistas (PELCRA SpokesMix) | 29,7 | 15,0 | 29,1 | 17,3 |
| Dictado medico, consultas (ADMEDVOICE) | 32,3 | 15,1 | 37,1 | 18,2 |
| FLEURS pl (leido) | 4,65 | 4,75 | 6,42 | 6,50 |
| FLEURS, campo lejano simulado | 11,4 | 11,5 | 16,95 | 16,95 |

Notas del autor: en LUNA y ADMEDVOICE otros hablantes del mismo corpus estaban en entrenamiento, pero los hablantes de test no; en ADMEDVOICE solo se usan las 63 utterances de test cuyo texto no aparece en entrenamiento. En la comparativa int8 frente a fp32 (primeras 200 utterances, streaming 640 ms): FLEURS 6,5 → 7,0; LUNA 19,6 → 21,8; SpokesBiz 17,8 → 18,0; SpokesMix 11,2 → 10,8.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 776 M de parametros; en fp32 ocupa unos 3,1 GB y en fp16 unos 1,6 GB, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput en lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en GPUs de 4-6 GB en fp16.
- Opciones de despliegue: Transformers con `trust_remote_code` (PyTorch, CUDA o ROCm), ONNX Runtime con `onnx_stream_int8/` en CPU, y audio.cpp con los GGUF (CPU, sin Python).
- Latencia y throughput: el GGUF Q8_0 corre a 0,07x tiempo real en 4 hilos de CPU (es decir, unas 14 veces mas rapido que tiempo real); el ONNX int8 ocupa unos 1,6 GB en disco. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| shefowl/gigaam-multilingual-v2-pl | 776 M | streaming 160/320/640 ms | pl | MIT | Fine-tune especializado en habla conversacional polaca |
| ai-sage/GigaAM-Multilingual-v2 (base) | 776 M | streaming 160/320/640 ms | multilingue | no disponible en la informacion | Modelo base; mayor WER en habla conversacional |
| Whisper large-v3 (referencia) | 1.550 M | 30 s por ventana | multilingue | MIT | No es streaming nativo; no se dispone de comparacion directa en la informacion |
| Whisper small (referencia) | 244 M | 30 s por ventana | multilingue | MIT | Menor tamano; no se dispone de comparacion directa en la informacion |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en los mismos conjuntos de test.

## Limitaciones y advertencias

- Solo soporta polaco; no es un modelo multilingue pese al nombre del modelo base.
- La cabeza e2e escribe numeros como digitos, lo que penaliza el WER frente a referencias que los escriben con letras (especialmente en LUNA).
- La cuantizacion int8 degrada la precision, sobre todo en habla telefonica (LUNA pasa de 19,6 a 21,8 de WER); para maxima precision conviene exportar fp32.
- Riesgo de alucinacion y de errores en habla muy ruidosa o con acentos no representados en el entrenamiento; el habla leida (FLEURS) no mejora respecto al base.
- Parte de los conjuntos de test comparten hablantes con el entrenamiento (LUNA, ADMEDVOICE), lo que puede inflar la mejora reportada; el autor lo advierte y mitiga parcialmente en ADMEDVOICE.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones propias que conviene revisar.
- Requiere `trust_remote_code=True` y Transformers < 5, lo que implica ejecutar codigo del autor.
- El repo tiene solo 26 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/gigaam-multilingual-v2-pl
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- GGUF para audio.cpp: https://huggingface.co/shefowl/gigaam-multilingual-v2-pl-GGUF
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
