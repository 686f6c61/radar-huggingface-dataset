# shtarty/ivrit-whisper-large-v3-turbo-ct2-int8

## Resumen

ivrit-whisper-large-v3-turbo-ct2-int8 es una conversión a CTranslate2 con cuantización int8 del modelo ivrit-ai/whisper-large-v3-turbo, un ajuste fino en hebreo de Whisper large-v3-turbo desarrollado por ivrit.ai. El autor de esta conversión es shtarty, que la publica para su uso con faster-whisper en una aplicación de dictado local para Windows. El modelo resuelve el problema del reconocimiento automático del habla (ASR) en hebreo con un coste de memoria reducido a la mitad respecto a la versión fp16.

La relevancia de esta ficha radica en su empaquetado: pasa de 1,6 GB (fp16) a 0,8 GB en disco y requiere aproximadamente 1,2 GB de VRAM en GPU NVIDIA con el tipo de cómputo int8_float16. Esto lo hace viable en GPUs de consumo modestas y en entornos donde el espacio o la memoria son limitados, manteniendo, según el autor, una transcripción equivalente al modelo fp16 en pruebas de dictado en hebreo.

Se trata de un modelo especializado en un único idioma (hebreo), con licencia Apache 2.0, distribuido exclusivamente en formato CTranslate2 y pensado para el ecosistema faster-whisper. No es un modelo entrenado desde cero, sino una conversión de pesos del ajuste fino de ivrit.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (el modelo base es Whisper large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | int8, int8_float16 (CTranslate2) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (directorio con model.bin, config.json, tokenizer.json, preprocessor_config.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3-turbo, un transformer encoder-decoder con atención estándar y decodificación autorregresiva, diseñado para transcripción y traducción de voz. El modelo base fue ajustado fino en hebreo por ivrit.ai sobre el checkpoint original de OpenAI; esta publicación no añade entrenamiento, sino una conversión de pesos mediante CTranslate2 4.7.1 con cuantización int8_float16, copiando además tokenizer.json y preprocessor_config.json.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el ajuste fino de ivrit.ai. La innovación técnica de esta publicación es exclusivamente de despliegue: la cuantización int8 reduce el tamaño a 0,8 GB y el consumo de VRAM a unos 1,2 GB con int8_float16, y el autor indica que en sus pruebas de dictado en hebreo el texto coincide con el del modelo fp16 convertido a CTranslate2.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo, con transcripción de audio a texto.
- Ejecución eficiente mediante faster-whisper y CTranslate2, con tipos de cómputo int8 e int8_float16.
- Compatible con GPU NVIDIA; el autor indica que en GTX 10xx debe usarse compute_type="int8".
- Detección de idioma poco fiable en este ajuste fino: se recomienda detectar el idioma con un modelo Whisper base y forzar language="he".
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Dictado local en Windows: el modelo está pensado para una aplicación push-to-talk de dictado; su tamaño de 0,8 GB y sus ~1,2 GB de VRAM permiten ejecutarlo en segundo plano en equipos de consumo sin desplazar otros procesos.
- Transcripción de reuniones en hebreo: con faster-whisper se pueden procesar grabaciones por segmentos de 30 s y generar actas o resúmenes posteriores, forzando language="he" para evitar errores de detección.
- Subtitulado de vídeo en hebreo: la salida por segmentos con marcas temporales de Whisper permite generar ficheros de subtítulos para contenido audiovisual en hebreo.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones (entrevistas, podcasts, notas de voz) para indexarlas y hacerlas buscables por texto.
- Asistentes de voz en hebreo: integración como etapa ASR en un pipeline que alimente un LLM o un sistema de comandos, aprovechando la baja latencia de la cuantización int8 en GPU.
- Despliegue en hardware limitado: en GPUs GTX 10xx o entornos con poca VRAM, el tipo int8 permite ejecutar un modelo large-v3-turbo donde la versión fp16 no cabría con holgura.
- Transcripción en entornos sin conectividad: al ser un modelo local y ligero, encaja en aplicaciones de escritorio que procesan audio sensible sin enviarlo a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo señala que, en sus pruebas de dictado en hebreo, la transcripción coincidió con la del modelo fp16 convertido a CTranslate2 (ivrit-ai/whisper-large-v3-turbo-ct2), sin aportar métricas como WER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en GPU NVIDIA con compute_type="int8_float16"; en GTX 10xx se indica compute_type="int8".
- Tamaño en disco: 0,8 GB (frente a 1,6 GB del modelo fp16 convertido).
- GPU recomendadas: cualquier GPU NVIDIA compatible con CTranslate2; el autor menciona explícitamente las GTX 10xx para el modo int8. No se detallan modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: sí, cabe en GPUs de consumo por su bajo consumo de VRAM; el autor lo usa en una aplicación de escritorio para Windows.
- Opciones de despliegue: faster-whisper con CTranslate2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de velocidad ni de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| shtarty/ivrit-whisper-large-v3-turbo-ct2-int8 | no disponible (base large-v3-turbo) | no disponible (segmentos de 30 s) | he | Apache 2.0 | CTranslate2 int8 | 0,8 GB, ~1,2 GB VRAM |
| ivrit-ai/whisper-large-v3-turbo-ct2 | no disponible (base large-v3-turbo) | no disponible (segmentos de 30 s) | he | Apache 2.0 | CTranslate2 fp16 | 1,6 GB, versión de referencia del autor |
| ivrit-ai/whisper-large-v3-turbo | no disponible (base large-v3-turbo) | no disponible (segmentos de 30 s) | he | Apache 2.0 | safetensors/transformers | Modelo base del ajuste fino |
| openai/whisper-large-v3-turbo | no disponible (large-v3-turbo) | no disponible (segmentos de 30 s) | multilingüe | MIT (según el modelo original de OpenAI) | safetensors/transformers | Sin ajuste específico en hebreo |

No se dispone de datos de rendimiento comparativo (WER u otras métricas) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La detección de idioma de este ajuste fino es poco fiable, igual que en el modelo original; debe forzarse language="he" o detectarse con un modelo Whisper base.
- Modelo monolingüe en la práctica: está especializado en hebreo y no se documenta calidad en otros idiomas.
- Riesgo de alucinación y de errores de transcripción inherente a los modelos Whisper, especialmente en audio con ruido, acentos o solapamientos de habla; no se han publicado evaluaciones cuantitativas.
- No se documentan sesgos específicos; al ser un ajuste fino en hebreo, puede reflejar sesgos presentes en los datos de entrenamiento de ivrit.ai, no detallados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y remite la autoría del entrenamiento a ivrit.ai.
- El formato es exclusivamente CTranslate2; no se distribuyen pesos en safetensors ni GGUF, lo que limita su uso fuera de faster-whisper.
- Repositorio con muy poca tracción (24 descargas, 0 likes) y sin benchmarks públicos; conviene validar la calidad en el dominio concreto antes de usarlo en producción.
- No se especifican requisitos de versión mínima de faster-whisper o CTranslate2 más allá de la conversión realizada con CTranslate2 4.7.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shtarty/ivrit-whisper-large-v3-turbo-ct2-int8
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Versión fp16 convertida a CTranslate2: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ct2
- ivrit.ai: https://www.ivrit.ai
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
