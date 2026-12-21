# shameez/thestage-whisper-large-v3-turbo-ov

## Resumen

TheStage Whisper large-v3-turbo OpenVINO IR (FP16) es una conversion no oficial del modelo de reconocimiento automatico del habla TheStageAI/thewhisper-large-v3-turbo, un fine-tune de TheStage AI sobre el Whisper large-v3-turbo de OpenAI, a formato OpenVINO Intermediate Representation con pesos en FP16. El modelo resuelve la tarea de transcripcion y traduccion de audio a texto y su relevancia radica en que permite ejecutar un modelo de la familia Whisper large en hardware Intel (CPU y GPU integrada) sin necesidad de GPU dedicada, gracias a la optimizacion de OpenVINO.

El repositorio lo mantiene el usuario shameez y no esta afiliado ni respaldado por TheStage AI ni por OpenAI. La conversion se realizo con optimum-intel 1.27.0 y OpenVINO 2026.0.0, e incluye el encoder, un decoder con estado (stateful), tokenizer y detokenizer en formato OpenVINO, ademas de los ficheros de configuracion de Hugging Face. El tamano total del repositorio es de 1,6 GB, con pesos FP16 sin cuantizacion adicional, poda ni reentrenamiento.

Soporta 39 idiomas, entre ellos espanol, ingles, frances, aleman, arabe, chino, japones, hindi y vietnamita, y se distribuye bajo licencia CC-BY-4.0. Es una opcion practica para desplegar transcripcion de audio de alta calidad en entornos con CPU Intel o GPU integrada, sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con decoder stateful) |
| Parametros totales | no disponible (pesos FP16: ~1,27 GB encoder + ~344 MB decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3-turbo: ventana de audio de 30 s por segmento) |
| Tipos de cuantizacion | FP16 (sin cuantizacion adicional en esta conversion) |
| Idiomas soportados | 39 idiomas: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | CC-BY-4.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, la variante turbo de la familia Whisper de OpenAI, que reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad de transcripcion. Sobre esa base, TheStage AI aplico un fine-tune cuyo detalle de datos de entrenamiento, numero de tokens y tecnicas de alineamiento (RLHF/DPO) no se especifica en la informacion disponible. La arquitectura es un transformer encoder-decoder con atencion estandar, sin innovaciones de atencion lineal ni decodificacion especulativa documentadas.

La conversion a OpenVINO se realizo con el comando `optimum-cli export openvino --task automatic-speech-recognition-with-past --weight-format fp16`, usando optimum-intel 1.27.0, transformers 4.55.4, torch 2.8.0+cpu y OpenVINO 2026.0.0. El decoder se exporta como grafo stateful, lo que permite reutilizar el estado de atencion entre pasos de decodificacion. La unica modificacion funcional respecto al modelo fuente es la restauracion de la lista `suppress_tokens` de 88 identificadores procedente de `openai/whisper-large-v3-turbo`, que el fichero original de TheStage AI traia vacia; esta lista bloquea simbolos y comillas sueltas durante la decodificacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 39 idiomas, con deteccion automatica de idioma si no se especifica.
- Transcripcion con marcas de tiempo a nivel de segmento (`return_timestamps=True`).
- Traduccion de audio a texto en ingles (tarea `translate` de Whisper).
- Entrada de audio mono a 16 kHz en rango [-1, 1], cargada con librosa u otra libreria equivalente.
- Ejecucion en CPU y GPU Intel mediante OpenVINO GenAI `WhisperPipeline`.
- Aplicacion automatica de `suppress_tokens` desde `generation_config.json` para evitar simbolos espurios en la salida.
- No dispone de tool calling, modo thinking, vision ni capacidades de agente; es un modelo exclusivamente de audio a texto.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa audio mono a 16 kHz y devuelve texto con marcas de tiempo por segmento, lo que permite generar actas o subtitulos sincronizados en entornos corporativos con CPU Intel.
- Subtitulado de video en multiples idiomas: con 39 idiomas soportados y salida con timestamps, se puede integrar en pipelines de postproduccion para generar ficheros de subtitulos en espanol, ingles, frances, aleman, etc.
- Atencion al cliente con analitica de voz: transcripcion de grabaciones de call center para alimentar sistemas de busqueda, categorizacion o analisis de sentimiento, ejecutandose en servidores sin GPU dedicada.
- Despliegue en edge y dispositivos Intel: al estar en formato OpenVINO IR, puede ejecutarse en mini-PC, portatiles o equipos industriales con CPU Intel o GPU integrada, sin CUDA.
- Traduccion de contenido audiovisual al ingles: la tarea `translate` de Whisper permite convertir audio en otros idiomas a texto en ingles, util para indexacion o documentacion interna.
- Generacion de transcripciones accesibles: conversion de podcasts, clases o entrevistas a texto con marcas de tiempo para cumplir requisitos de accesibilidad.
- Prototipado rapido con OpenVINO GenAI: la API `WhisperPipeline` permite integrar el modelo en pocas lineas de Python, adecuado para pruebas de concepto y demos en entornos Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos FP16 suman aproximadamente 1,62 GB (1,27 GB encoder + 344 MB decoder), mas el overhead de runtime de OpenVINO y el buffer de audio; se recomienda al menos 2-3 GB de RAM libre en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU Intel y en GPU integrada Intel (segun la model card, `WhisperPipeline` acepta `"CPU"` o `"GPU"`). No se documenta soporte para A100, H100 ni RTX 4090, al estar orientado a OpenVINO.
- Cabe en consumer GPU: si, en GPU integrada Intel; no se menciona compatibilidad con GPUs NVIDIA en esta conversion.
- Opciones de despliegue: OpenVINO GenAI `WhisperPipeline` (probado con OpenVINO GenAI 2026.5.1), OpenVINO runtime directo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TheStage Whisper large-v3-turbo OV (este) | no disponible (~1,6 GB FP16) | 30 s por segmento | 39 | CC-BY-4.0 | OpenVINO IR |
| openai/whisper-large-v3-turbo | 809 M (turbo) | 30 s por segmento | 99 | MIT | safetensors |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | 30 s por segmento | 39 | CC-BY-4.0 | safetensors |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | 99 | MIT | safetensors |

La diferencia principal frente a los modelos originales es el formato: esta conversion esta optimizada para OpenVINO y hardware Intel, mientras que los checkpoints de OpenAI y TheStage AI se distribuyen en safetensors para PyTorch/CUDA. El numero de idiomas de esta conversion (39) es inferior al de Whisper large-v3-turbo original (99), segun los metadatos del repositorio.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por TheStage AI ni por OpenAI; el mantenimiento depende de un unico autor.
- Solo FP16: no se ofrece cuantizacion INT8/INT4 en este repositorio, por lo que el tamano en disco y en memoria es mayor que en variantes cuantizadas.
- Sin benchmarks publicados: no hay datos de WER ni comparativas de rendimiento en la informacion disponible.
- Dependencia de OpenVINO: no es directamente usable con PyTorch, vLLM, llama.cpp ni Ollama; requiere OpenVINO y OpenVINO GenAI.
- Cobertura de idiomas reducida a 39 frente a los 99 del Whisper original; puede afectar a idiomas minoritarios.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios largos o musica; la lista `suppress_tokens` mitiga simbolos espurios pero no elimina el riesgo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar autor y licencia.
- El decoder es stateful y depende de `generation_config.json`; modificar ese fichero puede alterar el comportamiento de supresion de tokens.
- No se documentan sesgos especificos del fine-tune de TheStage AI ni del proceso de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shameez/thestage-whisper-large-v3-turbo-ov
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Whisper large-v3-turbo de OpenAI (referencia de `suppress_tokens`): https://huggingface.co/openai/whisper-large-v3-turbo
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Optimum Intel: https://github.com/huggingface/optimum-intel
