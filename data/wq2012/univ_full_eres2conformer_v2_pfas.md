# wq2012/univ_full_eres2conformer_v2_pfas

## Resumen

`univ_full_eres2conformer_v2_pfas` es un modelo de extraccion de embeddings de locutor (speaker verification y speaker recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura cientifica. El checkpoint se apoya en una arquitectura ERes2Conformer en variante `large` con pooling temporal hibrido PFAS y entrenamiento mediante una variante propia de Extended-Set Softmax combinada con softmax por filas.

El modelo resuelve la tarea de generar representaciones vectoriales de 1280 dimensiones por locutor, utiles tanto para verificacion (comparar dos audios y obtener una puntuacion de similitud calibrada) como para reconocimiento (identificar al hablante frente a un conjunto cerrado). Su relevancia practica reside en que es un checkpoint "full-data" entrenado sobre un corpus universal multisitio (VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h), con 12.193 locutores base y 1.708.852 enunciados limpios ampliados mediante ruido MUSAN, reverberacion RIR y perturbacion de velocidad a tres vias.

El modelo no es un producto oficial de Google: se reimplemento exclusivamente a partir de cuatro articulos publicados (GE2E, Dr-Vectors, ATP y PFAS). El repositorio ocupa 0,4 GB, se distribuye bajo licencia Apache 2.0 y requiere la libreria `flaxspeaker >= 0.9.0` para su carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`), backbone conformer con pooling temporal `hybrid_pfas` |
| Parametros totales | 46,47 M (encoder + cabeza de scoring, excluyendo pesos del clasificador de entrenamiento; metadatos Hub: 46.547.210) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento usa recortes variables `U(168, 240)` frames sobre audio de 16 kHz |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en safetensors y msgpack; no se listan formatos cuantizados) |
| Idiomas soportados | no disponibles (es un modelo de audio de locutor, no de texto; los datos incluyen voces de VoxCeleb, CN-Celeb y LibriSpeech) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y Flax msgpack (`flax_model.msgpack`) |
| Dimension de embedding de salida | 1280 |
| Frontend de audio | 80-dim Mel en escala log natural a 16 kHz + VAD por energia a nivel de frame + CMVN (`flaxspeaker.AudioFrontend`) |
| Funcion de perdida | Blended Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N) |
| Scorer de verificacion | Hibrido coseno + PFAS-SN, alpha = 0,4368 (coseno 256-D + 8 claves de (32 + 96)) |
| Pasos de entrenamiento | 24.000 pasos, batch de 512, ~7,19 epocas, semilla 42 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer de tamano `large`, una arquitectura conformer (transformer con modulos convolucionales) orientada a reconocimiento de locutor. Sobre la salida del encoder se aplica un pooling temporal hibrido PFAS (`hybrid_pfas`) que combina atencion sin parametros para scoring con agregacion temporal, produciendo un embedding de 1280 dimensiones. Los pesos de entrenamiento incluyen cabezas GE2E (`w, b`), Dr-Vector y PFAS.

El entrenamiento se realizo sobre el pool universal completo: VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1 y 2, y LibriSpeech 960h, con 12.193 locutores base, 1.708.852 enunciados limpios y expansion mediante MUSAN, RIR y perturbacion de velocidad a tres vias, sin solapamiento de locutores con los conjuntos de evaluacion held-out. El presupuesto fue de 24.000 pasos con batch de 512 y 400 pasos de warmup, semilla 42. El mejorado de datos se aplico sobre recortes variables `U(168, 240)` frames con mascara de validez exacta (`variable_length_training: true`). Segun la model card, la reproducibilidad se verifica contra las huellas de perdida del paso 0 (0,2956 archivado; 0,2974 con recortes fijos de 240 frames; 0,2946 con recortes variables) y la inferencia con el codigo actual reproduce `eval_results.json`.

## Capacidades

- Extraccion de embeddings de locutor de 1280 dimensiones (`extract_embedding`).
- Verificacion de locutor con puntuacion calibrada (`verify(..., calibrate=True)`), combinando similitud coseno y PFAS-SN.
- Reconocimiento de locutor frente a conjunto cerrado (clasificacion 1:N).
- Diarizacion de audio de reunion con salida anotada en formato RTTM (via CLI `flaxspeaker diarize`).
- Soporte de multiples dominios de audio (ingles, chino, LibriSpeech) por el pool multidisciplinar de entrenamiento.
- No es un modelo de generacion de texto ni de lenguaje natural: no hay tool calling, ni agentes, ni razonamiento simbologico.
- No se declaran capacidades de vision, audio-visual ni thinking mode.

## Casos de uso

- **Verificacion de identidad en banca telefonica o atencion al cliente**: el modelo compara el audio enrollado con el de prueba mediante `verify` con calibracion, aprovechando el scorer hibrido coseno + PFAS para producir una puntuacion continua util como factor adicional de autenticacion.
- **Diarizacion de reuniones y transcripciones**: la CLI `diarize` genera archivos RTTM que permiten atribuir segmentos a locutores; es adecuada para pipelines de transcripcion que necesitan separar turnos.
- **Identificacion de locutor en corpus de investigacion**: la dimension 1280 del embedding y los 12.193 locutores del corpus permiten evaluar (1-utt y 3-utt EER, minDCF, ROC-AUC) sobre VoxCeleb, CN-Celeb y LibriSpeech sin solapamiento de entrenamiento.
- **Deteccion de fraude en llamadas**: la verificacion contra un perfil de voz previamente enrollado permite marcar llamadas cuyo locutor no coincida con el registrado, con la cautela de que el sistema se debe calibrar sobre los datos de produccion.
- **Puntuacion de similitud para triaje de conjuntos de audio**: extraer embeddings de lotes de audios y calcular similitudes cosenas 256-D para agrupar o filtrar locutores en tareas de curaduría de datos.
- **Sistemas de control de acceso por voz en entornos con luz escasa de datos**: el checkpoint full-data sirve como base congelada para adaptar (fine-tuning del clasificador o de la cabeza de scoring) a dominios pequeños con pocos locutores.
- **Investigacion en modelos de locutor en JAX/Flax**: al evitar dependencias de frameworks propietarios, permite experimentar con cambios en el pooling temporal, el scorer PFAS y la perdida de entrenamiento.

## Benchmarks y rendimiento

La model card menciona los benchmarks oficiales de verificacion de locutor zero-shot con metricas EER, minDCF y ROC-AUC sobre multiples dominios (VoxCeleb1-O, CN-Celeb, VoxCeleb1 10-speaker subset), pero la tabla de resultados esta truncada en la informacion proporcionada ("Official Zero-Shot Speaker Verification Benchmarks | Benchmark | T..."). No se dispone de los valores numericos en el material disponible, por lo que no se reproducen cifras.

No se han publicado resultados de benchmarks completos en la informacion disponible.

Datos de reproducibilidad declarados en la model card: la desviacion tipica entre semillas 0-2 del EER agrupado a 1-utt en el presupuesto convergido es de 0,08-0,41 % absoluto, y la mitad del intervalo de confianza bootstrap del 95 % con 8.000 pruebas es de ~0,8 %. El EER de paso 0 fue 0,2956 (archivado), 0,2974 (recortes fijos 240 frames) y 0,2946 (recortes variables), con coincidencia `both_approx` dentro de 6e-3.

## Requisitos de hardware

- El modelo tiene ~46,5 M de parametros en el encoder mas cabezas de scoring. El repositorio pesa 0,4 GB, lo que sugiere pesos en precision completa o bfloat16.
- VRAM estimada para inferencia: no disponible de forma explicita. Con 46,5 M de parametros, la inferencia en bfloat16 cabria holgadamente en GPUs consumer; no obstante, los datos de VRAM no estan publicados.
- GPU recomendadas: no disponible. Los checkpoints se entrenaron en TPU en bfloat16 segun la model card ("archived TPU bfloat16 step-0 loss"), pero no se indican GPUs de inferencia concretas.
- Compatibilidad con GPU consumer: presumiblemente si por el tamano, aunque no se documenta.
- Opciones de despliegue: libreria `flaxspeaker >= 0.9.0` (API Python `load_pretrained`, `extract_embedding`, `verify` y CLI `flaxspeaker verify` / `flaxspeaker diarize`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings de audio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables evaluados en las mismas condiciones. Como referencia de categoria, el propio proyecto cita como inspiracion los trabajos GE2E, Dr-Vectors, ATP y PFAS, pero no se aportan metricas comparativas con otros checkpoints de speaker verification (por ejemplo, modelos WavLM-based o campplus) en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_v2_pfas` | 46,47 M (encoder + scoring) | no disponible | metricas no publicadas en el material disponible | Apache 2.0 | Hugging Face + PyPI |
| Alternativas comparables (WavLM-based, campplus) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos y dominio**: el entrenamiento se realizo sobre VoxCeleb ( ingles, celebridades), CN-Celeb (chino) y LibriSpeech (ingles leido). Voces fuera de esos dominios, acentos no representados, audio de muy baja calidad o entornos muy ruidosos pueden degradar el EER respecto a los resultados publicados.
- **Riesgo de mal uso**: es un modelo de reconocimiento biometrico de voz; los aspectos de privacidad y consentimiento deben gestionarse antes de desplegarlo sobre usuarios reales.
- **Licencia**: Apache 2.0 permite uso comercial, pero el proyecto declara explicitamente que "This is not an officially supported Google product", y el modelo se reimplemento a partir de articulos sin codigo propietario ni datos de Google.
- **Dependencia de la libreria**: la carga requiere `flaxspeaker >= 0.9.0`; no es compatible con `AutoFeatureExtractor` de Hugging Face y el frontend de audio (Mel 80 dim, VAD por energia, CMVN) se aplica dentro de la propia libreria. Usar otro frontend invalida los pesos.
- **Metricas truncadas**: la tabla de benchmarks oficiales esta incompleta en la model card accesible; la verificacion debe hacerse ejecutando `eval_results.json` incluido en el repositorio.
- **Calibracion**: la puntuacion `verify(..., calibrate=True)` aplica un scorer hibrido coseno + PFAS-SN con alpha = 0,4368; umbrales de decision sobre datos fuera de VoxCeleb/CN-Celeb pueden requerir recalibracion.
- **Cortes de entrenamiento**: el checkpoint se entreno con recortes variables `U(168, 240)` frames; la correspondencia con recortes fijos de 240 frames se documenta como aproximada (`both_approx`) dentro de 6e-3 en la perdida de paso 0.
- **No es un modelo generalista**: no genera texto, no responde instrucciones y no soporta tool calling; su uso es exclusivamente de extraccion de embeddings y comparacion de locutores.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_pfas
- Coleccion FlaxSpeaker en Hugging Face: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E: https://arxiv.org/abs/1710.10467
- Dr-Vectors: https://arxiv.org/abs/2104.01989
- ATP: https://arxiv.org/abs/2202.12163
- PFAS: https://arxiv.org/abs/2203.05642
