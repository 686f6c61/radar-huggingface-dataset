# wq2012/univ_full_eres2conformer_xl_diar_pfas

## Resumen

`univ_full_eres2conformer_xl_diar_pfas` es un modelo de reconocimiento de locutor (speaker verification y speaker recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos de reconocimiento de locutor publicados en la literatura (GE2E, Dr-Vectors, ATP y PFAS). El modelo toma audio de 16 kHz y produce embeddings de locutor de 1280 dimensiones, además de una puntuación de verificación calibrada mediante un scorer híbrido de coseno y PFAS-SN. La arquitectura es un backbone `eres2conformer` en variante `xl`, con pooling temporal `hybrid_pfas` y el objetivo de entrenamiento `extended_set_softmax` en la variante de FlaxSpeaker.

El checkpoint es un modelo "flagship" universal entrenado con un pool de siete corpus (VoxCeleb1/2, CN-Celeb1/2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome) que suma 24.110 locutores y 2.481.542 enunciados limpios, ampliados con perturbación de velocidad y augmenación MUSAN/RIR. Los pesos ocupan 0,6 GB y contienen alrededor de 77 millones de parámetros de inferencia (encoder más cabezas de scoring, excluyendo el clasificador de entrenamiento).

Su relevancia radica en que es una alternativa abierta (licencia Apache 2.0) y reproducible en JAX/Flax a los modelos propietarios de reconocimiento de locutor de Google, con un presupuesto de entrenamiento documentado (24.000 pasos de gradiente, batch 32, semilla 42) y métricas de evaluación multi-dominio publicadas con intervalos de confianza bootstrap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eres2conformer` (variante `xl`), backbone conformer para reconocimiento de locutor |
| Parametros totales | ~77,05 M de inferencia (encoder + cabezas de scoring; excluye pesos del clasificador de entrenamiento). Metadatos de pesos completos del Hub: 77.159.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se indica entrenamiento con recortes variables `U(80, 200)` frames de audio, no una ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y msgpack; no se listan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (modelo de audio; entrenado con corpus multilingües: VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI, CallHome) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (SafeTensors) y `flax_model.msgpack` (Flax Msgpack nativo) |

Dimensiones y configuración adicionales relevantes:

| Parametro | Valor |
|---|---|
| Dimension de embedding de salida | 1280 |
| Pooling temporal | `hybrid_pfas` |
| Objetivo de entrenamiento | `extended_set_softmax` (0.50 row-softmax + 0.50 extended-set con desplazamiento de logit `-log N`) |
| Scorer de verificacion | Hibrido coseno + PFAS-SN (`(1 - alpha) * cos + alpha * PFAS`, alpha = 0.35); coseno 256-D + 8 claves x (32 + 96) |
| Frontend de audio | Mel en logaritmo natural de 80 dimensiones a 16.000 Hz, VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es `AutoFeatureExtractor` de Hugging Face) |
| Libreria | `flaxspeaker >= 0.9.0` |
| Pipeline | `feature-extraction` |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo usa un backbone `eres2conformer` en su variante `xl`, una arquitectura de tipo conformer orientada a reconocimiento de locutor, seguida de un pooling temporal `hybrid_pfas` que combina atención temporal con extracción de claves utilizadas en la puntuación PFAS. La cabeza de scoring implementa el verificador híbrido descrito en la model card: una combinación ponderada (alpha = 0,35) entre similitud coseno de 256 dimensiones y PFAS-SN con 8 claves de 32 + 96 dimensiones. La salida final es un embedding de 1280 dimensiones, y la librería expone puntuación calibrada mediante `calibrate=True`.

El entrenamiento emplea el objetivo `extended_set_softmax` en la variante de FlaxSpeaker: 0,50 de row-softmax y 0,50 de extended-set con desplazamiento de logit `-log N`, que la model card aclara explícitamente que no es la fórmula Eq. 2 del paper original. El presupuesto es de 24.000 pasos de gradiente con 800 pasos de warmup y batch de 32 enunciados (semilla 42, aproximadamente 4,95 épocas). Los datos provienen de siete corpus: VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (con turnos conversacionales con solapamiento sustraído), totalizando 24.110 locutores y 2.481.542 enunciados limpios, ampliados con perturbación de velocidad en tres vías y aumentación MUSAN/RIR, sin solapamiento de locutores respecto a los conjuntos de evaluación retenidos.

Un detalle técnico documentado es la procedencia de los recortes de entrenamiento: el checkpoint se entrenó con recortes de longitud variable `U(80, 200)` frames y máscara exacta de validez. La comprobación de loss en el paso 0 confirma que el pipeline de recorte variable reproduce el loss archivado (0,1361 frente a 0,136 archivado en TPU bfloat16, diferencia inferior a 0,0001), mientras que el recorte fijo a 200 frames obtiene 0,1536, más de 5 veces más lejos. La variabilidad entre semillas 0-2 en EER agrupada de 1 enunciado es de 0,08-0,41 % absoluto, mientras que el intervalo de confianza bootstrap al 95 % con 8.000 ensayos es de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de locutor de 1280 dimensiones a partir de audio de 16 kHz.
- Verificacion de locutor (speaker verification) con puntuacion calibrada mediante scorer hibrido coseno + PFAS-SN.
- Reconocimiento de locutor e identificación de hablante en entornos multi-locutor.
- Diarización de hablantes (la model card incluye un comando `flaxspeaker diarize` y el corpus de entrenamiento incluye datos conversacionales de AMI, ICSI y CallHome con solapamiento sustraído).
- Funcionamiento sin interfaz de Hugging Face: requiere la libreria `flaxspeaker` y un frontend de audio propio (Mel log de 80 dimensiones, VAD por energía, CMVN), no un `AutoFeatureExtractor`.
- Soporte de entrenamiento con recortes de longitud variable y máscara de validez exacta.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo exclusivamente de audio orientado a embeddings.

## Casos de uso

- Verificación biométrica por voz en aplicaciones de acceso: el modelo permite comparar un audio de enrolamiento con un audio de prueba mediante `model.verify(..., calibrate=True)` y obtener una puntuación calibrada, adecuada para autenticación de usuario en banca telefónica o control de acceso.
- Atención al cliente con verificación de identidad: en una llamada entrante se extrae el embedding del locutor y se compara con el embedding almacenado del cliente, permitiendo validar identidad sin preguntas de seguridad adicionales.
- Diarización de reuniones: con el comando `flaxspeaker diarize`, el modelo puede segmentar una grabación de AMI, ICSI o una reunión corporativa y etiquetar qué locutor habla en cada tramo, útil para transcripciones atribuidas.
- Análisis forense de audio: la extracción de embeddings de 1280 dimensiones permite agrupar grabaciones por locutor y detectar coincidencias entre muestras de distinta procedencia, con la ventaja de un entrenamiento multi-corpus que cubre varios idiomas y dominios.
- Detección de fraude y suplantación de voz: la puntuación de verificación permite marcar grabaciones donde el locutor no coincide con el perfil declarado, por ejemplo en tramitaciones telefónicas de alto valor.
- Indexación y búsqueda de archivos de audio: al generar embeddings por fragmento, se puede construir un índice vectorial para buscar "qué grabaciones contienen esta voz" en un archivo de podcasts, entrevistas o llamadas.
- Investigación y desarrollo en JAX/Flax: el modelo sirve como punto de partida reproducible para experimentos de reconocimiento de locutor, ya que el proyecto documenta propagación a paso 0 y comparación entre semillas.
- Pipeline de extracción de características en producción: mediante `load_pretrained` y `extract_embedding`, integrable en un servicio que recibe ficheros FLAC/WAV y devuelve vectores de locutor para un motor de búsqueda o clustering.

## Benchmarks y rendimiento

La model card indica la existencia de un `eval_results.json` con métricas multi-dominio (EER de 1 y 3 enunciados, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto VoxCeleb1-O de 10 locutores), pero los valores numéricos concretos no aparecen en la información proporcionada.

"No se han publicado resultados de benchmarks en la informacion disponible."

Datos de variabilidad sí disponibles: la desviación estándar entre semillas 0-2 del EER agrupado de 1 enunciado en el presupuesto `S_safe` convergido es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap al 95 % con 8.000 ensayos tiene semiancho de ~0,8 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~77 M de parámetros en fp32, el peso ocupa aproximadamente 0,31 GB, y el repositorio completo 0,6 GB; prácticas habituales sitúan la VRAM de inferencia en el rango de 1-2 GB incluyendo buffers de activación, pero el dato no está publicado.
- GPU recomendadas: no disponibles. El checkpoint se entrenó en TPU en bfloat16 (la model card menciona TPU bfloat16 para la comprobación de paso 0), pero no se listan recomendaciones de GPU.
- Cabe en GPU de consumo: no se confirma en la información disponible; por tamaño (77 M de parámetros) es esperable que quepa en GPUs de consumo, pero no hay dato publicado.
- Opciones de despliegue: librería `flaxspeaker` (JAX/Flax) como vía oficial, con API Python (`load_pretrained`, `extract_embedding`, `verify`) y CLI (`flaxspeaker verify`, `flaxspeaker diarize`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- CPU: la model card menciona una prueba de CPU en `float32` para el paso 0, lo que indica soporte de ejecución en CPU, aunque sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de la misma categoría (reconocimiento de locutor con embeddings). La model card referencia los trabajos que inspiraron la reimplementación (GE2E, Dr-Vectors, ATP, PFAS), pero no ofrece comparativas cuantitativas con checkpoints concretos como ECAPA-TDNN o WeSpeaker.

| Modelo | Parametros | Contexto/ventana audio | Rendimiento (EER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_diar_pfas` | ~77 M | Recortes de entrenamiento `U(80, 200)` frames; sin ventana de contexto publicada | Valores en `eval_results.json`, no disponibles en esta ficha | Apache 2.0 | Hugging Face, GitHub, PyPI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. El entrenamiento multi-corpus (VoxCeleb, CN-Celeb, LibriSpeech, Fisher, AMI, ICSI, CallHome) cubre varios dominios e idiomas, pero no se documentan análisis de sesgo por acento, género o edad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en verificación; la precisión real depende del umbral y de la calibración, y los datos concretos de EER no están en esta ficha.
- Limitaciones de idioma: "Idiomas soportados: no disponible". El modelo está entrenado con corpus multilingües, pero no se publica una lista de idiomas cubiertos ni métricas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y mención de cambios; no obstante, la model card incluye el aviso de que "This is not an officially supported Google product", es decir, no hay soporte oficial de Google y la implementación es una reimplementación independiente desde papers.
- El modelo no usa el `AutoFeatureExtractor` de Hugging Face: requiere el frontend propio de `flaxspeaker` (Mel log de 80 dimensiones, VAD por energía, CMVN). Saltarse ese frontend o usar extractores de características estándar producirá resultados inválidos.
- El objetivo de entrenamiento `extended_set_softmax` está en la variante de FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con `-log N`), no en la Eq. 2 del paper; comparar resultados directamente con los papers puede no ser equitativo.
- La model card advierte del uso de una variante concreta de recorte de entrenamiento; reproducir resultados con recorte fijo a 200 frames no coincide (loss de paso 0 de 0,1536 frente a 0,1361), por lo que hay que respetar la configuración `variable_length_training: true`.
- El checkpoint tiene 59 descargas y 0 likes en el momento de la consulta y está publicado recientemente (creado en noviembre de 2026), por lo que la evidencia de uso en producción es limitada.
- El pipeline declarado es `feature-extraction`; no es un modelo generativo ni de texto, y no debe usarse para tareas de NLP o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_pfas
- Colección FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E - Generalized End-to-End Loss for Speaker Verification: https://arxiv.org/abs/1710.10467
- Dr-Vectors - Decision Residual Networks and an Improved Loss for Speaker Recognition: https://arxiv.org/abs/2104.01989
- ATP - Attentive Temporal Pooling for Conformer-based Streaming Language Identification in Long-form Speech: https://arxiv.org/abs/2202.12163
- PFAS - Parameter-Free Attentive Scoring for Speaker Verification: https://arxiv.org/abs/2203.05642
- Referencia de paper del modelo (arxiv:2612.45261): https://arxiv.org/abs/2612.45261
