# wrkvladimir/just-speak-models

## Resumen

Just Speak models es un repositorio de distribucion que agrupa los ficheros exactos que la aplicacion de escritorio Just Speak descarga para funcionar sin conexion: reconocimiento automatico del habla (ASR) en 29 idiomas, diarizacion de hablantes, separacion de dos voces simultaneas, segmentacion de audio, generacion de embeddings de voz, y busqueda semantica sobre transcripciones (embedding multilingue y reranker cross-encoder). El repositorio lo mantiene el usuario de Hugging Face wrkvladimir y no entrena modelos propios: empaqueta, convierte a GGUF u ONNX, cuantiza y verifica los pesos de terceros con los que se probo la aplicacion.

El pipeline ASR se reparte en dos modelos: GigaAM Multilingual v2 (E2E RNN-T) del equipo GigaChat para ruso y lenguas de la CEI, y Parakeet Ultra de Moondream (post-entrenado sobre NVIDIA parakeet-tdt-0.6b-v3) para ingles, ucraniano y lenguas europeas. La suma de parametros de los pesos publicados en el Hub es de 774.373.787, y el repositorio completo ocupa 2,5 GB.

Su relevancia ahora es practica: demuestra como montar un stack ASR y de analisis de audio 100 % local con formato ONNX y GGUF, cuantizado (Q5_K_M, Q6_K, int8), con licencias heterogeneas por fichero y verificacion de integridad mediante un manifiesto con SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: E2E RNN-T (GigaAM), TDT (Parakeet Ultra), diarizacion neuronal (Nemotron 3), Conv-TasNet, ReDimNet2-B3, segmentacion pyannote, transformers encoder (e5-small y mMiniLMv2 cross-encoder) |
| Parametros totales | 774.373.787 (suma de pesos en el Hub; por fichero: GigaAM Q6_K 640,8 MB, Parakeet Q5_K_M 454,6 MB, Nemotron 3 Diar 158,7 MB, e5-small int8 77,7 MB, reranker int8 73,8 MB, Conv-TasNet 20,2 MB, ReDimNet2-B3 18,0 MB, pyannote 3.0 6,0 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos de audio; la ventana de entrada no se documenta) |
| Tipos de cuantizacion | GGUF Q6_K y Q5_K_M (convoluciones a Q6_K), ONNX int8, ONNX sin cuantizar, compresion zstd |
| Idiomas soportados | 29: ru, en, uk, be, kk, ky, uz, tg, tk, az, hy, ka, ro, tt, ba, de, fr, es, it, pt, nl, pl, cs, sk, hr, sv, fi, bg, hu |
| Licencia | Per-file (MIT, CC BY 4.0, CC BY-SA 4.0, OpenMDW 1.1, Apache-2.0) |
| Formato de pesos | GGUF, ONNX (algunos con zstd) y tokenizer.json |

## Arquitectura y entrenamiento

No hay un unico modelo: es un paquete de componentes especializados. El ASR principal para ruso y lenguas de la CEI es GigaAM Multilingual v2 con arquitectura RNN-T end-to-end, convertido a GGUF Q6_K conservando las tablas de idioma originales para poder seleccionar la lengua. El ASR para ingles, ucraniano y europeo es Parakeet Ultra, un modelo TDT post-entrenado a partir de nvidia/parakeet-tdt-0.6b-v3, cuantizado desde GGUF F32 a Q5_K_M con las convoluciones puntuales a Q6_K.

La capa de analisis usa Nemotron 3 Diarization (NVIDIA) para separar hablantes, Conv-TasNet Libri2Mix sepclean a 16 kHz para separar dos voces solapadas, pyannote segmentation 3.0 (CNRS) para segmentacion y ReDimNet2-B3 (Palabra.ai) para embeddings de voz. La busqueda sobre transcripciones se resuelve con multilingual-e5-small int8 (Microsoft) como embedder y mmarco-mMiniLMv2-L12-H384-v1 int8 como reranker cross-encoder. No se documentan tamanos de dataset, tokens de entrenamiento ni fases de RLHF/DPO en este repositorio: los pesos se toman tal cual de sus autores salvo conversion de formato y cuantizacion.

## Capacidades

- Reconocimiento automatico del habla en 29 idiomas, con cobertura reforzada en ruso y lenguas de la CEI (GigaAM) e ingles, ucraniano y europeo (Parakeet Ultra).
- Diarizacion de hablantes sobre audio grabado.
- Separacion de dos voces simultaneas a 16 kHz (Conv-TasNet).
- Segmentacion de audio para alimentar los modelos ASR.
- Extraccion de embeddings de voz para identificacion y comparacion de hablantes.
- Busqueda semantica en transcripciones con embedding multilingue y reordenamiento por cross-encoder.
- Ejecucion completamente local, sin llamadas a API, pensada para el escritorio del usuario.
- Compresion zstd y verificacion de integridad por SHA-256 de cada fichero en `manifest.json`.

## Casos de uso

- Transcripcion de reuniones en empresas multilingues: el pipeline decide entre GigaAM y Parakeet Ultra segun el idioma, segmenta con pyannote y etiqueta quien habla con Nemotron 3 Diarization, todo en local sin enviar audio a terceros.
- Busqueda semantica sobre archivos de audio grabados: se transcribe, se generan embeddings con multilingual-e5-small y se ordena con el cross-encoder para localizar frases concretas por significado y no por coincidencia literal.
- Herramientas de accesibilidad para ordenador: dictado por voz en lenguas de la CEI y europeas con modelos GGUF cuantizados que caben en portatiles, sin necesidad de GPU dedicada.
- Analisis forense o de entrevistas: la separacion de dos voces simultaneas con Conv-TasNet y la diarizacion permiten aislar interlocutores cuando hay solapamiento.
- Aplicaciones de identificacion de locutor: ReDimNet2-B3 (18 MB) genera embeddings de voz utiles para comparar y agrupar grabaciones.
- Sistemas de transcripcion de contenido audiovisual para subtitulado automatico: Parakeet Ultra cubre ingles, ucraniano y lenguas europeas, y el repo facilita el despliegue en ONNX o GGUF con llama.cpp/sherpa-onnx.
- Investigacion sobre ASR comparado: es un punto de partida reproducible para medir velocidad y precision de cuantizaciones Q5_K_M frente a Q6_K e int8 sobre el mismo audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella total de descarga: 2,5 GB para los 29 modelos; el ASR ruso en Q6_K ocupa 640,8 MB y el ASR europeo en Q5_K_M 454,6 MB.
- VRAM estimada: los modelos ASR en cuantizacion Q5_K_M/Q6_K deberian caber en 1-2 GB de VRAM o RAM; el resto de componentes (diarizacion 158,7 MB, embeddings 77,7 MB) se ejecuta en CPU con comodidad.
- Cabe en GPU de consumo: es un candidato claro para portatiles con CPU moderna, y con margen en RTX 3060, RTX 4060 o superiores; no requiere A100 ni H100.
- Opciones de despliegue: inferencia de GGUF con llama.cpp u otros runners GGUF, y ficheros ONNX con ONNX Runtime o sherpa-onnx (utilizados por el proyecto altunenes/parakeet-rs y csukuangfj/sherpa-onnx). No hay soporte directo en vLLM por tratarse de modelos de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Just Speak models | Bundle ASR + diarizacion + busqueda | 774,4 M (suma de pesos) | 29 | Per-file | Repo HF, GGUF/ONNX |
| GigaAM Multilingual v2 (original) | ASR RNN-T | No disponible | Ruso y CEI | MIT | HF ai-sage/GigaAM-Multilingual-v2 |
| Parakeet Ultra (GGUF) | ASR TDT | 0,6 B (base nvidia parakeet-tdt-0.6b-v3) | Ingles, ucraniano y europeo | CC BY 4.0 | HF moondream/parakeet-ultra y handy-computer |
| Whisper large-v3 | ASR seq2seq | 1,55 B | ~99 idiomas | MIT | HF openai/whisper-large-v3 |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor del repositorio: es un paquete de redistribucion; conviene atribuir adecuadamente a los autores originales.
- Las licencias son heterogeneas y restrictivas en caso de uso comercial mixto: OpenMDW 1.1 para Nemotron 3 Diarization, CC BY-SA 4.0 para Conv-TasNet (con efecto copyleft) y CC BY 4.0 para Parakeet Ultra; hay que revisar cada licencia en `licenses/`.
- Los ficheros pueden recibir actualizaciones en el origen; el repo fija los hashes en `manifest.json`, pero versiones nuevas de tus modelos dependientes pueden invalidar resultados previos.
- Los modelos de ASR se distribuyen cuantizados (Q5_K_M, Q6_K, int8), lo que introduce perdida de precision respecto a los pesos F32 originales.
- El soporte de idiomas efectivo depende del modelo seleccionado: GigaAM cubre ruso y CEI y Parakeet Ultra ingles, ucraniano y europeo, no necesariamente los 29 idiomas en todos los casos.
- No se publican evaluaciones de sesgo, tasas de error (WER) ni resultados en conjuntos de prueba; en produccion hay que medirlos con tu propio audio.
- No hay garantia de mantenimiento continuo ni canal de soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrkvladimir/just-speak-models
- Licencias del repo: https://huggingface.co/wrkvladimir/just-speak-models/tree/main/licenses
- GigaAM Multilingual v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Parakeet Ultra GGUF: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- NVIDIA (origen de parakeet-tdt-0.6b-v3): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- ONNX de parakeet-rs (altunenes): https://huggingface.co/altunenes/parakeet-rs
- Conv-TasNet Libri2Mix sepclean 16 kHz: https://huggingface.co/JorisCos/ConvTasNet_Libri2Mix_sepclean_16k
- Conv-TasNet ONNX: https://huggingface.co/welcomyou/convtasnet-libri2mix-16k-onnx
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- ReDimNet2 ONNX: https://huggingface.co/soulmachine/evertranscript-redimnet2-b3-vox2-lm
- pyannote segmentation 3.0: https://huggingface.co/pyannote/segmentation-3.0
- pyannote seg 3.0 ONNX (sherpa-onnx): https://huggingface.co/csukuangfj/sherpa-onnx-pyannote-segmentation-3-0
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- multilingual-e5-small ONNX: https://huggingface.co/Xenova/multilingual-e5-small
- mmarco-mMiniLMv2-L12-H384-v1: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
