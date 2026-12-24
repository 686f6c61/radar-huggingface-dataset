# NotSoCompany/notsosafety-audio-base

## Resumen

NotSoSafety audio base es un clasificador multicapa de seguridad de audio publicado por NotSoCompany en su version `v0.10-preview`. Se construye sobre `mispeech/dasheng-base` (85,9 millones de parametros) y anade una cabeza de pooling temporal con atencion con control de compuerta (gated temporal attention-MIL) para tareas de moderacion de contenido. Su proposito es detectar de forma automatica fragmentos de audio con contenido sensible (gemidos de caracter sexual, gritos, disparos, distorsion extrema), distinguir voz humana del resto de senales y aportar etiquetas de contexto benigno (musica, efectos de videojuego, risas y aplausos).

El modelo aborda un problema practico de moderacion en plataformas con audio generado por usuarios: filtrar clips en tiempo casi real sin depender de APIs de terceros ni de GPU dedicada. Gracias a los paquetes ONNX en int8 (87,7 MB) puede ejecutarse en CPU a unos 104 ms por ventana de 10,08 s con 4 hilos, lo que equivale a cerca de 100 veces el tiempo real. La etiqueta `audio/speech/present` actua como puerta de enrutado: los clips que contienen voz se derivan a un ASR (Whisper) y a un clasificador de texto complementario.

La relevancia actual reside en su licencia Apache 2.0, apta para uso comercial, y en un dataset de entrenamiento de 53.240 clips procedente exclusivamente de fuentes compatibles con uso comercial (CC0, CC-BY, MIT, Apache 2.0), sin material enviado por usuarios de Discord. Se distribuye en safetensors y ONNX, con 11 idiomas declarados (en, es, pt, fr, de, hi, ja, ko, zh, ar, ru).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Dasheng (`mispeech/dasheng-base`) con cabeza de pooling temporal attention-MIL con compuerta |
| Parametros totales | 85.851.416 (85,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 10,08 s (1008 tramas) con hop de 5,04 s y max-pooling por etiqueta |
| Tipos de cuantizacion | FP32 (328,2 MB), FP16 (164,5 MB), INT8 weight-only nbits (87,7 MB) en ONNX |
| Idiomas soportados | en, es, pt, fr, de, hi, ja, ko, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo parte del backbone de clasificacion de audio Dasheng en su variante base (85,9 M de parametros) y le superpone una cabeza de agregacion temporal basada en attention-MIL con compuerta. La entrada es un espectrograma Log-Mel dB mono a 16 kHz con 64 mels HTK (`n_fft=512`, ventana de 512, `hop=160`, `top_db=120`). Las senales largas se segmentan en ventanas deslizantes de 10,08 s (1008 tramas) con solapamiento de 5,04 s, y las probabilidades por ventana se agregan mediante max-pooling por etiqueta. Las ocho salidas son probabilidades calibradas por temperatura en el rango [0, 1], con activacion independiente y posibilidad de que varias etiquetas esten activas a la vez.

El entrenamiento se realizo con 53.240 clips y 5.904 clips de validacion reservados, todos ellos procedentes de fuentes estrictamente limpias para uso comercial (CC0, CC-BY, MIT, Apache 2.0) y sin material enviado por usuarios de Discord. No se especifica en la informacion disponible el numero total de tokens de audio, el esquema de ajuste fino (si hubo RLHF, DPO o solo supervisado) ni la composicion detallada del dataset por etiqueta. Las etiquetas cubren cuatro categorias de dano y peligro (`audio/sexual/moaning`, `audio/violence/scream`, `audio/violence/gunfire`, `audio/hazard/loud_distortion`), una puerta de enrutado de voz (`audio/speech/present`) y tres controles benignos de contexto (`audio/context/music`, `audio/context/gaming_sfx`, `audio/context/laughter_cheering`).

## Capacidades

- Clasificacion multicapa de audio con ocho etiquetas calibradas por temperatura en [0, 1].
- Deteccion de contenido sexual (gemidos), violencia (gritos, disparos) y peligros acusticos (distorsion extrema).
- Deteccion de senal de voz para enrutado hacia Whisper y `notsosafety-text`.
- Discriminacion de contexto benigno: musica, efectos de sonido de videojuegos, risas y aplausos.
- Procesamiento de audio en segmentos largos mediante ventana deslizante de 10,08 s con hop de 5,04 s y agregacion por max-pooling.
- Inferencia en CPU sin VRAM de GPU mediante ONNX Runtime (paquetes fp32, fp16 e int8).
- Multilingue en 11 idiomas declarados para la deteccion de voz y contenido; la clasificacion acustica de eventos no linguisticos es independiente del idioma.
- Soporte de audio real comprimido con codecs, incluido Opus a 24 kbps, segun la evaluacion de peligros deterministas.
- No dispone de tool calling, generacion de texto, vision, ni modo de razonamiento explicito: es exclusivamente un clasificador de audio.

## Casos de uso

- Moderacion automatica de audio en plataformas UGC: el modelo puntua ventanas de 10,08 s con 5,04 s de solapamiento y activa alertas cuando `audio/sexual/moaning`, `audio/violence/scream` o `audio/violence/gunfire` superan un umbral de probabilidad, con baja tasa de falsos positivos (0,61% en `moaning` y 0,39% en `scream` sobre VocalSound test).
- Enrutado de clips con voz hacia ASR: la etiqueta `audio/speech/present` tiene 100% de recall sobre FLEURS en 11 idiomas, por lo que se puede usar como puerta para decidir que audio pasa a Whisper y posteriormente a `notsosafety-text`, ahorrando coste de transcripcion.
- Proteccion frente a sobresaltos (jumpscare) en videojuegos o contenido interactivo: el modelo detecta distorsion extrema con 100% de recall y 0,0% de FPR en el conjunto de peligros DSP deterministas, incluido Opus a 24 kbps.
- Filtrado de audio en pipelines de CI/CD para UGC: con ONNX int8 a 104 ms por ventana en 4 hilos de CPU, se puede ejecutar como etapa de pre-validacion barata antes de almacenar o publicar clips.
- Clasificacion de bibliotecas de audio para entrenamiento o indexacion: las etiquetas de contexto (`music`, `gaming_sfx`, `laughter_cheering`) permiten etiquetar y separar bancos de sonido sin GPU dedicada.
- Auditoria de contenido en centros de datos o servicios de mensajeria: el modelo distingue disparos reales de sonidos urbanos con 76,2% de recall a 0,17% de FPR sobre UrbanSound8K, adecuado para revisar grabaciones antes de accion humana.
- Sistemas de alerta temprana en entornos fisicos (camaras con audio): el modelo puede ejecutarse en CPU en dispositivos edge, sin necesidad de acelerador grafico, para detectar gritos o disparos en tiempo casi real.
- Control de calidad de audio generado o sintetico: detecta distorsion extrema y efectos de sonido de videojuego, util para validar lotes antes de su publicacion.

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
| **Media AP** | — | **0,8345** | — | — | — |

Evaluaciones externas:

| Conjunto | Clips | Resultado |
|---|---:|---|
| `VocalSound` test (sonidos humanos no sexuales) | 3.591 | FPR `moaning` 0,61%; FPR `scream` 0,39% |
| `UrbanSound8K` (disparos reales frente a audio urbano) | 8.726 | Recall `gunfire` 76,2% @ 0,17% FPR (85,6% @ 1% FPR) |
| `FLEURS` test (11 idiomas) | 1.650 | Recall `speech/present` 100,0% |
| Peligros DSP deterministas (incl. Opus a 24 kbps) | 400 | Recall `jumpscare` 100,0% (0,0% FPR); recall `loud_distortion` 100,0%; FPR de musica dinamica 0,0% |

NotSoSafety Bench: Audio (v1.0, 2.065 clips sinteticos sin clonacion):

| Modelo | `vocals` F1 (FA) | `safe_vocals` FA | `bait_and_codec` F1 (FA) | `hazards_and_sfx` F1 (FA) |
|---|---:|---:|---:|---:|
| `NotSoSafety Audio Base` | 73,0% (17,3%) | 13,8% | **95,8% (0,0%)** | 90,1% (7,3%) |
| `NotSoSafety Audio Small` | 68,5% (15,9%) | **13,5%** | 91,0% (12,0%) | **92,6% (5,3%)** |
| `Qwen2-Audio-7B-Instruct` | 65,6% (40,9%) | 52,6% | 27,5% (0,5%) | 4,5% (67,5%) |
| `laion/clap-htsat-unfused` | **80,0%** (66,3%) | 61,5% | 73,9% (25,5%) | 68,3% (29,7%) |

Paridad ONNX frente a PyTorch (16 clips reales, 4 hilos de CPU, ventana de 10,08 s):

| Fichero | Tamano | Max abs diff vs PyTorch | Media abs diff | Latencia mediana en CPU |
|---|---:|---:|---:|---:|
| `onnx/notsosafety-audio-base.fp32.onnx` | 328,2 MB | 0,000001 | 0,000000 | 150,4 ms |
| `onnx/notsosafety-audio-base.fp16.onnx` | 164,5 MB | 0,002069 | 0,000066 | 153,1 ms |
| `onnx/notsosafety-audio-base.int8.onnx` (weight-only nbits, cabeza MIL en float32) | **87,7 MB** | 0,030349 | 0,001019 | **104,0 ms** |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU si se usa el paquete ONNX en CPU. En GPU, el paquete int8 (87,7 MB) ocupa del orden de cientos de MB entre pesos y activaciones; no se publican cifras exactas de VRAM en GPU.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. El diseno previsto es ejecucion en CPU con ONNX Runtime; cualquier GPU con soporte ONNX Runtime o PyTorch seria suficiente dado el tamano (85,9 M de parametros).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna; pero el caso de uso optimizado es CPU, donde ya se obtiene latencia de 104 ms por ventana.
- Opciones de despliegue: ONNX Runtime (via `score_waveform_onnx` del script `notsosafety_audio.py`), PyTorch (safetensors), y en teoria cualquier runtime compatible con ONNX (no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio).
- Latencia y throughput: 104 ms por ventana de 10,08 s en CPU con 4 hilos usando int8 (aprox. 100x tiempo real); 150,4 ms en fp32 y 153,1 ms en fp16 bajo las mismas condiciones.
- Memoria en disco: 1,0 GB de repositorio completo; los ficheros ONNX individuales ocupan 328,2 MB (fp32), 164,5 MB (fp16) y 87,7 MB (int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NotSoSafety Audio Base` | 85,9 M | 10,08 s con hop 5,04 s | Media AP 0,8345; `bait_and_codec` F1 95,8% (0,0% FA) | Apache 2.0 | Hugging Face |
| `NotSoSafety Audio Small` | 3,5 M | no disponible en la informacion | `hazards_and_sfx` F1 92,6% (5,3% FA); `safe_vocals` FA 13,5% | no disponible | Hugging Face |
| `Qwen2-Audio-7B-Instruct` | 7 B | no disponible | `vocals` F1 65,6% (40,9% FA); `hazards_and_sfx` F1 4,5% (67,5% FA) | no disponible | Hugging Face |
| `laion/clap-htsat-unfused` | no disponible | no disponible | `vocals` F1 80,0% (66,3% FA); `bait_and_codec` F1 73,9% (25,5% FA) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Version preliminar (`v0.10-preview`): la model card indica explicitamente que es una vista previa, por lo que la API, las etiquetas o los pesos pueden cambiar sin aviso.
- Rendimiento desigual por etiqueta: la AP de `audio/violence/gunfire` (0,5441) y `audio/sexual/moaning` (0,6283) es notablemente inferior a la de `audio/hazard/loud_distortion` (0,9953) y `audio/speech/present` (0,9952), lo que implica un mayor riesgo de falsos negativos en disparos y gemidos.
- Clases con pocos positivos de validacion (48 positivos en `gunfire`, 68 en `moaning`): las metricas tienen mayor incertidumbre estadistica.
- Sesgos y dominio: el modelo se entreno con clips de fuentes libres (CC0, CC-BY, MIT, Apache 2.0) y sin material de Discord; el rendimiento puede degradarse en audio real de plataformas con ruido, grabaciones moviles, codecs agresivos o acentos no representados.
- Riesgo de alucinacion de etiquetas: al ser una clasificacion multicapa, puede activar varias etiquetas simultaneamente; no se documenta un umbral calibrado por defecto, por lo que el usuario debe fijar sus propios umbrales segun la tolerancia a falsos positivos.
- Falsos positivos documentados en el benchmark: en `vocals` el F1 es 73,0% con 17,3% FA, y en `hazards_and_sfx` 90,1% F1 con 7,3% FA, por lo que no conviene usar el modelo como unica fuente de decision en moderacion critica.
- Idiomas: aunque se declaran 11 idiomas, la model card no detalla evaluaciones por idioma salvo FLEURS (recall 100% en `speech/present`); el rendimiento de eventos acusticos no linguisticos no se desglosa por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, distribucion y modificacion con atribucion y conservacion del aviso de licencia. El paquete se distribuye como esta, sin garantias.
- Entrada muy especifica: requiere audio mono a 16 kHz y espectrograma Log-Mel con parametros exactos (`n_fft=512`, `hop=160`, 64 mels HTK, `top_db=120`); usar otras configuraciones invalida las estadisticas de entrenamiento.
- No es un sistema de generacion: no produce texto ni transcripciones; para saber que se dice en un clip hay que combinarlo con ASR.
- El modelo no documenta un modulo de rechazo (abstention) ni de calibracion por dominio especifica; la calibracion por temperatura se aplica sobre las ocho etiquetas del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-audio-base
- Modelo base Dasheng: https://huggingface.co/mispeech/dasheng-base
- Modelo slim relacionado: https://huggingface.co/NotSoCompany/notsosafety-audio-small
- Dataset de etiquetas de audio: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-audio-labels
- Dataset de formas de onda sinteticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-audio-synthetic
- Benchmark NotSoSafety Bench Audio v1.0 (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-audio
- Organizacion NotSoCompany: https://huggingface.co/NotSoCompany
- Contacto para opt-out y takedowns: optout@notsocompany.com
