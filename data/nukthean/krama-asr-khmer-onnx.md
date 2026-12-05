# Nukthean/krama-asr-khmer-onnx

## Resumen

Krama Khmer ASR (ONNX INT8) es una versión autónoma cuantizada del modelo de reconocimiento automático de voz en jemer (camboyano) desarrollado por Nukthean. Se distribuye como un paquete ONNX de 358,3 MiB que ejecuta inferencia completamente offline sobre CPU mediante `onnxruntime` y un extractor de log-mel implementado en NumPy puro, sin dependencias de PyTorch, Transformers ni SafeTensors. El modelo base cuenta con 343,4M parámetros y se distribuye bajo licencia Apache-2.0.

La relevancia de esta release radica en su perfil de despliegue: preserva la precisión del modelo original en PyTorch (3,34 % frente a 3,33 % de CER macro con Beam-5) mientras corre hasta 1,76 veces más rápido en CPU de escritorio (0,188 s por clip en mediana con decodificación greedy sobre un Intel Core i5-13400F). Esto lo convierte en una opción práctica para transcripción de jemer en entornos sin GPU, aplicaciones de escritorio y despliegues web del lado del cliente mediante `onnxruntime-web` WASM.

El modelo aborda un nicho concreto: el ASR para jemer, un idioma con recursos limitados y escasa representación en los modelos multilingües comerciales. La arquitectura es encoder-decoder con CTC y un decodificador causal de 3 capas para rescoring conjunto, entrenada sobre un corpus que combina datos propios, FLEURS, OpenSLR42 y varios conjuntos de voz jemer de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con CTC y decodificador causal de 3 capas para rescoring (etiquetada como gemma4 en los tags) |
| Parametros totales | 343,4M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámica (QUInt8) sobre ONNX; el modelo base se distribuye en bfloat16 SafeTensors |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx` 334,5 MiB + `decoder.int8.onnx` 23,9 MiB); el modelo base en SafeTensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder con cabecera CTC, complementada por un decodificador causal de 3 capas que se emplea para rescoring conjunto en la decodificación Beam-5. La release ONNX aplica cuantización dinámica INT8 (QUInt8) sobre los pesos, manteniendo el pipeline de extracción de características log-mel en NumPy puro para eliminar la dependencia de PyTorch. El paquete incluye `config.json`, `vocab.json` y `logmel_params.npz` junto a los dos grafos ONNX.

El entrenamiento se apoyó en una composición de conjuntos de datos que incluye el corpus propio `Nukthean/krama-asr-khmer-corpus`, `Digital-Divide-Data/khmer-speech-dataset`, `NTQAI/nxkmer-tts-450`, `google/fleurs` (configuración km_kh), `Nukthean/fleurs-khmer-cleaned`, `sengtha/iany-khmer-voice`, `seanghay/khmer_grkpp_speech`, `seanghay/khmer_mpwt_speech` y `Nukthean/openslr42-khmer-cleaned`. No se especifican en la información disponible el número total de tokens de audio, la composición exacta por horas ni si hubo etapas de RLHF o DPO.

Como innovación técnica destacable, la release ONNX incluye gestión automática de hilos en CPU: cuando `num_threads=None`, `load_model()` fija `intra_op_num_threads = min(6, max(1, cpu_count // 2))` para evitar contención entre hyperthreads y núcleos híbridos P+E, con una mejora medida de 0,093 s frente a 0,310 s en un i5-13400F. También permite omitir la descarga del decodificador (`load_decoder=False`) cuando solo se necesita decodificación greedy CTC.

## Capacidades

- Reconocimiento automático de voz en jemer con salida de texto, incluyendo puntuación y espaciado según el vocabulario del modelo.
- Decodificación CTC greedy de baja latencia (solo encoder) y decodificación Beam-5 con rescoring mediante decodificador causal de 3 capas para mayor precisión.
- Inferencia completamente offline sobre CPU con `onnxruntime`, sin necesidad de GPU ni de frameworks de deep learning pesados.
- Acepta audio en WAV, FLAC y MP3 a cualquier frecuencia de muestreo; el pipeline interno remuestrea y extrae log-mel.
- Acepta formas de onda en memoria como `np.ndarray` junto con la frecuencia de muestreo, lo que facilita la integración en pipelines de streaming o procesamiento por lotes.
- Soporte de execution providers alternativos de ONNX Runtime mediante el parámetro `providers`, lo que permite aceleración por GPU si se dispone de ella.
- Despliegue en navegador mediante `onnxruntime-web` WASM en la demo estática asociada.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el modelo procesa clips de audio de forma local en CPU, lo que permite transcribir grabaciones completas sin enviar datos a servicios en la nube y sin coste por minuto.
- Subtitulado automático de vídeo para creadores de contenido camboyanos: con 0,188 s por clip en greedy sobre CPU de escritorio, se pueden generar subtítulos para vídeos de varios minutos en un tiempo razonable dentro de un pipeline por lotes.
- Aplicaciones de escritorio y utilidades CLI: el paquete ONNX de 358,3 MiB y sus dependencias mínimas (`onnxruntime`, `numpy`, `soundfile`, `soxr`) permiten empaquetar un transcriptor jemer en herramientas de línea de comandos o aplicaciones de escritorio sin arrastrar PyTorch.
- Despliegue web del lado del cliente: la demo con `onnxruntime-web` WASM demuestra que el modelo puede ejecutarse en el navegador, habilitando transcripción privada sin backend para formularios de voz o notas dictadas.
- Digitalización de archivos de audio institucionales: el modelo está evaluado sobre dominios limpios y conjuntos de múltiples hablantes (CER macro del 3,34 % en 975 clips de 5 dominios), lo que lo hace adecuado para transcribir material de archivo con calidad de grabación controlada.
- Investigación en ASR de bajos recursos: al ser Apache-2.0 y estar disponible en ONNX y PyTorch, sirve como línea base reproducible para experimentos de adaptación de dominio o comparación de técnicas de cuantización en jemer.
- Integración en sistemas de atención al cliente por voz: con latencia de decodificación greedy por debajo de 0,2 s por clip en CPU moderna, puede alimentar un pipeline de reconocimiento en tiempo casi real para enrutamiento o transcripción de llamadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) para la versión ONNX INT8 con Beam-5:

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| FLEURS clean (200) | CER (%) | 6,17 |
| DDD clean (200) | CER (%) | 3,20 |
| iAny unseen (160) | CER (%) | 2,69 |
| 4-Split Human (765) | Macro CER (%) | 4,05 |
| 5-Domain Clean (975) | Macro CER (%) | 3,34 |

Comparación INT8 ONNX frente a PyTorch FP32 declarada por el autor: 3,34 % frente a 3,33 % de CER macro con Beam-5 (delta de 0,00 pp en 8 hablantes no vistos de iAny) y hasta 1,76 veces más rápido en CPU de escritorio. Mediana de 0,188 s por clip con decodificación greedy sobre 975 clips en un Intel Core i5-13400F.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el paquete completo ocupa 358,3 MiB en disco y el consumo de memoria en ejecución es del orden de cientos de MiB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Con `providers` de ONNX Runtime podría ejecutarse en GPU compatibles (CUDA, DirectML, CoreML), pero no hay datos de rendimiento publicados para esos backends.
- CPU: funciona en CPU de escritorio de consumo; el autor reporta 0,188 s por clip en un Intel Core i5-13400F con hilos ajustados automáticamente.
- Cabe en cualquier equipo de consumo: el peso total de 358,3 MiB permite ejecutarlo en portátiles, equipos de gama baja y navegadores.
- Opciones de despliegue: `onnxruntime` en Python (CPU o execution providers alternativos), CLI incluida (`krama_onnx.py`), demo web estática con `onnxruntime-web` WASM, y el repositorio GitHub con app web autoalojable.
- Latencia y throughput: 0,188 s por clip en mediana con greedy en i5-13400F; la decodificación Beam-5 con decodificador añade coste adicional no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (FLEURS km) | Licencia | Formato |
|---|---|---|---|---|---|
| Krama Khmer ASR ONNX INT8 (este) | 343,4M | No disponible | 6,17 % | Apache-2.0 | ONNX INT8 |
| Krama Khmer ASR (base) | 343,4M | No disponible | No disponible (3,33 % macro en corpus propio) | Apache-2.0 | SafeTensors bfloat16 |
| Whisper (variantes multilingües) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos de ASR en jemer comparables directamente. La comparación más fiable es la del propio autor entre la versión ONNX INT8 y el modelo base en PyTorch, que muestra una degradación negligible por cuantización.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en jemer; no soporta otros idiomas ni code-switching, lo que limita su uso en contextos bilingües.
- Los resultados de CER en FLEURS clean (6,17 %) son superiores a los de dominios propios (3,20-4,05 %), lo que sugiere mayor dificultad en audio de fuentes externas o con condiciones acústicas distintas.
- No se han publicado análisis de sesgos por género, edad, dialecto o región; el rendimiento puede degradarse con acentos no representados en el corpus de entrenamiento.
- Riesgo de alucinación inherente a los modelos CTC con decodificador: en audio ruidoso o silencioso puede generar texto plausible no presente en la señal.
- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no hay evaluación independiente publicada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El modelo base se distribuye en bfloat16, lo que requiere `torch>=2.6` y `transformers>=5.22`; la versión ONNX elimina esa dependencia pero no se han publicado métricas de latencia para Beam-5 ni para backends GPU.
- No se especifican la longitud máxima de audio por clip ni el comportamiento con entradas de muy larga duración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nukthean/krama-asr-khmer-onnx
- Modelo base en PyTorch: https://huggingface.co/Nukthean/krama-asr-khmer
- Demo en Space: https://huggingface.co/spaces/Nukthean/krama-asr-khmer-demo
- Repositorio GitHub: https://github.com/NukThean/krama-asr-khmer
- Corpus propio: https://huggingface.co/datasets/Nukthean/krama-asr-khmer-corpus
- Dataset Digital Divide: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset iAny: https://huggingface.co/datasets/sengtha/iany-khmer-voice
- Dataset OpenSLR42 limpio: https://huggingface.co/datasets/Nukthean/openslr42-khmer-cleaned
