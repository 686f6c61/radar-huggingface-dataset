# onnx-community/cohere-transcribe-2.0-nano-ONNX

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos con 450 millones de parametros, desarrollado por Cohere y Cohere Labs. Resuelve la transcripcion de audio a texto en 14 idiomas, anadiendo marcas de tiempo a nivel de palabra, deteccion automatica del idioma hablado y la posibilidad de generar transcripciones literales (verbatim) o limpias (sin muletillas ni repeticiones). Ademas funciona como alineador forzado (forced aligner). Es el hermano pequeno de Cohere Transcribe 2 y, segun la model card, supera en promedio al modelo anterior `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de sus parametros.

La ficha que nos ocupa es la conversion a ONNX realizada por la comunidad `onnx-community`, pensada para ejecutarse en el navegador y en Node mediante Transformers.js. Esto permite integrar ASR directamente en aplicaciones web sin backend de inferencia dedicado. El modelo original usa una arquitectura encoder-decoder basada en Conformer (FastConformer con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm en el encoder, y un decoder Transformer ligero con grouped-query attention).

La relevancia actual radica en su relacion tamano/capacidad: 450M parametros, 14 idiomas, timestamps por palabra y licencia Apache 2.0 la convierten en una opcion atractiva para transcripcion en produccion y despliegue en el borde. La version ONNX anade la ventaja de ejecucion en navegador con cuantizacion q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer ligero) |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, q4, q4f16 (en la version ONNX) |
| Idiomas soportados | 14: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino mandarin, japones, coreano, vietnamita, arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 2.8 GB); el modelo base original en safetensors/PyTorch |
| Entrada | onda de audio -> espectrograma log-Mel; resampleo a 16 kHz, audio multicanal promediado a mono |
| Salida | texto transcrito con timestamps opcionales a nivel de palabra |
| Deteccion de idioma | automatica o fijada manualmente |
| Modos de transcripcion | verbatim (conserva muletillas y repeticiones) o clean |
| Alineacion forzada | si (dos cabezas de temporizacion sobre el encoder) |
| Libreria | transformers.js |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

El encoder es un FastConformer que extrae representaciones acusticas mediante embeddings posicionales rotatorios, normalizacion QK, activaciones SwiGLU y RMSNorm. El decoder es un Transformer ligero con grouped-query attention que genera los tokens de texto. Dos cabezas pequenas sobre el encoder se encargan de temporizar las palabras, lo que habilita tanto los timestamps a nivel de palabra como la alineacion forzada.

El entrenamiento se realizo desde cero con objetivo de entropia cruzada supervisada sobre los tokens de salida. Para las dos cabezas de temporizacion se emplean Bayes-risk CTC y entropia cruzada binaria. La model card no detalla el numero de tokens de audio ni la composicion exacta del dataset, mas alla de los 14 idiomas de entrenamiento. No se menciona RLHF ni DPO, algo esperable en un modelo ASR. La innovacion destacable es la combinacion de deteccion de idioma, modos verbatim/clean y temporizacion por palabra en un unico modelo de 450M parametros.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas (9 europeos, 4 APAC, arabe).
- Deteccion automatica del idioma hablado, o fijacion manual del mismo.
- Marcas de tiempo a nivel de palabra (word timestamps).
- Alineacion forzada (forced alignment) de transcripciones existentes contra el audio.
- Dos modos de salida: verbatim (mantiene muletillas y repeticiones) y clean (las elimina).
- Procesamiento de audio a 16 kHz; resampleo automatico de ficheros y URLs, y conversion a mono de audio multicanal.
- Ejecucion en navegador y Node via Transformers.js con cuantizacion q4/q4f16.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en aplicaciones web sin backend: gracias a la conversion ONNX y Transformers.js, el modelo puede ejecutarse directamente en el navegador del usuario con cuantizacion q4, eliminando el coste de servidores de inferencia y mejorando la privacidad del audio.
- Subtitulado automatico: los timestamps a nivel de palabra permiten generar subtitulos sincronizados (SRT/VTT) para video, con la opcion de modo clean para eliminar muletillas del resultado.
- Alineacion forzada de transcripciones: dado un texto ya transcrito y su audio, el modelo actua como forced aligner para asignar tiempos precisos a cada palabra, util en doblaje, audiodescripcion y busqueda dentro de audio.
- Atencion al cliente y analitica de llamadas: transcripcion de conversaciones telefonicas multi-idioma con deteccion automatica de idioma, alimentando sistemas de analisis de sentimiento o resumen posteriores.
- Generacion de actas y notas de reunion: el modo clean produce transcripciones legibles directamente, adecuadas para resumenes automaticos en herramientas de productividad.
- Accesibilidad: dictado por voz y transcripcion en vivo para usuarios con discapacidad auditiva o motriz, desplegable en el navegador sin infraestructura adicional.
- Indexacion y busqueda de archivos de audio: la combinacion de texto y timestamps permite construir indices buscables sobre archivos de audio y video de archivo.
- Procesamiento por lotes offline: el modelo base es compatible con `transformers` (Python 3.11+) para inferencia offline de alto rendimiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que Cohere Transcribe 2.0 Nano supera en promedio a `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de sus parametros, pero no se aportan cifras de WER ni de otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 450M parametros, en fp32 el modelo ronda los 1,8 GB de pesos, y en q4 aproximadamente 0,5-0,7 GB (estimacion a partir del tamano del repo de 2,8 GB, que incluye varias variantes).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia ser suficiente.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros; no confirmado por el autor.
- Despliegue: Transformers.js (`@huggingface/transformers`) en Node y navegador; el modelo base original via `transformers` (PyTorch). La model card menciona una seccion de serving y alta throughput para el modelo base, pero no detalla las herramientas concretas (vLLM, TGI, etc.).
- Latencia y throughput: no disponibles. La validacion de la conversion ONNX se realizo en CPU con Node; el autor indica que WASM en navegador y WebGPU no han sido validados.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps por palabra | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta ficha, ONNX) | 450M | 14 | si | Apache 2.0 | ONNX (Transformers.js) |
| Cohere Transcribe 2 | no disponible (mayor que Nano) | 14 | si | Apache 2.0 | safetensors/PyTorch |
| cohere-transcribe-03-2026 | aproximadamente 4x Nano (1.800M segun la model card) | 14 | no disponible | Apache 2.0 | safetensors/PyTorch |
| Whisper (familia OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con los modelos de la propia familia Cohere. No se dispone de datos de benchmarks ni de especificaciones de alternativas externas en el material consultado.

## Limitaciones y advertencias

- La validacion de la conversion ONNX se realizo unicamente en CPU con Node; el autor advierte que WASM en navegador y WebGPU no han sido validados.
- La normalizacion de alineacion puede diferir de la implementacion en Python para griego politonico.
- Solo cubre 14 idiomas; no se documenta el rendimiento en idiomas fuera de esa lista.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes.
- Sesgos no documentados en la informacion disponible; al entrenarse en un conjunto limitado de idiomas, el rendimiento puede ser desigual entre ellos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base original por si anaden condiciones adicionales.
- El modelo es exclusivamente ASR; no soporta tool calling, agentes ni otras capacidades de los LLM.
- La version ONNX es una conversion de la comunidad (`onnx-community`), no oficial de Cohere; posibles divergencias con el modelo original.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano mayor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Release anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Transformers.js (`@huggingface/transformers`): https://github.com/huggingface/transformers.js
- Repositorio de transformers (rama main con soporte del modelo): https://github.com/huggingface/transformers
