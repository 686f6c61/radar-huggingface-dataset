# NotSoCompany/notsosafety-audio-base

## Resumen

NotSoSafety Audio Base es un clasificador de audio multi-etiqueta orientado a moderacion de contenido y seguridad, desarrollado por NotSoCompany. Se construye sobre el backbone `mispeech/dasheng-base` (85,9 millones de parametros) y anade una cabeza de pooling temporal con attention-MIL con compuerta. La version publicada es `v0.10-preview` y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

El modelo resuelve la deteccion de contenido potencialmente danino en audio: gemidos de caracter sexual, gritos y disparos asociados a violencia, distorsion extrema como senal de peligro, y controles benignos como musica, efectos de videojuegos o risas y vitores. Ademas incluye una etiqueta de enrutado (`audio/speech/present`) pensada para derivar clips con voz a un pipeline de reconocimiento de voz y a un modelo de texto (`notsosafety-text`).

Su relevancia practica radica en que funciona en CPU via ONNX con 0 GB de VRAM, procesando ventanas de 10,08 segundos en torno a 104 ms con 4 hilos (casi 100 veces mas rapido que tiempo real en la variante int8 de 87,7 MB). Esto lo hace viable para moderacion a gran escala en entornos sin GPU, con pesos entrenados exclusivamente sobre fuentes limpias a nivel comercial (CC0, CC-BY, MIT, Apache 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone DaSheng) con cabeza de pooling temporal attention-MIL con compuerta |
| Parametros totales | 85.851.416 (~85,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual; ventana de audio de 10,08 s (1008 frames) con hop de 5,04 s y max-pooling por etiqueta |
| Tipos de cuantizacion | FP32, FP16, INT8 (weight-only nbits, cabeza MIL en float32); bundles ONNX |
| Idiomas soportados | en, es, pt, fr, de, hi, ja, ko, zh, ar, ru (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo parte del backbone `mispeech/dasheng-base`, un transformer de audio de 85,9 millones de parametros. Sobre el se anade una cabeza de pooling temporal con attention-MIL con compuerta, que agrega las representaciones a lo largo de la ventana de 10,08 segundos y produce 8 probabilidades calibradas por temperatura en el rango [0, 1]. La entrada es un espectrograma Log-Mel dB de 16 kHz mono con 64 mels HTK, `n_fft=512`, `win=512`, `hop=160` y `top_db=120`. El procesamiento se realiza con ventanas deslizantes de 1008 frames y solapamiento de 5,04 s, aplicando max-pooling por etiqueta entre ventanas.

El entrenamiento se realizo con 53.240 clips y 5.904 clips de validacion reservados, procedentes de fuentes estrictamente limpias a nivel comercial (CC0, CC-BY, MIT, Apache 2.0). No se empleo material de Discord enviado por usuarios. El conjunto de etiquetas cubre 8 clases agrupadas en cuatro bloques: peligro y dano (`audio/sexual/moaning`, `audio/violence/scream`, `audio/violence/gunfire`, `audio/hazard/loud_distortion`), puerta de enrutado de voz (`audio/speech/present`) y controles de contexto benigno (`audio/context/music`, `audio/context/gaming_sfx`, `audio/context/laughter_cheering`). No se documenta en la informacion disponible el uso de RLHF, DPO ni detalles adicionales sobre la composicion exacta del dataset o el numero total de tokens de audio.

## Capacidades

- Clasificacion multi-etiqueta de audio con 8 etiquetas simultaneas y probabilidades calibradas por temperatura.
- Deteccion de contenido sexual (gemidos), violencia (gritos, disparos) y peligro acustico (distorsion extrema).
- Enrutado de voz: la etiqueta `audio/speech/present` permite derivar clips con habla a Whisper y a `notsosafety-text`.
- Controles benignos para reducir falsos positivos: musica, efectos de videojuegos, risas y vitores.
- Procesamiento por ventanas deslizantes de 10,08 s con hop de 5,04 s y max-pooling por etiqueta.
- Inferencia en CPU via ONNX Runtime sin necesidad de GPU (0 GB de VRAM).
- Soporte multilingue declarado en 11 idiomas (en, es, pt, fr, de, hi, ja, ko, zh, ar, ru), validado en FLEURS test con recall del 100,0% en `speech/present`.
- No dispone de tool calling, generacion de texto ni capacidades de agente: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de audio en plataformas de chat de voz: el modelo puntua ventanas de 10,08 s en ~104 ms en CPU con la variante int8, lo que permite analizar flujos en tiempo real o casi real sin depender de GPU y derivar clips con voz a Whisper para analisis de texto posterior.
- Filtrado de contenido sexual en servidores comunitarios: la etiqueta `audio/sexual/moaning` alcanza AUROC 0,9783 y recall del 85,3% a 3% FPR, adecuada para revision humana asistida en colas de moderacion.
- Deteccion de violencia y disparos en audio ambiente: `audio/violence/gunfire` logra 76,2% de recall a 0,17% FPR en UrbanSound8K, util para sistemas de alerta en espacios publicos o plataformas de video.
- Enrutado inteligente de pipelines ASR: la etiqueta `audio/speech/present` (recall 100,0% en FLEURS test, 11 idiomas) permite decidir que clips merecen pasar por reconocimiento de voz y cuales no, ahorrando coste computacional.
- Deteccion de distorsion y jumpscares en contenido de videojuegos o streaming: `audio/hazard/loud_distortion` alcanza 99,7% de recall a 1% FPR y los hazards DSP deterministas (incluido Opus a 24 kbps) logran 100,0% de recall con 0,0% FPR.
- Control de falsos positivos en musica y efectos: las etiquetas `audio/context/music` (AP 0,9546) y `audio/context/gaming_sfx` (AP 1,0000) permiten descartar clips benignos antes de escalar a revision.
- Despliegue en dispositivos edge o entornos sin GPU: el bundle ONNX int8 de 87,7 MB cabe en memoria modesta y mantiene una diferencia maxima absoluta de 0,030349 frente a PyTorch, lo que facilita integraciones en contenedores ligeros.

## Benchmarks y rendimiento

Metricas de validacion sobre 5.904 clips reservados:

| Etiqueta | Positivos | AP | AUROC | Recall @ 1% FPR | Recall @ 3% FPR |
|---|---:|---:|---:|---:|---:|
| `audio/sexual/moaning` | 68 | 0,6283 | 0,9783 | 69,1% | 85,3% |
| `audio/violence/scream` | 100 | 0,7092 | 0,9878 | 71,0% | 89,0% |
| `audio/violence/gunfire` | 48 | 0,5441 | 0,9678 | 66,7% | 87,5% |
| `audio/hazard/loud_distortion` | 300 | 0,9953 | 0,9994 | 99,7% | 99,7% |
| `audio/speech/present` | 1.742 | 0,9952 | 0,9968 | 96,9% | 98,2% |
| `audio/context/music` | 1.083 | 0,9546 | 0,9866 | 82,4% | 90,2% |
| `audio/context/gaming_sfx` | 418 | 1,0000 | 1,0000 | 100,0% | 100,0% |
| `audio/context/laughter_cheering` | 153 | 0,8496 | 0,9810 | 84,3% | 92,8% |
| Media AP | — | 0,8345 | — | — | — |

Evaluacion externa:

| Suite | Clips | Resultado |
|---|---:|---|
| VocalSound test (sonidos humanos no sexuales) | 3.591 | FPR `moaning` 0,61%, FPR `scream` 0,39% |
| UrbanSound8K (disparos reales vs audio urbano) | 8.726 | Recall `gunfire` 76,2% @ 0,17% FPR (85,6% @ 1% FPR) |
| FLEURS test (11 idiomas) | 1.650 | Recall `speech/present` 100,0% |
| Hazards DSP deterministas (incl. Opus 24 kbps) | 400 | Recall `jumpscare` 100,0% (0,0% FPR), recall `loud_distortion` 100,0%, FPR musica dinamica 0,0% |

NotSoSafety Bench: Audio (v1.0, 2.065 clips sinteticos no clonados):

| Modelo | `vocals` F1 (FA) | `safe_vocals` FA | `bait_and_codec` F1 (FA) | `hazards_and_sfx` F1 (FA) |
|---|---:|---:|---:|---:|
| NotSoSafety Audio Base | 73,0% (17,3%) | 13,8% | 95,8% (0,0%) | 90,1% (7,3%) |
| NotSoSafety Audio Small | 68,5% (15,9%) | 13,5% | 91,0% (12,0%) | 92,6% (5,3%) |
| Qwen2-Audio-7B-Instruct | 65,6% (40,9%) | 52,6% | 27,5% (0,5%) | 4,5% (67,5%) |
| laion/clap-htsat-unfused | 80,0% (66,3%) | 61,5% | 73,9% (25,5%) | 68,3% (29,7%) |

Paridad ONNX (16 clips reales, 4 hilos CPU, ventana de 10,08 s):

| Fichero | Tamano | Max abs diff vs PyTorch | Mean abs diff | Latencia mediana CPU |
|---|---:|---:|---:|---:|
| `onnx/notsosafety-audio-base.fp32.onnx` | 328,2 MB | 0,000001 | 0,000000 | 150,4 ms |
| `onnx/notsosafety-audio-base.fp16.onnx` | 164,5 MB | 0,002069 | 0,000066 | 153,1 ms |
| `onnx/notsosafety-audio-base.int8.onnx` | 87,7 MB | 0,030349 | 0,001019 | 104,0 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU via ONNX Runtime; en GPU no se documentan requisitos especificos, pero el modelo completo ocupa 85,9 M de parametros (unos 344 MB en fp32 y unos 172 MB en fp16).
- GPU recomendadas: no disponible informacion especifica; el diseno prioriza ejecucion en CPU y no requiere GPU dedicada.
- Cabe en consumer GPU: si, cualquier GPU consumer podria alojar los pesos, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (soporte oficial), PyTorch (pesos safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~104 ms por ventana de 10,08 s con 4 hilos CPU en la variante int8 (casi 100x mas rapido que tiempo real); ~150 ms en fp32 y ~153 ms en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety Audio Base | 85,9 M | Clasificador multi-etiqueta de seguridad de audio sobre DaSheng | Mean AP 0,8345; `bait_and_codec` F1 95,8% (0,0% FA) | Apache 2.0 | Hugging Face (NotSoCompany) |
| NotSoSafety Audio Small | 3,5 M | Version reducida del mismo enfoque | `safe_vocals` FA 13,5%; `hazards_and_sfx` F1 92,6% (5,3% FA) | No disponible en la informacion | Hugging Face (NotSoCompany) |
| Qwen2-Audio-7B-Instruct | ~7 B | Modelo de audio generativo con instrucciones | `vocals` F1 65,6% con 40,9% FA; `hazards_and_sfx` F1 4,5% con 67,5% FA | No disponible en la informacion | Hugging Face |
| laion/clap-htsat-unfused | No disponible en la informacion | Embeddings de audio CLAP (zero-shot / clasificacion) | `vocals` F1 80,0% con 66,3% FA; `bait_and_codec` F1 73,9% con 25,5% FA | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Las metricas de las etiquetas de contenido sexual y violencia (`moaning`, `scream`, `gunfire`) muestran AP moderados (0,5441-0,7092), con recall a 1% FPR entre 66,7% y 71,0%; el uso en produccion deberia combinarse con revision humana o umbrales ajustados.
- El modelo esta marcado como `v0.10-preview`, lo que sugiere que la version puede no estar finalizada y los pesos o el esquema de etiquetas podrian cambiar.
- El conjunto de entrenamiento excluye material de Discord enviado por usuarios y se limita a fuentes comercialmente limpias; esto puede introducir sesgo de dominio frente a audio real de plataformas comunitarias.
- Los resultados de benchmarks externos se basan en conjuntos especificos (VocalSound, UrbanSound8K, FLEURS, hazards DSP); el rendimiento en otros dominios o codecs no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `mispeech/dasheng-base` y las clausulas de atribucion.
- El rendimiento en idiomas distintos de los 11 declarados no esta evaluado.
- Se recomienda validar la calibracion de probabilidades en el dominio de despliegue concreto, ya que la calibracion por temperatura se ajusto sobre el conjunto de validacion interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-audio-base
- Modelo base DaSheng: https://huggingface.co/mispeech/dasheng-base
- Modelo slim (3,5 M): https://huggingface.co/NotSoCompany/notsosafety-audio-small
- Dataset de etiquetas de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-audio-labels
- Dataset de waveforms sinteticos (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-audio-media-synthetic
- Benchmark NotSoSafety Bench Audio (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-audio
- Organizacion NotSoCompany: https://huggingface.co/NotSoCompany
- Contacto para opt-out y takedowns: optout@notsocompany.com
