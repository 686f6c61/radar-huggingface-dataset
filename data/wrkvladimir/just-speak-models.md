# wrkvladimir/just-speak-models

## Resumen

`wrkvladimir/just-speak-models` es un repositorio agregado que empaqueta los ficheros exactos que descarga la aplicacion de escritorio Just Speak: un conjunto de modelos de reconocimiento automatico del habla (ASR), diarizacion de hablantes, separacion de voces, embeddings de voz y busqueda semantica de texto, todo ejecutado en local. No es un unico modelo entrenado por un autor, sino una coleccion curada de terceros (GigaChat Team, NVIDIA, Moondream, CNRS, Palabra.ai, sergeyzh, cross-encoder) convertidos a GGUF u ONNX y cuantizados para inferencia en CPU/GPU domestica.

El paquete cubre 29 idiomas (ruso, ingles, ucraniano, bielorruso, kazajo, kirguis, uzbeco, tayiko, turcomano, azeri, armenio, georgiano, rumano, tatar, bashkir y principales lenguas europeas como castellano, aleman, frances, italiano, portugues, neerlandes, polaco, checo, eslovaco, croata, sueco, fines, bulgaro y hungaro). El repo pesa 2,5 GB y declara 774.373.787 parametros en metadatos del Hub, si bien esa cifra agrega pesos de modelos heterogeneos.

Es relevante ahora porque demuestra un patron de distribucion reproducible para pipelines de audio y voz offline: versiones cuantizadas listas para usar, con manifiesto de hashes SHA-256, licencias por fichero y un total de 2,5 GB que cabe en un portatil. En una epoca en la que la mayoria de soluciones de transcripcion son APIs en la nube, este repo ilustra el estado del arte de ASR + diarizacion + busqueda local multisistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: ASR E2E RNN-T (GigaAM Multilingual v2), ASR TDT (Parakeet Ultra), diarizacion ONNX (Nemotron 3), separacion Conv-TasNet, embeddings ReDimNet2-B3, segmentacion pyannote, encoder de busqueda rubert-mini-frida y reranker cross-encoder MiniLM |
| Parametros totales | 774.373.787 (agregado segun metadatos del Hub; cada fichero tiene su propio tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto con ventana definida) |
| Tipos de cuantizacion | GGUF Q6_K, GGUF Q5_K_M (convoluciones Q6_K), ONNX int8 y ONNX float (con compresion zstd en algunos ficheros) |
| Idiomas soportados | 29: ru, en, uk, be, kk, ky, uz, tg, tk, az, hy, ka, ro, tt, ba, de, fr, es, it, pt, nl, pl, cs, sk, hr, sv, fi, bg, hu |
| Licencia | Per-file (MIT, CC BY 4.0, CC BY-SA 4.0, OpenMDW 1.1, Apache-2.0) |
| Formato de pesos | GGUF, ONNX, ONNX + zstd, tokenizer.json + zstd |
| Tamano del repo | 2,5 GB |
| Pipeline declarado | automatic-speech-recognition (mas speaker-diarization) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de cero, sino artefactos derivados de modelos publicos. El componente principal de ASR multilingue para ruso y lenguas de la CEI es **GigaAM Multilingual v2 (E2E RNN-T)**, de GigaChat Team, convertido a GGUF y cuantizado a Q6_K (640,8 MB) conservando las tablas de idioma originales. Para ingles, ucraniano y lenguas europeas se usa **Parakeet Ultra** de Moondream, post-entrenado a partir de `nvidia/parakeet-tdt-0.6b-v3`, cuantizado de F32 a Q5_K_M con convoluciones puntuales en Q6_K (454,6 MB). Ambos son arquitecturas encoder-decoder con decodificacion RNN-T o TDT.

El resto del stack cubre post-procesado y busqueda: **Nemotron 3 Diarization** de NVIDIA (ONNX + zstd, 158,7 MB) para separar hablantes; **Conv-TasNet Libri2Mix sepclean 16 kHz** (20,2 MB) para separar dos voces simultaneas; **ReDimNet2-B3** de Palabra.ai (18 MB) para embeddings de voz (verificacion); **pyannote segmentation 3.0** de CNRS (6 MB) para segmentacion de habla; **rubert-mini-frida** de sergeyzh (35,9 MB ONNX int8) para busqueda semantica de transcripciones; y **mmarco-mMiniLMv2-L12-H384-v1** de cross-encoder (73,8 MB int8) como reranker. No se documenta en el repo informacion de datasets de entrenamiento, tokens vistos ni procesos RLHF/DPO: cada componente conserva la informacion de su model card original.

## Capacidades

- Reconocimiento automatico del habla en 29 idiomas, con enfasis en ruso, lenguas de la CEI y europeas.
- Identificacion y separacion de hablantes (diarizacion) y separacion de dos voces simultaneas a 16 kHz.
- Segmentacion del habla previa a la transcripcion.
- Embeddings de voz para verificacion de locutor.
- Busqueda semantica sobre transcripciones en texto (encoder + reranker).
- Ejecucion completamente offline en el equipo del usuario.
- Soporte de formatos GGUF (para llama.cpp y derivados) y ONNX (para ONNX Runtime), con compresion zstd en algunos ficheros.
- Manifiesto `manifest.json` con tamano y SHA-256 de cada fichero (y del descomprimido en los `.zst`), util para integridad y distribucion.
- No dispone de generacion de texto, razonamiento simbolico, vision, tool calling ni capacidades de agente: es un paquete de procesamiento de audio y busqueda.

## Casos de uso

- **Transcripcion offline de reuniones y entrevistas**: pipeline combinando Parakeet Ultra o GigaAM RNN-T con Nemotron 3 Diarization y pyannote segmentation permite obtener actas con orador identificado sin enviar audio a la nube, algo critico en entornos con datos personales regulados.
- **Analisis de llamadas y atencion al cliente**: la combinacion de ASR en 29 idiomas con Conv-TasNet para separar voces solapadas permite revisar grabaciones de centro de contacto en las que hablante y cliente se pisan.
- **Aplicaciones de escritorio para accesibilidad**: Just Speak en si mismo demuestra el caso; el paquete de 2,5 GB cabe en un portatil y puede distribuirse con una app Electron/Tauri sin depender de APIs externas.
- **Busqueda de contenido audiovisual**: rubert-mini-frida y mmarco-mMiniLMv2 indexan y ordenan transcripciones por significado, util para archivos de podcasts, clases grabadas o repositorios de video.
- **Verificacion de voz en autenticacion secundaria**: ReDimNet2-B3 (18 MB) genera embeddings de locutor que se pueden comparar contra una referencia enrolada en el propio dispositivo.
- **Editoriales y medios de comunicacion**: transcripcion multilingue de entrevistas y ruedas de prensa con importacion directa a editores de subtitulos; el soporte de castellano, catalan no incluido pero si espanol, frances, aleman, italiano y portugues cubre coberturas europeas.
- **Investigacion en sociolinguistica o corpus orales**: la diarizacion y separacion permiten construir turnos de habla etiquetados para estudios cuantitativos sin salida de datos del laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es una distribucion de artefactos cuantizados y no reporta metricas propias de WER, DER ni MRR; para valoraciones se deberia consultar las model cards originales de GigaAM Multilingual v2, Parakeet Ultra, Nemotron 3 Diarization, etc.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los tamanos de fichero (640,8 MB GigaAM Q6_K, 454,6 MB Parakeet Q5_K_M, 158,7 MB Nemotron ONNX) sugieren que cada componente cabe holgadamente en GPU consumer de 4-8 GB; ejecucion en CPU es viable con llama.cpp/ONNX Runtime.
- GPU recomendadas: no hay recomendacion explicita del autor. Por tamano y formato, cualquier RTX con 6-8 GB o superior (RTX 3060, 4060, 4070, 4090) ejecuta los modelos con margen; A100/H100 sobran.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4-6 GB, y en CPU en modo cuantizado.
- Opciones de despliegue: llama.cpp o bindings GGUF para los dos modelos ASR; ONNX Runtime para diarizacion, separacion, segmentacion, embeddings y reranker; whisper.cpp/sherpa-onnx son compatibles con parte del stack segun las fuentes de los ficheros ONNX.
- Latencia y throughput: no disponible. No se publican mediciones.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Cobertura idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| just-speak-models (este repo) | 774M agregados, multiples modelos | 29 | Per-file (MIT, CC BY, CC BY-SA, OpenMDW 1.1, Apache-2.0) | Hugging Face, 2,5 GB |
| Whisper large-v3 | ~1.550M | ~99 | MIT | Hugging Face, formato original |
| NVIDIA Parakeet TDT 0.6B v3 | ~600M | Centrado en ingles y europeas | CC BY 4.0 (via repo derivado) | Hugging Face |
| GigaAM Multilingual v2 (original) | ~240M (referencia upstream, dato no confirmado en la informacion disponible) | Ruso y CEI | MIT | Hugging Face |

El paquete se diferencia de Whisper por su foco en ruso/CEI y por incluir diarizacion, separacion de voces y busqueda semantica en el mismo manifiesto; a cambio, Whisper ofrece cobertura de idiomas mucho mayor y un ecosistema de despliegue mas maduro.

## Limitaciones y advertencias

- **Licencias heterogeneas**: cada fichero conserva su licencia original. Conv-TasNet (CC BY-SA 4.0) impone compartir bajo la misma licencia las obras derivadas; Parakeet Ultra (CC BY 4.0) exige atribucion; Nemotron 3 Diarization usa OpenMDW 1.1 con terminos propios. Antes de uso comercial en producto, es imprescindible revisar `licenses/` porque la etiqueta global del repo es "license:other / per-file".
- **No es un modelo unico**: las cifras de parametros publicadas en el Hub (774M) agregan pesos de modelos de diferentes arquitecturas y propositos; no deben usarse como tamano de un ASR monolito.
- **Sesgos y calidad**: heredados de los datasets de origen (GigaAM entrenado sobre corpus rusos, Parakeet sobre ingles/europeo, rubert-mini-frida y mmarco orientados a ruso/multilingue). El comportamiento en castellano no esta cuantificado en la informacion disponible.
- **Riesgo de alucinacion en ASR**: como toda transcripcion automatica, puede producir texto plausible donde hay ruido o silencio; conviene validar en dominios especificos.
- **Idiomas**: aunque se listan 29, la model card no documenta el WER por idioma; el rendimiento puede variar drasticamente entre ruso, lenguas CEI y las lenguas europeas minoritarias.
- **Distribucion y seguridad**: el repo mantiene hashes SHA-256 por fichero; en produccion, verificar el `manifest.json` tras la descarga evita manipulaciones del binario.
- **Mantenimiento**: el repositorio solo conserva los ficheros exactos probados con la app Just Speak; no hay garantia de actualizaciones alineadas con las upstreams (GigaAM, Parakeet, Nemotron).
- **Modelo actualizado recientemente**: creado el 25-12-2026 y actualizado el 30-12-2026, sin historial largo de estabilidad ni reportes de comunidad (0 likes, 122 descargas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrkvladimir/just-speak-models
- Licencias por fichero: https://huggingface.co/wrkvladimir/just-speak-models/tree/main/licenses
- GigaAM Multilingual v2 (GigaChat Team): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Parakeet Ultra (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- GGUF de Parakeet Ultra: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Nemotron 3 Diarization (NVIDIA): https://huggingface.co/nvidia
- ONNX diarizacion (altunenes/parakeet-rs): https://huggingface.co/altunenes/parakeet-rs
- Conv-TasNet Libri2Mix sepclean 16k: https://huggingface.co/JorisCos/ConvTasNet_Libri2Mix_sepclean_16k
- Conv-TasNet ONNX: https://huggingface.co/welcomyou/convtasnet-libri2mix-16k-onnx
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- ReDimNet2 ONNX (soulmachine): https://huggingface.co/soulmachine/evertranscript-redimnet2-b3-vox2-lm
- pyannote segmentation 3.0 (CNRS): https://huggingface.co/pyannote/segmentation-3.0
- pyannote segmentation 3.0 ONNX (sherpa-onnx): https://huggingface.co/csukuangfj/sherpa-onnx-pyannote-segmentation-3-0
- rubert-mini-frida: https://huggingface.co/sergeyzh/rubert-mini-frida
- mmarco-mMiniLMv2-L12-H384-v1: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
