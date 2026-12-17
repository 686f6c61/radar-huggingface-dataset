# wozymandias/whisper-small-sr-sherpa-onnx-int8

## Resumen

`wozymandias/whisper-small-sr-sherpa-onnx-int8` es un modelo de reconocimiento automático del habla (ASR) derivado de Whisper small, destilado para serbio y exportado al formato sherpa-onnx con cuantización int8. Lo publica el autor `wozymandias` a partir del modelo base `rawmind/whisper-small-sr-distill-v3`, y está pensado para ejecutarse en dispositivos Android sin conexión.

El modelo resuelve la transcripción de voz en serbio (y parcialmente croata y bosnio) en un entorno offline: la aplicación VIdim / ВИдим lo descarga en el teléfono y reconoce preguntas habladas localmente, sin enviar audio a servidores. Su relevancia radica en que ofrece una alternativa ligera (~0,4 GB en int8) para ASR en lenguas eslavas del sur, con una tasa de error de palabra (WER) del 19,8 % en FLEURS serbio, frente al 39,1 % del export general de Whisper small.

Arquitectura Whisper (encoder-decoder transformer) de tamaño small, exportada a ONNX en dos ficheros (`encoder` y `decoder`) cuantizados a int8, con vocabulario en `small-tokens.txt`. Licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer) |
| Parametros totales | No disponible (Whisper small ronda ~244 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | sr (serbio), hr (croata), bs (bosnio) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`small-encoder.int8.onnx`, `small-decoder.int8.onnx`) + `small-tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper small estándar (encoder-decoder transformer con atención, procesado sobre espectrogramas log-Mel de 30 s) que ha sido destilado para serbio en el modelo base `rawmind/whisper-small-sr-distill-v3` (revisión `07561e38857987fd987d8c06541b943d0c9672d4`). El autor de esta ficha no ha reentrenado: ha exportado el modelo base sin cambios al formato sherpa-onnx y ha aplicado cuantización de pesos a int8 mediante la herramienta `tools/asr/export_sr_whisper.py` de VIdim.

No se dispone de detalles sobre el dataset de destilación, número de tokens de entrenamiento ni técnicas de ajuste (RLHF/DPO no aplican a un modelo ASR). La innovación destacable es la conversión a sherpa-onnx ONNX int8, que reduce el tamaño del repositorio a 0,4 GB y permite inferencia en CPU de dispositivos móviles Android sin conexión.

## Capacidades

- Reconocimiento automático del habla en serbio (y parcialmente croata y bosnio).
- Transcripción offline en dispositivo, sin envío de audio a servidores.
- Ejecución en Android mediante sherpa-onnx (runtime C++/ONNX).
- Procesamiento de audio en ventanas de 30 s (característica de Whisper small).
- No incluye tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada a las lenguas eslavas del sur indicadas; el inglés es ligeramente peor que en el modelo general de Whisper small, según la model card.

## Casos de uso

- Accesibilidad para personas ciegas o con baja visión: VIdim integra este modelo para reconocer preguntas habladas en serbio en el propio teléfono, sin enviar audio a la nube, lo que preserva la privacidad del usuario.
- Aplicaciones Android offline de dictado o notas de voz en serbio: el modelo cabe en 0,4 GB y se ejecuta en CPU, por lo que puede distribuirse con la app y usarse sin conexión.
- Transcripción local de grabaciones en serbio en dispositivos con recursos limitados: al estar cuantizado a int8, reduce el consumo de memoria y almacenamiento frente al modelo en punto flotante.
- Subtitulado o indexación de audio en serbio en pipelines locales: puede integrarse en un flujo que procese ficheros de audio y genere transcripciones para búsqueda.
- Asistentes de voz en serbio para kioscos o dispositivos empotrados: el runtime sherpa-onnx permite desplegar el modelo en entornos sin GPU.
- Evaluación comparativa de ASR en lenguas eslavas del sur: sirve como referencia para medir mejoras de destilación frente al Whisper small general (19,8 % vs 39,1 % de WER en FLEURS serbio).

## Benchmarks y rendimiento

| Modelo / formato | WER FLEURS serbio (25 frases) |
|---|---|
| whisper-small-sr-sherpa-onnx-int8 | 19,8 % |
| Whisper small general (export sherpa-onnx) | 39,1 % |

Datos medidos el 2026-12-02 con `tools/asr/sr_whisper_eval.py` de VIdim. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,4 GB; en int8 el encoder (112 MB) y el decoder (262 MB) caben en memoria de dispositivos móviles, aunque no se especifica el pico de RAM en ejecución.
- GPU recomendadas: no aplica; el modelo está orientado a CPU y a sherpa-onnx en Android.
- Cabe en GPU consumer y en dispositivos móviles: sí, por tamaño; no se detallan modelos concretos.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-sr-sherpa-onnx-int8 | Whisper small (no confirmado) | No disponible (ventana 30 s) | WER 19,8 % FLEURS serbio (int8) | CC BY-SA 4.0 | Hugging Face (ONNX int8) |
| Whisper small general (sherpa-onnx) | Whisper small | Ventana 30 s | WER 39,1 % FLEURS serbio | MIT (OpenAI Whisper) | sherpa-onnx / Hugging Face |
| rawmind/whisper-small-sr-distill-v3 | Whisper small | Ventana 30 s | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos ASR en serbio para comparar en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento en inglés ligeramente peor que el Whisper small general; el autor lo usa solo para serbio.
- Evaluación basada en solo 25 frases de FLEURS serbio; la muestra es pequeña y puede no reflejar el rendimiento en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos de silencio o ruido; no se documenta mitigación específica.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir derivados bajo la misma licencia (copyleft).
- El modelo está orientado a Android/sherpa-onnx; su uso en otros runtimes requiere conversión adicional.
- No se documentan limitaciones de contexto o idioma más allá de los idiomas listados.

## Enlaces

- Hugging Face: https://huggingface.co/wozymandias/whisper-small-sr-sherpa-onnx-int8
- Modelo base: https://huggingface.co/rawmind/whisper-small-sr-distill-v3
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- OpenAI Whisper (modelo original): https://github.com/openai/whisper
