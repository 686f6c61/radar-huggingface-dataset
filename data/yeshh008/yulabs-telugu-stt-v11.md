# yeshh008/yulabs-telugu-stt-v11

## Resumen

YuLabs Telugu STT v11 es un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, orientado exclusivamente al idioma telugu (codigo `te`). Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, y su proposito es la transcripcion de audio en telugu a texto. El modelo cuenta con 808.878.080 parametros (unos 809 millones) y se distribuye en formato safetensors con un tamano de repositorio de 3,2 GB.

El autor indica explicitamente que este checkpoint no es la version final: recomienda usar `yeshh008/yulabs-telugu-stt` como modelo principal, que obtiene un WER de 21,62 en FLEURS y 27,91 en IndicVoices. Este v11 se entreno a partir de "soup3" (una fusion de checkpoints previos) con datos de IndicVoices y Kathbath y una tasa de aprendizaje de 3e-6.

Su relevancia es limitada pero concreta: cubre el hueco de ASR especializado en telugu, un idioma con mas de 80 millones de hablantes y relativamente poco representado en los modelos multilingues genericos. La licencia MIT facilita su reutilizacion comercial, aunque al ser un checkpoint intermedio conviene evaluar su uso en produccion frente al modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `openai/whisper-large-v3-turbo`, la variante optimizada de Whisper large-v3 que reduce el numero de capas del decodificador para acelerar la inferencia manteniendo la calidad del encoder. Whisper es una arquitectura transformer encoder-decoder entrenada para tareas de reconocimiento del habla, traduccion y deteccion de idioma, con entrada de audio en ventanas de 30 segundos.

El ajuste fino se realizo partiendo de un "soup3", es decir, una combinacion de pesos de checkpoints anteriores del mismo proyecto, con una tasa de aprendizaje de 3e-6. Los datos de entrenamiento citados son IndicVoices y Kathbath, dos corpus de habla indicos que incluyen telugu. No se detalla en la informacion disponible el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo ASR no son habituales). Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste fino.

## Capacidades

- Reconocimiento automatico del habla (ASR) en telugu: transcripcion de audio a texto en escritura telugu.
- Transcripcion de audio en ventanas de hasta 30 segundos, segun el diseno estandar de Whisper.
- Salida de texto con marcas de tiempo opcionales, si se usa la API estandar de Whisper.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales adicionales (vision, audio mas alla del ASR).

## Casos de uso

- Transcripcion de reuniones y llamadas en telugu: el modelo convierte grabaciones de audio en texto plano, util para empresas con equipos o clientes telugu-parlantes que necesiten actas o resumenes.
- Subtitulado de video en telugu: generacion de subtitulos automaticos para contenido audiovisual, aprovechando la salida con marcas de tiempo de la API de Whisper.
- Atencion al cliente por voz: transcripcion de llamadas entrantes en telugu para su posterior analisis, clasificacion o derivacion a agentes humanos.
- Archivado y busqueda de contenido oral: digitalizacion de entrevistas, podcasts o archivos historicos en telugu para hacerlos indexables y buscables.
- Generacion de datos de entrenamiento: transcripcion masiva de audio en telugu para construir corpus de texto destinados a entrenar otros modelos (LLM, TTS, traduccion).
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contextos donde el telugu es la lengua principal.
- Investigacion linguistica: analisis de corpus orales en telugu, con la ventaja de una licencia MIT que permite redistribucion y uso academico sin restricciones.

## Benchmarks y rendimiento

| Conjunto de prueba | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 23,82 |
| IndicVoices te valid (500 clips) | 28,71 |

El modelo final del mismo proyecto (`yeshh008/yulabs-telugu-stt`) obtiene 21,62 en FLEURS y 27,91 en IndicVoices, por lo que este checkpoint v11 es ligeramente inferior en ambos conjuntos. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,2 GB de pesos mas overhead de activaciones, en torno a 4-5 GB.
- En fp16/bf16: unos 1,6 GB de pesos, con un total estimado de 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien A100, H100 o L4 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (Hugging Face), faster-whisper, whisper.cpp, vLLM (soporte experimental para Whisper), TGI y Ollama (si se convierte a GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER telugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v11 (este) | ~809 M | no disponible | 23,82 (FLEURS) | MIT | Hugging Face |
| YuLabs Telugu STT (final) | ~809 M | no disponible | 21,62 (FLEURS) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | no disponible | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | no disponible | MIT | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible. No se dispone de datos de WER en telugu para los modelos base de OpenAI ni para otras alternativas especializadas.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el propio autor recomienda usar `yeshh008/yulabs-telugu-stt` para el mejor rendimiento. No deberia desplegarse en produccion sin evaluar antes el modelo final.
- El WER de 23,82 en FLEURS y 28,71 en IndicVoices implica una tasa de error considerable; en entornos reales con ruido, acentos o vocabulario tecnico el error puede ser mayor.
- Especializado unicamente en telugu: no se garantiza un rendimiento aceptable en otros idiomas, y el modelo puede alucinar texto o mezclar idiomas si se le alimenta con audio en otra lengua.
- Riesgo de alucinacion en ASR: Whisper tiende a generar texto repetitivo o inventado en segmentos de silencio o audio de baja calidad.
- Ventana de contexto limitada a 30 segundos por segmento, segun el diseno estandar de Whisper; audios mas largos requieren segmentacion previa.
- No se documentan sesgos especificos, pero al entrenarse con corpus indicos puede presentar sesgos dialectales o de genero propios de los datos de origen.
- La licencia MIT permite uso comercial sin restricciones, pero al derivar de Whisper large-v3-turbo conviene verificar las condiciones de la licencia del modelo base (tambien MIT).
- No hay informacion sobre cuantizaciones probadas ni sobre el impacto de la cuantizacion en el WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v11
- Modelo final recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
