# Rekody/whisper-large-v3-turbo-kalenjin

## Resumen

Whisper large-v3-turbo Kalenjin es un modelo de reconocimiento automatico del habla (ASR) para el idioma kalenjin, una lengua nilotica hablada principalmente en Kenia. Lo desarrolla Rekody, con Tony Kipkemboi como autor, y parte de `openai/whisper-large-v3-turbo`, al que se aplico un ajuste fino supervisado mediante LoRA (rank 16) sobre habla kalenjin de los dialectos kipsigis y nandi, con posterior fusion del adaptador en los pesos base. El resultado es un checkpoint Whisper convencional que se carga sin necesidad de PEFT.

El modelo resuelve un problema de baja disponibilidad de recursos: el kalenjin apenas cuenta con sistemas ASR publicos de calidad, y Whisper no dispone de token de idioma para el kalenjin. La adaptacion consigue un CER de 0,1959 (0,1629 tras normalizacion ortografica) sobre un conjunto de evaluacion congelado de 198 clips, frente a 0,2170 del mejor ajuste fino previo segun el autor, con una mejora significativa bajo bootstrap emparejado (p = 0,005).

Con 808,9 millones de parametros, un repositorio de 1,6 GB y licencia MIT, es un modelo ligero y desplegable en hardware modesto. Su relevancia actual reside en la combinacion de un modelo base ampliamente soportado por el ecosistema (transformers, whisper.cpp, faster-whisper) con una adaptacion linguistica concreta y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ajuste fino con LoRA fusionado |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por chunk; decodificacion por trozos con solapamiento configurable (receta canonica: 30 s, stride (5, 5)) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el modelo base admite fp16, int8 e int4 en ecosistemas como CTranslate2 y whisper.cpp) |
| Idiomas soportados | Kalenjin (codigo `kln`), dialectos kipsigis y nandi; en inferencia se debe pasar `language="sw"` porque el tokenizador no tiene token de kalenjin |
| Licencia | MIT (el dataset de entrenamiento tiene licencia separada CC-BY-4.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion completa, disenado para transcripcion de audio en ventanas de 30 segundos. El ajuste fino se realizo con LoRA de rango 16 y tasa de aprendizaje 2e-4 sobre el split scripted (locucion leida) del dataset AfriVoices-KE (`Anv-ke/Kalenjin`, CC-BY-4.0, Wanzare et al., 2026). Tras el entrenamiento, el adaptador LoRA se fusiono en los pesos base, de modo que el checkpoint resultante se comporta como un Whisper estandar.

El pipeline de datos incluye aumentacion en linea de velocidad, ruido y ganancia, ademas de SpecAugment. Un detalle tecnico relevante es el uso del token de idioma suajili (`sw`) como sustituto del kalenjin durante el entrenamiento, lo que obliga a replicar esa eleccion en inferencia. La evaluacion se hizo con la receta canonica de decodificacion: chunks de 30 s, stride (5, 5), beam size 5 y temperature fallback. No se documentan en la informacion disponible detalles sobre volumen de horas de audio, numero de pasos de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en kalenjin (kipsigis y nandi) sobre audio de hasta 30 s por chunk, con encadenamiento de chunks para audios largos.
- Reconocimiento robusto ante variaciones de velocidad, ruido y ganancia gracias a la aumentacion aplicada en entrenamiento.
- Manejo de habla leida o guionizada con mayor precision que conversacion espontanea.
- Compatibilidad directa con el pipeline `automatic-speech-recognition` de transformers.
- Ejecucion en CPU, CUDA y Apple Silicon (MPS) segun la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al kalenjin; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de archivos de audio y video en kalenjin para medios de comunicacion locales: el modelo procesa chunks de 30 s con solapamiento de 5 s, lo que permite transcribir programas completos manteniendo coherencia en las fronteras entre segmentos.
- Subtitulado automatico de contenido audiovisual kipsigis y nandi: al cargarse como checkpoint Whisper estandar, se integra en cadenas existentes de generacion de subtitulos basadas en transformers o faster-whisper.
- Digitalizacion de archivos orales y patrimonio linguistico: la aumentacion con ruido y ganancia en entrenamiento lo hace adecuado para grabaciones de campo con calidad variable.
- Investigacion linguistica y documentacion del kalenjin: permite generar transcripciones de corpus orales para analisis fonetico y lexico, con la salvedad de que las puntuaciones estan pendientes de validacion por hablantes nativos.
- Asistentes de voz y servicios publicos en zonas kalenjin-parlantes: transcripcion de consultas ciudadanas o mensajes de voz en aplicaciones de atencion, ejecutando el modelo en CPU o GPU de gama media por su tamano reducido.
- Evaluacion comparativa de ASR de bajos recursos: sirve como referencia reproducible (CER 0,1959 y 0,1629 normalizado sobre 198 clips congelados) para nuevos ajustes finos de Whisper en lenguas niloticas.
- Preetiquetado de datos para entrenamiento: generar transcripciones iniciales que revisores humanos corrigen, acelerando la creacion de corpus etiquetados en kalenjin.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre el conjunto congelado de 198 clips de AfriVoices-KE Kalenjin, con la receta canonica de decodificacion:

| Modelo | CER | CER (normalizado ortograficamente) |
|---|---|---|
| whisper-large-v3-turbo-kalenjin (v1) | 0,1959 | 0,1629 |
| Mejor ajuste fino previo de Whisper para kalenjin | 0,2170 | 0,1848 |

La mejora es significativa bajo un test de bootstrap emparejado con p = 0,005, segun la model card. No se han publicado en la informacion disponible resultados de otros benchmarks (WER, MMLU, HumanEval u otros), que ademas no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: en fp16, aproximadamente 1,6 GB de pesos mas memoria de activaciones y cache de decodificacion; en la practica, entre 2 y 4 GB para inferencia por lotes pequenos. En int8 o int4 el consumo baja por debajo de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para lotes grandes o baja latencia, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en CPU y en Apple Silicon via MPS.
- Opciones de despliegue: pipeline de transformers, vLLM no aplica de forma nativa a ASR Whisper, llama.cpp no soporta Whisper; alternativas habituales son faster-whisper (CTranslate2), whisper.cpp y servidores compatibles con endpoints de transformers (el tag `endpoints_compatible` esta presente).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER kalenjin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-kalenjin | 808,9 M | 30 s por chunk | 0,1959 (0,1629 norm.) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s por chunk | no evaluado en kalenjin (sin token de idioma) | MIT | Hugging Face |
| Mejor ajuste fino previo de Whisper para kalenjin | no disponible | 30 s por chunk | 0,2170 (0,1848 norm.) | no disponible | no disponible |

La comparativa se limita a estos tres referentes porque la informacion proporcionada no incluye otros modelos ASR para kalenjin ni resultados de alternativas como Parakeet-TDT, mencionado en el paper asociado pero sin cifras comparables en esta ficha.

## Limitaciones y advertencias

- Rendimiento notablemente mejor en habla leida o guionizada que en conversacion espontanea o audio social con acento marcado.
- Las puntuaciones de evaluacion estan pendientes de validacion por hablantes nativos, segun reconoce el propio autor.
- Solo cubre los dialectos kipsigis y nandi; otros dialectos del kalenjin no estan representados en los datos de entrenamiento.
- Obliga a pasar `language="sw"` en inferencia; usar otro token de idioma puede degradar la transcripcion de forma impredecible.
- Riesgo de alucinacion propio de Whisper en segmentos con silencio, ruido o audio musical, especialmente con temperature fallback activado.
- Sesgos derivados del dataset AfriVoices-KE: dominio, hablantes y condiciones de grabacion limitados, con posible peor comportamiento fuera de ese dominio.
- Licencia MIT para los pesos, pero el dataset de entrenamiento es CC-BY-4.0 con sus propios terminos de acceso y consentimiento; conviene revisarlos para usos comerciales.
- Modelo de version 1 con solo 6 descargas y 2 likes en el momento de la consulta: ecosistema de validacion externa muy reducido.
- No apto para tareas fuera de ASR (razonamiento, codigo, vision, agentes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rekody/whisper-large-v3-turbo-kalenjin
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Anv-ke/Kalenjin
- Codigo de entrenamiento y evaluacion: https://github.com/rekody/kalenjin-asr
- Paper asociado (Zenodo): https://doi.org/10.5281/zenodo.21764656
- Perfil del autor: https://huggingface.co/Tonykip
