# wrkvladimir/just-speak-models

## Resumen

`wrkvladimir/just-speak-models` no es un modelo unico, sino un repositorio de distribucion que empaqueta todos los artefactos que descarga la aplicacion de escritorio Just Speak: reconocimiento automatico del habla (ASR) en 27 idiomas, diarizacion de hablantes, separacion de dos voces simultaneas, extraccion de embeddings de voz, segmentacion de audio y busqueda semantica sobre transcripciones. El repositorio lo mantiene el usuario `wrkvladimir` y su proposito es fijar las versiones exactas de los ficheros con las que se probo la aplicacion, no desarrollar modelos nuevos.

Los componentes principales son checkpoints ASR de terceros convertidos a GGUF y cuantizados: GigaAM Multilingual v2 (E2E RNN-T) para ruso y lenguas de la CEI, Parakeet Unified EN 0.6B para ingles y Parakeet Ultra (post-entrenado por Moondream sobre NVIDIA Parakeet TDT 0.6B v3) para ucraniano y lenguas europeas. El conjunto suma 774.373.787 parametros segun los metadatos del Hub y ocupa 2,1 GB en el repositorio, incluyendo modelos ONNX para diarizacion, separacion y recuperacion de texto.

Su relevancia es de caracter practico: demuestra un patron de despliegue 100 % local (GGUF y ONNX, sin servicio en la nube) para pipelines completos de transcripcion, atribucion de hablantes y busqueda en audio. Al agrupar modelos con licencias heterogeneas, cada fichero conserva su propia licencia, lo que exige auditoria individual antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: ASR E2E RNN-T (GigaAM), TDT/Parakeet (NVIDIA, Parakeet Ultra), diarizacion Nemotron 3, Conv-TasNet (separacion), ReDimNet2-B3 (embeddings de voz), pyannote segmentation 3.0, multilingual-e5-small y mMiniLMv2 cross-encoder (busqueda textual) |
| Parametros totales | 774.373.787 (suma de pesos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio; no se documenta ventana de contexto) |
| Tipos de cuantizacion | GGUF Q6_K, Q5_K_M (con convoluciones puntuales en Q6_K), ONNX en precision original e int8; algunos ficheros comprimidos con zstd |
| Idiomas soportados | 27: ru, en, uk, be, kk, ky, uz, tg, tk, az, hy, ka, ro, tt, ba, de, fr, es, it, pt, nl, pl, sk, sv, fi, bg, hu |
| Licencia | Per-file (MIT, NVIDIA Open Model License, CC BY 4.0, CC BY-SA 4.0, OpenMDW 1.1, Apache-2.0 segun el fichero) |
| Formato de pesos | GGUF, ONNX, ONNX.zst, tokenizer.json.zst |

## Arquitectura y entrenamiento

El repositorio reune checkpoints independientes de distintos autores, cada uno con su arquitectura y su regimen de entrenamiento. GigaAM Multilingual v2 del equipo GigaChat es un modelo ASR E2E RNN-T orientado a ruso y lenguas de la CEI; aqui se distribuye convertido a GGUF y cuantizado a Q6_K conservando las tablas de idioma originales para poder seleccionar la lengua. Parakeet Unified EN 0.6B de NVIDIA cubre ingles y se cuantiza a Q5_K_M con convoluciones puntuales en Q6_K. Parakeet Ultra de Moondream es un post-entrenamiento del checkpoint NVIDIA Parakeet TDT 0.6B v3 orientado a ucraniano y lenguas europeas, distribuido sin modificaciones.

El resto del pipeline lo forman modelos auxiliares: Nemotron 3 Diarization (ONNX, comprimido con zstd) para atribuir segmentos a hablantes; Conv-TasNet Libri2Mix sepclean a 16 kHz para separar dos voces superpuestas; ReDimNet2-B3 de Palabra.ai como extractor de embeddings de voz; pyannote segmentation 3.0 (renombrado) para segmentar audio; y dos modelos de texto (multilingual-e5-small int8 como generador de embeddings y mmarco-mMiniLMv2-L12-H384-v1 int8 como re-ranker) para busqueda semantica sobre transcripciones. El repositorio no documenta tokens de entrenamiento, composicion de datasets, RLHF/DPO ni innovaciones de decodificacion propias; el autor indica explicitamente que solo conserva los ficheros con los que se probo la aplicacion. `manifest.json` incluye tamano y SHA-256 de cada fichero, tambien del contenido desempaquetado de los `.zst`.

## Capacidades

- Reconocimiento automatico del habla en 27 idiomas, repartidos en tres modelos especializados (ruso/CEI, ingles, ucraniano/europeas).
- Diarizacion de hablantes: identificacion de quien habla en cada segmento mediante Nemotron 3 Diarization y pyannote segmentation.
- Separacion de dos voces que hablan a la vez con Conv-TasNet a 16 kHz.
- Extraccion de embeddings de voz para identificacion o comparacion de hablantes (ReDimNet2-B3).
- Busqueda semantica en transcripciones: embeddings int8 con multilingual-e5-small y reordenacion con mMiniLMv2 cross-encoder.
- Ejecucion integra en local y offline, sin llamadas a servicios en la nube.
- Empaquetado para inferencia en CPU/GPU mediante GGUF y ONNX.
- No dispone de generacion de texto generativa, tool calling, modo de razonamiento ni capacidades de vision.

## Casos de uso

- Transcripcion de reuniones multilingues en local: combinar los tres modelos ASR segun el idioma detectado, con diarizacion y separacion de voces para producir actas con atribucion de hablante sin enviar audio a terceros.
- Aplicaciones de notas de voz en escritorio: GigaAM y Parakeet corren sobre GGUF cuantizado (445-640 MB por modelo), lo que permite integrarlos en una app de escritorio ligera sin GPU dedicada.
- Subtitulado offline de video en ingles, ucraniano o alguna de las lenguas europeas cubiertas: Parakeet Unified EN y Parakeet Ultra generan transcripciones y pyannote segmenta por turnos de frase.
- Indexacion y busqueda semantica de archivos de audio: emparejar las transcripciones con multilingual-e5-small y mMiniLMv2 para localizar frases por significado en horas de grabacion.
- Analisis forense o periodistico de grabaciones con varias personas: diarizacion y separacion permiten aislar voces y buscar intervenciones concretas.
- Construccion de corpus etiquetados: el pipeline completo (transcripcion + diarizacion + embedding) sirve para generar conjuntos de datos anotados de audio en los 27 idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los checkpoints ASR cuantizados en GGUF ocupan entre 445,6 MB (Parakeet Unified EN Q5_K_M) y 640,8 MB (GigaAM Multilingual v2 Q6_K); Parakeet Ultra 611,2 MB. Los modelos ONNX auxiliares suman alrededor de 380 MB (incluida la descompresion de los `.zst`).
- GPU recomendadas: tarjetas consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) son suficientes para la inferencia cuantizada; para despliegue con servidor, NVIDIA A10, L4, A100 o H100 si se procesa por lotes.
- CPU: viable en modo CPU/GGUF por la cuantizacion, aunque sin datos de latencia publicados.
- Opciones de despliegue: llama.cpp u otro runtime GGUF para los modelos ASR; ONNX Runtime para diarizacion, separacion, embeddings y re-ranker; ONNX.zst requiere desempaquetado previo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| just-speak-models (conjunto) | 774,4 M | No aplica | 27 | Per-file | GGUF, ONNX |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | No disponible | Multilingue europeo | NVIDIA Open Model License | PyTorch/NeMo (GGUF via terceros) |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s de audio por ventana | ~99 | MIT | PyTorch, CTranslate2, GGML/GGUF |
| GigaAM Multilingual v2 (original) | No disponible | No disponible | Ruso/CEI | MIT | PyTorch/NeMo |

La ventaja diferencial de este repositorio frente a los modelos individuales es la integracion de un pipeline completo (ASR + diarizacion + busqueda) en formatos ligeros, a costa de heredar una licencia distinta por componente.

## Limitaciones y advertencias

- No es un modelo unico: cualquier uso debe hacerse fichero a fichero, y cada uno se rige por su licencia (MIT, NVIDIA Open Model License, OpenMDW 1.1, CC BY 4.0, CC BY-SA 4.0, Apache-2.0). La CC BY-SA 4.0 de Conv-TasNet obliga a compartir modificaciones bajo la misma licencia.
- El autor del repositorio no es el autor de los modelos; el mantenimiento y la vigencia dependen de los repositorios originales.
- Cuantizacion Q5_K_M/Q6_K puede degradar ligeramente la precision del ASR frente a los pesos originales en FP16/BF16.
- El soporte de 27 idiomas es agregado: cada modelo cubre un subconjunto (ruso/CEI, ingles, ucraniano/europeo) y los codigos de lenguas eslavas y turquicas menos representadas pueden tener menor calidad.
- Riesgo de alucinacion en ASR: los modelos seq2seq pueden inventar texto en silencios o audio de baja calidad.
- La diarizacion y separacion requieren umbrales y post-procesado; el repositorio no documenta configuraciones recomendadas.
- Sin resultados de benchmarks publicados en la model card, la calidad debe validarse con datos propios.
- Repositorio con 0 descargas y 0 "likes" en el momento de redaccion; no hay evidencia de adopcion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrkvladimir/just-speak-models
- Ficheros de licencia: https://huggingface.co/wrkvladimir/just-speak-models/tree/main/licenses
- GigaAM Multilingual v2 (GigaChat Team): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Parakeet Unified EN 0.6B (NVIDIA): https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- GGUF de terceros para Parakeet: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Parakeet Ultra (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- ONNX de Nemotron 3 Diarization: https://huggingface.co/altunenes/parakeet-rs
- Conv-TasNet Libri2Mix sepclean 16 kHz: https://huggingface.co/JorisCos/ConvTasNet_Libri2Mix_sepclean_16k
- Conv-TasNet ONNX: https://huggingface.co/welcomyou/convtasnet-libri2mix-16k-onnx
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- ReDimNet2-B3 ONNX: https://huggingface.co/soulmachine/evertranscript-redimnet2-b3-vox2-lm
- pyannote segmentation 3.0: https://huggingface.co/pyannote/segmentation-3.0
- pyannote segmentation 3.0 ONNX: https://huggingface.co/csukuangfj/sherpa-onnx-pyannote-segmentation-3-0
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- multilingual-e5-small ONNX: https://huggingface.co/Xenova/multilingual-e5-small
- mmarco-mMiniLMv2-L12-H384-v1: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
