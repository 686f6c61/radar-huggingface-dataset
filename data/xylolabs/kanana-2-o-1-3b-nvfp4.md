# Xylolabs/kanana-2-o-1.3b-NVFP4

## Resumen

kanana-2-o-1.3b-NVFP4 es una cuantizacion NVFP4 del modelo omnimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs. El modelo original entiende texto, imagen y audio, y responde en texto; esta version comprime las 224 proyecciones del decodificador de texto a FP4 con grupos de 16, manteniendo en BF16 los embeddings, los codificadores de vision y audio, las normalizaciones y el plugin de vLLM.

El modelo base suma unos 1,53B de parametros: 1,29B del LLM kanana-2-1.3b-instruct, 98,7M del codificador de vision tiny, 122M del codificador de audio tiny y los proyectores correspondientes. Esta pensado para cargas en coreano e ingles con requisitos de memoria reducidos: el checkpoint ocupa 1,44 GB en un unico shard y puede servirse con 4 GB o mas de VRAM.

Su relevancia practica esta en combinar un modelo any-to-any compacto con cuantizacion de 4 bits compatible con vLLM y SGLang, lo que permite desplegar transcripcion, comprension de documentos y tool calling por voz en GPU de gama media o en Blackwell con aceleracion W4A4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + codificador de vision + codificador de audio con proyectores), segun el modelo base |
| Parametros totales | 1,53B en el modelo base (1,29B LLM, 98,7M vision, 122M audio, 17,8M proyectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con grupos de 16) en las 224 proyecciones del decodificador de texto; BF16 en embeddings, codificadores, normas y plugin vLLM; W4A4 en Blackwell y W4A16 en Hopper/Ada |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (compressed-tensors), 1,44 GB en un shard; requiere custom_code y plugin vLLM incluido |

## Arquitectura y entrenamiento

El modelo base es un sistema omnimodal compuesto por tres modulos: el LLM kanana-2-1.3b-instruct (1,29B), un codificador de vision tiny (98,7M) con un proyector MLP de fusion de parches 2x2 (6,8M) y un codificador de audio tiny (122M) con un proyector C-Abstractor 1-D (11M). La entrada puede combinar texto, imagen y audio en una misma peticion, y la salida es siempre texto.

La cuantizacion de Xylolabs aplica FP4 con tamano de grupo 16 a las 224 proyecciones del decodificador de texto mediante compressed-tensors. Los codificadores de vision y audio, los embeddings y las normas permanecen en BF16, de modo que la fidelidad de las modalidades no textuales se conserva: la similitud coseno frente a BF16 es de 0,999997 en el codificador de vision y de 1,000000 en el de audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. Kakao publica ademas un modelo borrador dflash2 de unos 259M para decodificacion especulativa y una rama w4a16 oficial.

## Capacidades

- Generacion de texto en coreano e ingles, con chat multiturno.
- Comprension de imagenes y documentos: el modelo responde preguntas sobre fotos o documentos.
- Reconocimiento de voz (ASR) y respuesta a preguntas habladas.
- Transcripcion continua en streaming con emision por bloques de baja latencia.
- Traduccion de voz entre coreano e ingles en tiempo real.
- ASR multihablante: hasta 7 hablantes y 20 minutos de audio con etiquetas de hablante y marcas de tiempo.
- Tool calling por texto y por voz mediante la interfaz estandar `tools` de OpenAI.
- Entrada combinada de texto, imagen y audio en una misma peticion (any-to-any de entrada, salida de texto).
- No se documentan capacidades de generacion de imagen o audio.

## Casos de uso

- Subtitulado y transcripcion en directo: el modo streaming emite texto en bloques mientras llega el audio, adecuado para captioning de baja latencia en coreano o ingles.
- Interpretacion simultanea ko-en: la traduccion de voz integrada permite construir un asistente de interpretacion en tiempo real sin pipeline separado de ASR y traduccion.
- Actas de reuniones multihablante: con soporte de hasta 7 hablantes y 20 minutos por audio, el modelo genera transcripciones etiquetadas con marcas de tiempo utiles para minutas automaticas.
- Asistente por voz con acciones: el tool calling desde peticiones habladas permite activar funciones (calendario, busqueda, control) mediante la interfaz `tools` de OpenAI.
- Comprension de documentos escaneados: al combinar vision y texto, puede responder preguntas sobre facturas, formularios o capturas en coreano e ingles.
- Preguntas habladas sobre imagenes: un usuario graba una pregunta sobre una foto y el modelo responde en texto, util en aplicaciones moviles de accesibilidad.
- Despliegue en GPU de gama media: con 1,44 GB de pesos y 4 GB de VRAM minimos, encaja en entornos con presupuesto de memoria ajustado para inferencia de un modelo multimodal.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,44 GB | 0,032948 | 90,29% | 0,038910 | 91,40% | 0,036432 | 90,36% | 6/7 |
| Xylolabs NVFP4 (W4A4) | 1,44 GB | 0,230693 | 76,44% | 0,198776 | 79,85% | 0,213091 | 77,76% | 6/7 |

Las metricas se midieron en PyTorch contra BF16 sobre WikiText-2, chat y texto bilingue coreano/ingles/codigo fuera de entrenamiento. La similitud coseno de los codificadores frente a BF16 es 0,999997 (vision) y 1,000000 (audio). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM: 4 GB o mas segun la model card; el checkpoint pesa 1,44 GB, por lo que el margen restante cubre activaciones y cache KV.
- GPU recomendadas: NVIDIA Blackwell para el modo W4A4 (aceleracion FP4 nativa); Hopper o Ada para W4A16.
- GPU de consumo: cabe en tarjetas consumer con 4 GB o mas de VRAM; no se detallan modelos concretos.
- Despliegue: vLLM con el plugin incluido en el repositorio (`pip install -e kanana-2-o-1.3b-nvfp4/vllm` y `vllm serve ... --trust-remote-code`); tambien etiquetado para SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-NVFP4 | 1,53B (base) | No disponible | Texto, imagen, audio (salida texto) | kanana-open-license | Hugging Face, 58 descargas |
| kakaocorp/kanana-2-o-1.3b | 1,53B | No disponible | Texto, imagen, audio (salida texto) | kanana-open-license | Hugging Face (modelo base, BF16) |
| kakaocorp/kanana-2-o-1.3b (rama w4a16) | 1,53B | No disponible | Texto, imagen, audio (salida texto) | kanana-open-license | Hugging Face (rama w4a16) |

No se dispone de datos de rendimiento de tareas del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, modalidades, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo cubre coreano e ingles; no se documenta soporte de otros idiomas, incluido el castellano.
- La salida es exclusivamente texto: no genera imagenes ni audio.
- La cuantizacion W4A4 degrada de forma notable la fidelidad frente a W4A16 (top-1 de 76-80% frente a 90-91%); para cargas sensibles a la precision conviene usar W4A16 o BF16.
- La evaluacion de fidelidad se limita a KL y top-1 sobre textos de prueba y una comprobacion de respuestas de 6/7; no hay benchmarks de tareas publicados.
- Riesgo de alucinacion inherente a modelos de 1,3B; no se documentan mitigaciones especificas.
- La licencia kanana-open-license es "other" con terminos propios; es necesario revisar el acuerdo antes de uso comercial.
- Requiere `--trust-remote-code` y el plugin vLLM incluido, lo que anade dependencia de codigo personalizado en produccion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Rama w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama dflash2 (modelo borrador): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio del plugin: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en los tags: arXiv:2605.27984 y arXiv:2604.19782
