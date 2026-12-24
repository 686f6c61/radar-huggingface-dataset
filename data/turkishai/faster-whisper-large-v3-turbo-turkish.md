# turkishai/faster-whisper-large-v3-turbo-turkish

## Resumen

`turkishai/faster-whisper-large-v3-turbo-turkish` es un espejo comunitario del modelo de reconocimiento automático del habla (ASR) en turco `vincespeed/faster-whisper-large-v3-turbo-turkish`, una conversión a CTranslate2 del modelo ajustado `selimc/whisper-large-v3-turbo-turkish`. Es decir, se trata de una cadena de tres eslabones: Whisper Large V3 Turbo de OpenAI como base, un fine-tuning sobre Mozilla Common Voice 17.0 para turco y una conversión de pesos a float16 para acelerar la inferencia con la librería `faster-whisper`.

El propósito del modelo es transcribir audio en turco con latencia baja. Whisper Large V3 Turbo reduce la profundidad del decodificador respecto a Large V3, lo que recorta el coste computacional manteniendo la arquitectura encoder-decoder de tipo transformer orientada a tareas de voz. El repositorio ocupa aproximadamente 1,6 GB y publica pesos en formato CTranslate2 (float16), listos para cargar con `faster-whisper`.

Su relevancia radica en que ofrece una vía lista para producción (o para prototipado rápido) de ASR en turco bajo licencia MIT, sin necesidad de reconvertir pesos, y compatible con herramientas del ecosistema como Open WebUI. Al ser un espejo, no añade entrenamiento propio: solo atribución y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | no disponible (el repo declara ~1,6 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s, segun arquitectura base) |
| Tipos de cuantizacion | float16 (unica incluida en el repo) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large V3 Turbo: un encoder y un decodificador de tipo transformer entrenados para tareas de reconocimiento del habla, con la variante "turbo" de OpenAI que reduce el numero de capas del decodificador para mejorar la velocidad de inferencia. La conversión a CTranslate2 transforma los pesos originales a un formato optimizado para ejecucion en CPU y GPU con `faster-whisper`.

El punto de partida del fine-tuning es Whisper Large V3 Turbo, ajustado por `selimc` sobre el conjunto Mozilla Common Voice 17.0 en turco para especializar el reconocimiento en ese idioma. No se dispone en la informacion proporcionada de detalles sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion o ajuste fino posterior. El espejo de Turkish AI no modifica pesos: solo anade atribucion y documentacion de licencia.

## Capacidades

- Transcripcion de audio a texto en turco.
- Decodificacion por segmentos con marcas temporales, mediante la API `transcribe` de `faster-whisper`.
- Inferencia acelerada en CPU y GPU gracias al backend CTranslate2.
- Integracion con proyectos basados en CTranslate2, como Open WebUI.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en turco: el modelo procesa audio en segmentos y devuelve texto con marcas temporales, util para actas automaticas en equipos que trabajan en turco.
- Subtitulado de video en turco: la salida segmentada por timestamps permite generar ficheros de subtitulos directamente.
- Atencion al cliente con analitica de voz: transcripcion de grabaciones para analisis de calidad, clasificacion posterior y extraccion de temas.
- Integracion en asistentes conversacionales: combinado con `faster-whisper` en pipelines de voz a texto dentro de aplicaciones tipo Open WebUI.
- Investigacion en ASR turco: base de partida rapida para experimentos que necesiten un modelo Whisper Turbo afinado al turco sin reconvertir pesos.
- Archivado y busqueda de contenido audiovisual en turco: transcripcion masiva para indexar y hacer buscable material en audio o video.
- Prototipado en entornos con recursos limitados: el formato float16 y CTranslate2 permiten ejecutar inferencia en GPU de consumo o CPU con latencia moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 1,6-2 GB para los pesos en float16; hay que anadir memoria para el audio y los activaciones, por lo que en la practica se recomienda al menos 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090); en servidor, A100, H100 o L4 son suficientes de sobra.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien hay opcion de ejecucion en CPU con CTranslate2.
- Despliegue: `faster-whisper` (backend CTranslate2), integracion con Open WebUI; no aplica vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/faster-whisper-large-v3-turbo-turkish | no disponible (~1,6 GB float16) | ventana de audio Whisper (30 s) | no disponible | MIT | Hugging Face |
| vincespeed/faster-whisper-large-v3-turbo-turkish | no disponible (~1,6 GB float16) | ventana de audio Whisper (30 s) | no disponible | MIT | Hugging Face |
| selimc/whisper-large-v3-turbo-turkish | no disponible | ventana de audio Whisper (30 s) | no disponible | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | ventana de audio Whisper (30 s) | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Es un espejo comunitario: no se han verificado cambios en los pesos, pero conviene citar y priorizar el modelo original `selimc/whisper-large-v3-turbo-turkish` y la conversion de `vincespeed`.
- Especializado solo en turco; el rendimiento en otros idiomas no esta garantizado.
- Alta probabilidad de errores en audio con ruido, acentos marcados, dialectos o solapamiento de voces, como ocurre en modelos ASR de este tipo.
- Riesgo de alucinacion en silencios, musica o audio ininteligible: conviene aplicar filtros de VAD en produccion.
- La licencia MIT permite uso comercial, pero se recomienda mantener la atribucion a los autores originales.
- No hay datos publicados de benchmarks ni de rendimiento medido, por lo que cualquier evaluacion debe realizarse localmente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/faster-whisper-large-v3-turbo-turkish
- Modelo original convertido: https://huggingface.co/vincespeed/faster-whisper-large-v3-turbo-turkish
- Fine-tuning turco: https://huggingface.co/selimc/whisper-large-v3-turbo-turkish
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Open WebUI: https://github.com/open-webui/open-webui
- Licencia MIT: https://opensource.org/license/mit
