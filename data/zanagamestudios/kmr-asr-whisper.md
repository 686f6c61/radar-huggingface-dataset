# ZanaGameStudios/kmr-asr-whisper

## Resumen

kmr-asr-whisper es un modelo de reconocimiento automatico del habla (ASR) para kurdo kurmanji (kurdo septentrional, codigos `kmr` y `ku`), desarrollado por ZanaGameStudios para su teclado de voz Klavye ya Dengî. Se trata de un fine-tuning de `openai/whisper-base` sobre el split de entrenamiento de Mozilla Common Voice 24.0 en kurmanji (45,2 horas de voz real), distribuido en formato `ggml` cuantizado a `q5_0` para ejecucion offline en telefonos moviles mediante whisper.cpp.

El modelo resuelve un nicho concreto: transcripcion de voz en kurmanji en dispositivos con recursos limitados, sin conexion a red. El archivo pesa 55,3 MB, lo que permite incluirlo dentro de una aplicacion movil y ejecutarlo en CPU. Su relevancia radica en que el kurdo kurmanji esta infrarrepresentado en los modelos ASR multilingues de proposito general, y este modelo ofrece una alternativa ligera y con licencia MIT para ese idioma.

El rendimiento publicado es de 28,5 % WER y 10,3 % CER sobre el split de test oficial de Common Voice 24.0 kurmanji (4.133 clips, 394 hablantes), con decodificacion greedy. Es un modelo de dominio estrecho: frases leidas al estilo Common Voice, no habla espontanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI) |
| Parametros totales | no disponible (el modelo base `openai/whisper-base` tiene ~74 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_0 (ggml) |
| Idiomas soportados | kmr (kurmanji), ku (kurdo) |
| Licencia | MIT |
| Formato de pesos | ggml (`ggml-kmr-base-q5_0-v1.bin`, 55,3 MB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder disenado para transcripcion de audio, y se ha fine-tuneado con Hugging Face Transformers sobre el split de entrenamiento de Common Voice 24.0 kurmanji (45,2 horas de voz real) durante 8 epocas. Posteriormente se convirtio con `convert-h5-to-ggml.py` de whisper.cpp y se cuantizo con `quantize q5_0`.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion practica del modelo no es arquitectonica, sino de despliegue: la cuantizacion q5_0 reduce el peso a 55,3 MB con un coste de aproximadamente +0,8 puntos de WER respecto al modelo PyTorch en f16, lo que lo hace viable en movil. El autor indica que la aplicacion lee un `manifest.json` para localizar el modelo y verificar su SHA-256.

## Capacidades

- Reconocimiento automatico del habla en kurdo kurmanji (transcripcion de audio a texto).
- Ejecucion offline en dispositivos moviles mediante whisper.cpp (runtime C++ sobre CPU).
- Decodificacion greedy con el flag `-l ku` en `whisper-cli`.
- Manejo de las letras propias del kurmanji (ç, ê, î, ş, û) de forma diferenciada.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Teclado de voz en movil (Klavye ya Dengî): el modelo se integra en la app para dictar texto en kurmanji sin conexion, con un archivo de 55,3 MB que cabe en el paquete de la aplicacion y se ejecuta en CPU.
- Transcripcion de notas de voz en kurmanji: conversion de grabaciones cortas en texto para almacenamiento o busqueda, usando whisper.cpp en un servidor pequeno o en el propio dispositivo.
- Accesibilidad para hablantes de kurmanji: dictado de texto para personas con dificultades motoras en aplicaciones que no ofrecen soporte nativo de este idioma.
- Procesamiento por lotes de corpus de voz en kurmanji: transcripcion de grabaciones de dominio leido (estilo Common Voice) para construir datasets de texto o indexar archivos de audio.
- Integracion en pipelines de subtitulado para contenido en kurmanji: generacion de transcripciones preliminares que luego se revisan manualmente, dado el WER de 28,5 % en dominio leido.
- Prototipado de asistentes de voz en kurmanji: uso como componente ASR en un pipeline local con whisper.cpp para validar flujos de voz antes de invertir en modelos mayores.
- Verificacion de calidad de audio en aplicaciones educativas: transcripcion de ejercicios de lectura en kurmanji para comparar con el texto esperado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER | 28,5 % | Common Voice 24.0 kurmanji, split test (4.133 clips, 394 hablantes) |
| CER | 10,3 % | Common Voice 24.0 kurmanji, split test |
| WER | 88,5 % | FLEURS kurmanji-Kobani |
| Penalizacion por cuantizacion | ~+0,8 puntos de WER | respecto al modelo PyTorch f16 |

Las metricas de Common Voice se calculan con texto en minusculas y sin puntuacion, manteniendo distintas las letras ç, ê, î, ş y û. La decodificacion es greedy. El split de test no se uso en entrenamiento.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo q5_0 ocupa 55,3 MB; el consumo en ejecucion con whisper.cpp es del orden de cientos de MB de RAM, aunque no se publica una cifra exacta.
- GPU recomendadas: no se requieren GPU; el modelo esta pensado para CPU en movil.
- Cabe en cualquier GPU consumer y en telefonos moviles, dado su tamano.
- Opciones de despliegue: whisper.cpp (`whisper-cli`), y por extension cualquier runtime compatible con ggml; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER kurmanji | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kmr-asr-whisper (este) | base Whisper (~74 M segun modelo base, no confirmado) | ventana de 30 s (Whisper) | 28,5 % (CV 24.0) | MIT | Hugging Face, ggml |
| openai/whisper-base | ~74 M | ventana de 30 s | no disponible para kurmanji | MIT | Hugging Face |
| whisper-small / medium / large | 244 M / 769 M / 1550 M | ventana de 30 s | no disponible en la informacion | MIT | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada para otros modelos ASR en kurmanji. La comparativa con `openai/whisper-base` es pertinente porque es el modelo base del que parte este fine-tuning, pero no se han publicado sus metricas en kurmanji en la informacion disponible.

## Limitaciones y advertencias

- Dominio estrecho: entrenado y evaluado sobre frases leidas al estilo Common Voice; el habla espontanea, otras variantes dialectales y audio con ruido degradan mucho el rendimiento (FLEURS kurmanji-Kobani alcanza 88,5 % WER).
- Riesgo de alucinacion y errores de transcripcion: con un WER de 28,5 % en su dominio optimo, no es adecuado para transcripcion sin revision en contextos criticos.
- Sesgo de datos: el modelo refleja la distribucion de hablantes y condiciones de grabacion de Common Voice 24.0 kurmanji; puede rendir peor con voces, acentos o edades poco representadas.
- Limitacion de idioma: solo kurmanji/kurdo; no soporta otros dialectos kurdos (sorani, etc.) ni traduccion.
- Licencia MIT en los pesos; los datos de entrenamiento son CC0 1.0 (Mozilla Common Voice). El autor advierte de no intentar identificar a los hablantes.
- Cuantizacion q5_0: introduce una perdida de ~+0,8 puntos de WER frente al modelo f16.
- Sin datos publicados de latencia, throughput ni consumo de memoria en ejecucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de nicho sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ZanaGameStudios/kmr-asr-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice
- Contacto del autor: zanagamestudios@gmail.com
