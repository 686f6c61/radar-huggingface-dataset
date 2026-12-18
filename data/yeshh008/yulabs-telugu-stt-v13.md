# yeshh008/yulabs-telugu-stt-v13

## Resumen

YuLabs Telugu STT v13 es un checkpoint intermedio de un modelo de reconocimiento automático del habla (ASR) en telugu, desarrollado por el usuario yeshh008 bajo el paraguas de YuLabs. Se trata de un ajuste fino (fine-tuning) de `openai/whisper-large-v3-turbo`, la variante destilada y acelerada de la familia Whisper de OpenAI, orientado exclusivamente al idioma telugu (codigo `te`).

El modelo resuelve la transcripcion de audio en telugu a texto, un idioma con recursos limitados en comparacion con el ingles. Con 808 millones de parametros, se posiciona como una alternativa ligera frente al Whisper large-v3 completo (1.550 millones de parametros), manteniendo la arquitectura encoder-decoder transformer propia de Whisper y reduciendo el coste computacional.

Es relevante ahora porque los modelos ASR genericos suelen tener un rendimiento pobre en idiomas indoarios como el telugu, y este ajuste fino especializado reporta tasas de error de palabra (WER) del 25,42 % en FLEURS y del 28,03 % en IndicVoices. No obstante, el propio autor advierte de que se trata de un checkpoint intermedio y recomienda usar la version final del modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 (aproximadamente 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos, propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`: un transformer encoder-decoder entrenado originalmente por OpenAI para transcripcion y traduccion de voz. La variante "turbo" reduce el numero de capas del decoder respecto a large-v3, lo que rebaja el total de parametros a unos 809 millones y acelera la inferencia, a costa de una ligera perdida de precision en tareas de traduccion.

El ajuste fino se ha realizado sobre datos de telugu. La model card menciona que el checkpoint proviene de un entrenamiento intermedio y que la version final incorpora los conjuntos Vaani y Shrutilipi, dos corpus de voz en idiomas indios. No se especifica el numero total de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (en ASR no son habituales). Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio fine-tuning de Whisper.

## Capacidades

- Transcripcion de voz a texto en telugu (`te`), tarea principal del modelo.
- Reconocimiento de audio de hasta 30 segundos por segmento, limite estandar de Whisper.
- Capacidad multilingue limitada: el modelo esta especializado en telugu y no se garantiza su rendimiento en otros idiomas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio mas alla de la transcripcion.
- No se documenta traduccion de voz a texto en ingles, aunque la arquitectura base la soporta teoricamente.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en telugu: el modelo puede convertir grabaciones de centros de contacto en texto para analisis de calidad, cumplimiento normativo o generacion de resumenes posteriores.
- Subtitulado automatico de contenido audiovisual en telugu: util para plataformas de video que necesitan generar subtitulos en este idioma con un modelo ligero y desplegable en infraestructura propia.
- Actas y notas de reuniones en telugu: transcripcion de reuniones grabadas para equipos que operan en regiones de Andhra Pradesh o Telangana.
- Asistentes de voz en aplicaciones locales: integracion como componente ASR en pipelines de reconocimiento de comandos o dictado por voz en telugu.
- Analisis de encuestas y entrevistas de campo: conversion de audio recogido en estudios sociologicos o de mercado en texto indexable y analizable.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de contenido hablado en telugu.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de adaptacion de dominio o comparativas con otros modelos ajustados en telugu.

## Benchmarks y rendimiento

| Conjunto de prueba | WER (%) |
|---|---|
| FLEURS te test (471 clips) | 25,42 |
| IndicVoices te valid (500 clips) | 28,03 |

Como referencia, la model card indica que la version final del modelo (`yeshh008/yulabs-telugu-stt`) obtiene un WER de 21,62 en FLEURS y de 27,91 en IndicVoices. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp16: aproximadamente 1,6-2 GB para los pesos, mas overhead de activaciones y buffers de audio (en torno a 2-3 GB en total).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB; en 4 bits, alrededor de 0,6 GB (estimaciones tecnicas, no proporcionadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 funcionan sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (Hugging Face), vLLM (soporte ASR limitado), faster-whisper, whisper.cpp, Ollama (via conversiones a GGUF) y TGI en funcion del soporte de Whisper en cada framework.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v13 | 809 M | 30 s por segmento | Telugu | MIT | Hugging Face (checkpoint intermedio) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | Hugging Face |
| YuLabs Telugu STT (version final) | no disponible | 30 s por segmento | Telugu | MIT | Hugging Face |

El modelo se compara directamente con su base `whisper-large-v3-turbo`, del que hereda arquitectura y tamano pero al que supera en telugu gracias al ajuste fino. Frente a `whisper-large-v3` completo, ofrece menor coste computacional a cambio de algo menos de capacidad general. La version final de YuLabs Telugu STT es la alternativa recomendada por el propio autor.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor recomienda explicitamente usar la version final (`yeshh008/yulabs-telugu-stt`) para produccion, ya que esta version tiene peor WER.
- Rendimiento limitado a telugu: no se garantiza su comportamiento en otros idiomas ni en mezcla de idiomas (code-switching), frecuente en contextos reales en India.
- Riesgo de alucinacion en ASR: Whisper puede generar texto inventado en segmentos con silencio, ruido o audio de baja calidad.
- Sesgos: el modelo puede presentar sesgos derivados de los datos de entrenamiento (Vaani, Shrutilipi y los datasets usados en el ajuste), no documentados por el autor.
- Limite de contexto de audio: 30 segundos por segmento, propio de Whisper; audios mas largos requieren segmentacion previa.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (Vaani, Shrutilipi) y del modelo base.
- Sin datos de cuantizacion ni de latencia: no hay informacion publicada sobre rendimiento en produccion ni sobre versiones cuantizadas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v13
- Version final recomendada: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
