# Tryll/tinyasr-en-es-it-pt-sherpa-onnx-int8

## Resumen

Tryll/tinyasr-en-es-it-pt-sherpa-onnx-int8 es una conversión a ONNX con cuantización dinámica int8 del checkpoint multilingüe (en, es, it, pt) de TinyASR, un modelo de reconocimiento automático de habla (ASR) publicado por TelegramMessenger. La conversión la realiza el usuario Tryll y no es una versión oficial de TinyASR. El modelo base deriva de la revisión `044d057f...` del repositorio TelegramMessenger/TinyASR, cuyos pesos se exportan con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx (modificado para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7).

El objetivo es ofrecer un paquete ligero (el repositorio ocupa unos 0,1 GB) listo para su uso en el runtime sherpa-onnx en modo offline, orientado a transcripción de voz multilingüe con baja huella de memoria. La cuantización int8 reduce el tamaño de los pesos y acelera la inferencia en CPU, manteniendo el decodificador recurrente en float32.

Su relevancia radica en la portabilidad: al distribuirse como grafos ONNX pequeños (uno por idioma) que comparten un único fichero de pesos externos (`*.weights`), se puede desplegar en entornos sin GPU (móviles, Raspberry Pi, servidores modestos) usando la herramienta de línea de comandos `sherpa-onnx-offline`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la model card (tipos de formato de duración TZF4 y Zipformer TZF7 soportados por el exportador; decodificador recurrente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX Runtime dynamic int8 (decodificador recurrente en float32) |
| Idiomas soportados | en, es, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.weights`), grafos por idioma (encoder/decoder/joiner) + `tokens.txt` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo TinyASR original; solo indica que el exportador de sherpa-onnx maneja dos tipos de formato de salidas de duración (TZF4 y Zipformer TZF7) y que el decodificador es recurrente, ya que se mantiene en float32 tras la cuantización. El paquete distribuido contiene, por cada idioma, tres grafos ONNX (encoder, decoder y joiner), lo que es coherente con un modelo del tipo transducer (RNN-T) o similar que combina un codificador acústico, un predictor/decodificador y una red joiner.

Toda la información sobre el conjunto de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo base no está disponible en la información proporcionada. La exportación se hizo con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, adaptado por Tryll para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7. La cuantización se aplicó con cuantización dinámica int8 de ONNX Runtime, conservando el decodificador recurrente en float32.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en modo offline.
- Soporte multilingüe para inglés (en), español (es), italiano (it) y portugués (pt), eligiendo los ficheros encoder/decoder/joiner correspondientes a cada idioma.
- Decodificación codiciosa (`greedy_search`) en sherpa-onnx.
- Ejecución mediante ONNX Runtime, lo que permite despliegue en CPU sin necesidad de GPU.
- Compartición de los pesos en un único fichero `*.weights` entre los grafos de cada idioma, reduciendo el tamaño total del paquete.
- No se indica soporte de tool calling, vision, audio input adicional o agentes; el modelo es específicamente ASR.

## Casos de uso

- Transcripción offline en dispositivos móviles: el modelo, con cuantización int8 y un repositorio de 0,1 GB, puede integrarse en aplicaciones Android/iOS mediante sherpa-onnx para dictado o subtitulado sin depender de conectividad.
- Subtitulado en tiempo casi real en servidores CPU: usando `sherpa-onnx-offline` o la API C++/Python de sherpa-onnx sobre un único hilo, adecuado para streaming de audio de baja latencia en plataformas de vídeo o videollamadas.
- Sistemas de atención al cliente con transcripción multilingüe: soporta en/es/it/pt, lo que permite transcribir llamadas o mensajes de voz de usuarios en los cuatro idiomas y alimentar un pipeline de análisis de sentimiento o resumen posterior.
- Generación de actas y notas en reuniones: transcripción de grabaciones en los cuatro idiomas soportados con un modelo que cabe en memoria modesta y se ejecuta completamente en local, útil en entornos con requisitos de privacidad.
- Integración en dispositivos IoT y Raspberry Pi: al soportar ONNX Runtime en CPU con cuantización int8, permite transcripción local en asistentes de voz domésticos o kioscos interactivos.
- Investigación y evaluación de ASR multilingüe de bajo coste: sirve como línea base ligera para comparar con modelos más grandes (Whisper, wav2vec2) en tareas multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa aproximadamente 0,1 GB, por lo que el modelo cabe cómodamente en memoria RAM de dispositivos de bajo consumo (por ejemplo, Raspberry Pi 4 con 2-4 GB de RAM o móviles actuales).
- La cuantización int8 de ONNX Runtime está pensada para inferencia en CPU; no requiere GPU.
- En caso de usar GPU, se puede ejecutar con ONNX Runtime sobre CUDA o TensorRT, pero no se proporcionan estimaciones de VRAM.
- Opciones de despliegue: sherpa-onnx (versión posterior a 2.0.4 para soporte de TinyASR), línea de comandos `sherpa-onnx-offline` con los ficheros `encoder.<lang>.onnx`, `decoder.<lang>.onnx`, `joiner.<lang>.onnx` y `tokens.txt`; también la API C++, Python, Kotlin/Java y otras integraciones de sherpa-onnx.
- Latencia y throughput: no disponibles; dependen del hardware y del idioma seleccionado.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables ni cifras de rendimiento del modelo base, por lo que no se puede construir una comparativa fiable. No disponible.

## Limitaciones y advertencias

- Es una conversión no oficial: Tryll no es el autor original de TinyASR, y la model card indica explícitamente que "no es una versión oficial".
- Requiere una versión de sherpa-onnx posterior a 2.0.4 con soporte para TinyASR; versiones anteriores no podrán cargar el modelo.
- Solo admite decodificación greedy; no se documentan técnicas de decodificación con haz (beam search) ni rescoring.
- La model card no reporta métricas de precisión (WER/CER) ni sesgos conocidos del modelo base; el riesgo de alucinación en ASR se traduce en transcripciones incorrectas en audio ruidoso o con acentos fuera del dominio de entrenamiento, pero no cuantificado.
- La cuantización int8 puede degradar ligeramente la precisión respecto al checkpoint original en float32, aunque no se publican medidas de esa degradación.
- La licencia Apache-2.0 proviene del repositorio TinyASR en la revisión indicada; se recomienda revisar el fichero `LICENSE` del repositorio para uso comercial.
- Idiomas soportados limitados a en, es, it y pt; no hay soporte para otros idiomas.
- Al usar pesos externos (`*.weights`), todos los ficheros deben mantenerse en la misma carpeta para que la carga funcione correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-en-es-it-pt-sherpa-onnx-int8
- Repositorio TinyASR (base): https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (revisión indicada): https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/en-es-it-pt/model.safetensors
- sherpa-onnx: no se ha proporcionado enlace directo en la información disponible; se menciona el script `scripts/tiny_asr/export_onnx.py` dentro del proyecto sherpa-onnx.
