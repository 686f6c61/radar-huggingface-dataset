# Sarthakx16/gis-hindi-speech

## Resumen

`Sarthakx16/gis-hindi-speech` es un repositorio de distribucion que empaqueta conversiones de formato de dos modelos de reconocimiento automatico del habla (ASR) de la familia Whisper, especializados en hindi y Hinglish. No se trata de un modelo entrenado desde cero por el autor del repositorio: los pesos originales provienen de `vasista22/whisper-hindi-small` y `vasista22/whisper-hindi-medium`, desarrollados por el Speech Lab (SPRING Lab) del IIT Madras y publicados bajo licencia Apache-2.0.

El proposito del repositorio es servir como backend offline para la aplicacion de escritorio GIS Audio Notes, que transcribe audio en hindi y Hinglish sin conexion a internet. Para ello se ofrecen tres artefactos: una conversion a formato GGML cuantizada a q5_1 del modelo small para whisper.cpp, una conversion a GGML cuantizada a q5_0 del modelo medium orientada a Metal en Apple Silicon, y una exportacion a OpenVINO con pesos int8 del modelo medium para graficas Intel.

La relevancia es practica: facilita el despliegue de ASR en hindi sobre hardware de consumo y sin dependencia de la nube, con tamanos manejables (el repositorio completo ocupa 1,5 GB). Al ser solo conversiones de formato, no aporta mejoras de precision respecto a los modelos base, pero reduce la barrera de integracion en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), variantes small y medium |
| Parametros totales | no disponible (Whisper small ~244 M; Whisper medium ~769 M, segun la familia base; el repositorio no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | q5_1 (small, GGML), q5_0 (medium, GGML), int8 (medium, OpenVINO) |
| Idiomas soportados | hindi (hi), ingles (en); orientado a Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (.bin) y OpenVINO (carpeta de modelo) |

## Arquitectura y entrenamiento

Los modelos subyacentes son instancias de Whisper, una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla y traduccion de voz, que opera sobre espectrogramas Mel de audio en ventanas de 30 segundos. Las variantes incluidas corresponden a los tamanos small y medium de la familia, ajustadas por el SPRING Lab del IIT Madras para hindi.

Este repositorio no aporta entrenamiento nuevo ni ajuste fino adicional: el autor indica explicitamente que no se han modificado los pesos mas alla de las conversiones de formato y la cuantizacion. Las conversiones se realizaron con `convert-h5-to-ggml.py` de whisper.cpp (seguido de cuantizacion a q5_1 y q5_0) y con `optimum-cli export openvino --task automatic-speech-recognition-with-past --weight-format int8`. Un detalle tecnico relevante: el `generation_config.json` de la exportacion OpenVINO se tomo de `openai/whisper-medium`, porque el archivo original carecia de tokens de idioma y tarea.

## Capacidades

- Transcripcion de voz a texto en hindi y en ingles, con manejo previsto de habla mixta Hinglish.
- Ejecucion totalmente offline, sin llamadas a servicios externos.
- Inferencia en CPU mediante whisper.cpp (formato GGML) y en graficas Intel mediante OpenVINO con pesos int8.
- Aceleracion en Apple Silicon a traves de Metal con la variante GGML q5_0 del modelo medium.
- Dos niveles de compromiso precision/recursos: variante small (q5_1) para equipos modestos y variante medium (q5_0 / int8) para mayor precision.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Notas de voz offline en escritorio: la aplicacion GIS Audio Notes usa estos artefactos para transcribir grabaciones en hindi sin conexion, gracias a que el formato GGML se ejecuta localmente con whisper.cpp.
- Dictado en entornos sin red: periodistas o investigadores que trabajan en campo pueden transcribir entrevistas en hindi o Hinglish en un portatil sin acceso a internet.
- Despliegue en equipos con grafica Intel: la carpeta OpenVINO con pesos int8 permite inferencia acelerada en iGPU Intel, adecuada para portatiles de oficina.
- Procesamiento por lotes de archivos de audio: integrable en scripts que recorran una carpeta de grabaciones y generen transcripciones, usando la variante small para mayor velocidad.
- Uso en Apple Silicon: la variante medium q5_0 con Metal ofrece mayor precision en Macs, util para transcripcion de reuniones o clases.
- Prototipado de asistentes de voz en hindi: sirve como capa ASR en pipelines locales antes de conectar un modelo de lenguaje, sin coste de API.
- Archivado y busqueda de contenido hablado: transcripcion local de archivos historicos en hindi para indexacion y busqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante small q5_1 (GGML) ronda los cientos de MB y puede ejecutarse en CPU; la variante medium q5_0 ocupa aproximadamente 1 GB en disco, con requisitos de memoria en el orden de 1-2 GB durante la inferencia; la exportacion OpenVINO int8 del medium es similar en tamano. El repositorio completo ocupa 1,5 GB.
- GPU recomendadas: graficas Intel integradas o dedicadas para la ruta OpenVINO; GPU Apple (Metal) para la variante medium q5_0; cualquier CPU moderna para whisper.cpp.
- Cabe en GPU de consumo: si, en equipos con iGPU Intel o Apple Silicon; tambien en CPU sin GPU dedicada.
- Opciones de despliegue: whisper.cpp (formato GGML), OpenVINO Runtime (carpeta ov-hindi-medium), y potencialmente herramientas compatibles con GGML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sarthakx16/gis-hindi-speech | small y medium (Whisper) | hi, en | GGML, OpenVINO | Apache-2.0 | Solo conversiones de formato; sin benchmarks propios |
| vasista22/whisper-hindi-small | ~244 M (Whisper small) | hi, en | safetensors (transformers) | Apache-2.0 | Modelo base del que deriva la variante small |
| vasista22/whisper-hindi-medium | ~769 M (Whisper medium) | hi, en | safetensors (transformers) | Apache-2.0 | Modelo base del que deriva la variante medium |
| openai/whisper-medium | ~769 M | multilingue | safetensors, GGML, etc. | MIT | Modelo general de referencia; menor especializacion en hindi |

## Limitaciones y advertencias

- No es un modelo nuevo: la precision depende integramente de los modelos base de vasista22; no hay mejoras propias.
- La cuantizacion q5_1, q5_0 e int8 introduce perdida de precision respecto a los pesos originales en fp16/fp32.
- El `generation_config.json` de la exportacion OpenVINO se sustituyo por el de `openai/whisper-medium`; conviene verificar el comportamiento de deteccion de idioma y tarea en produccion.
- Cobertura limitada a hindi e ingles; el rendimiento en otros idiomas o en Hinglish muy code-switched no esta documentado.
- No se han publicado evaluaciones (WER u otras metricas) para estas conversiones concretas.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no soportada.
- Sin descargas ni likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion a los autores originales (SPRING Lab, IIT Madras) y a OpenAI por la arquitectura Whisper.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sarthakx16/gis-hindi-speech
- Modelo base small: https://huggingface.co/vasista22/whisper-hindi-small
- Modelo base medium: https://huggingface.co/vasista22/whisper-hindi-medium
- whisper.cpp (conversion y runtime GGML): https://github.com/ggerganov/whisper.cpp
- OpenVINO y optimum-cli: https://github.com/openvinotoolkit/openvino
- Modelo de referencia de OpenAI: https://huggingface.co/openai/whisper-medium
