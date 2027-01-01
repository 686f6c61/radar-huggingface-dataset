# zeekay/zen-asr-0.6b

## Resumen

Zen ASR 0.6B es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos, compacto y orientado a transcripcion multilingue de baja latencia y agentes de voz en el borde. Lo desarrolla Zen LM, proyecto conjunto de Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, organizacion sin animo de lucro 501(c)(3). Esta ficha corresponde a la variante `zeekay/zen-asr-0.6b`, una edicion de investigacion personal derivada por fine-tuning del modelo maestro `zenlm/zen-asr-0.6b`.

El modelo se distribuye con la libreria `transformers`, en formato `safetensors` y bajo licencia Apache-2.0, lo que facilita su integracion en pipelines de produccion y su uso comercial. Con 938.008.576 parametros y un tamano de repositorio de 1,9 GB, esta disenado para escenarios donde el coste de inferencia y la latencia importan mas que la maxima precision posible. Soporta ingles y chino.

Su relevancia actual radica en la combinacion de tamano reducido (cabe en GPU de consumo), licencia permisiva y etiquetas de despliegue orientadas a "edge" y "low-latency", lo que lo hace candidato para transcripcion en tiempo real, subtitulado y asistentes de voz embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (familia Qwen3 ASR, segun el tag de arquitectura del Hub) |
| Parametros totales | 938.008.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 1,9 GB |
| Modelo base | zenlm/zen-asr-0.6b (relacion: finetune) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la arquitectura `qwen3_asr`, segun el tag de arquitectura declarado en el Hub, y que se ejecuta mediante la libreria `transformers` con pesos en `safetensors`. Se trata de un modelo de reconocimiento automatico del habla de aproximadamente 0,6B parametros nominales (938.008.576 parametros reales en los metadatos del Hub).

La variante `zeekay/zen-asr-0.6b` es un fine-tune del modelo canonico `zenlm/zen-asr-0.6b`, segun la relacion de modelo base declarada. No se dispone de informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detallan el tipo exacto de capas del codificador de audio ni la politica de segmentacion.

## Capacidades

- Reconocimiento automatico del habla en ingles y chino.
- Transcripcion de audio a texto de baja latencia, segun las etiquetas "low-latency" y "edge" del repositorio.
- Integracion con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas temporales a nivel de palabra, tool calling, razonamiento multimodal ni vision en la informacion disponible.
- No se indica soporte de function calling ni de agentes multi-paso.

## Casos de uso

- Transcripcion en tiempo real para subtitulado: el modelo, con 0,6B de parametros y etiquetas de baja latencia, puede alimentar pipelines de subtitulado en directo donde la latencia por tramo de audio es critica.
- Agentes de voz en el borde: su tamano reducido permite desplegarlo en dispositivos con GPU de consumo o SoC con aceleracion, transcribiendo comandos de voz localmente en ingles y chino.
- Notas de reunion y dictado multilingue: transcripcion de audio de reuniones bilingues en/zh con coste de computo bajo por hora de audio.
- Moderacion y analisis de contenido de audio: conversion de grabaciones a texto para clasificacion y busqueda posterior en plataformas en ingles y chino.
- Busqueda por voz en aplicaciones: interfaz de reconocimiento de consultas de voz para apps moviles o web, aprovechando la licencia Apache-2.0 para uso comercial sin restricciones de atribucion adicionales.
- Pipelines de investigacion en ASR: servir como punto de partida de fine-tuning (el propio modelo es un fine-tune) para adaptar el sistema a dominios especificos o nuevos idiomas.
- Transcripcion en servidores con recursos limitados: despliegue en una sola GPU de gama media o en CPU con cuantizacion, donde modelos ASR de varios miles de millones de parametros no serian viables economicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 938.008.576 parametros en FP16 (2 bytes por parametro) se necesitan aproximadamente 1,9 GB de pesos mas memoria para activaciones y buffer de audio, por lo que unos 3-4 GB de VRAM son una estimacion razonable (no publicada por el autor).
- GPU recomendadas: por tamano, cabe en NVIDIA RTX 3060/4060 con 8 GB o superiores, y en GPUs de datacenter como A100 o H100 con margen amplio para lotes grandes.
- Cabe en GPU de consumo: si, en cualquier GPU con >= 6-8 GB de VRAM, y potencialmente en GPUs integradas con cuantizacion (tipos de cuantizacion no disponibles en la documentacion).
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles segun el tag del Hub. No se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento ni referencias a modelos comparables en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| zeekay/zen-asr-0.6b | 938.008.576 | en, zh | Apache-2.0 | Fine-tune de investigacion sobre zenlm/zen-asr-0.6b |
| zenlm/zen-asr-0.6b | no disponible | en, zh (segun modelo derivado) | no disponible en esta ficha | Modelo canonico base |
| Otras alternativas ASR | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se declaran dos idiomas (ingles y chino); el rendimiento en otros idiomas no esta documentado.
- No hay benchmarks publicados, por lo que la calidad de transcripcion (WER) frente a alternativas es desconocida.
- Es una edicion de investigacion personal (`zeekay-edition`) derivada de un modelo canonico; puede divergir en comportamiento del modelo base y carece de garantias de mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.
- Riesgo de errores en audio con ruido, acentos no representados en los datos de entrenamiento o terminologia especializada; no se documentan metricas de robustez.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- No se documentan limites de longitud de audio por llamada ni de contexto, lo que impide planificar el troceado de audio con datos oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-asr-0.6b
- Modelo base: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen ASR (modelo relacionado): https://huggingface.co/zenlm/zen-asr
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Web del proyecto Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog del proyecto: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Web personal del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
