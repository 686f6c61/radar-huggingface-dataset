# Trelis/speaker-separation-1

## Resumen

Trelis/speaker-separation-1 es un modelo de separacion de voces (speaker separation) y extraccion de hablante objetivo (target speaker extraction) desarrollado por Trelis y publicado bajo licencia Apache 2.0. Convierte una mezcla mono de audio en pistas individuales por hablante a 48 kHz nativos, sin necesidad de pistas de inscripcion externas ni marcas temporales manuales, y soporta de 1 a N hablantes en 9 idiomas (en, es, pt, fr, de, zh, ja, ar, hi).

El modelo pesa 638.772.865 parametros y combina un encoder dividido de 24 capas basado en facebook/w2v-bert-2.0 con un puente de flow matching (RoPE-Conformer + AdaLN DiT) destilado a 4 pasos sin classifier-free guidance, que decodifica latentes a 48 kHz mediante el AudioVAE V2 de openbmb/VoxCPM2. Se distribuye exclusivamente como pesos safetensors (repo de 8,4 GB) para inferencia offline, e incluye un pipeline de diarizacion opcional con nvidia/Nemotron-3-Diarization para autoextraer referencias de voz.

Es relevante porque ofrece separacion nativa a 48 kHz sin pistas de referencia del usuario y con metricas de supresion de interferencia y tasa de pista erronea competitivas frente a alternativas como MT-Sidon y FastDialogueSidon-v2, todo bajo una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dividido de 24 capas (facebook/w2v-bert-2.0) + puente RoPE-Conformer/AdaLN DiT de flow matching (4 pasos, sin CFG) + decoder AudioVAE V2 |
| Parametros totales | 638.772.865 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | en, es, pt, fr, de, zh, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, audiovae.safetensors) + config.json y release-manifest.json con checksums SHA-256 |
| Frecuencia de muestreo | 48 kHz nativos |
| Pipeline | audio-to-audio |
| Tamano del repo | 8,4 GB |

## Arquitectura y entrenamiento

El modelo emplea un encoder dividido de 24 capas derivado de facebook/w2v-bert-2.0 (MIT). Las capas 0 a 11 codifican la mezcla mono una sola vez; las capas 12 a 23 se ramifican por hablante condicionadas por probabilidades suaves de actividad de hablante a 12,5 Hz (Silencio, Objetivo, No objetivo, Solapamiento) y por una referencia de voz autoextraida. En la capa 18 se introduce Cross-Speaker Self-Attention (CS-MHA) para coordinar conjuntamente los tramos solapados entre hablantes.

La referencia de voz se obtiene en inferencia mediante diarizacion de la grabacion completa con nvidia/Nemotron-3-Diarization, que identifica tramos de habla en solitario (p_target > 0,55, max_other < 0,15), extrae hasta 3 s de habla por hablante y construye un latente de timbre; si un hablante tiene menos de 0,96 s de habla en solitario, se recurre a condicionamiento puro soft-STNO. El puente de flow matching (48,8 M de parametros, RoPE-Conformer + AdaLN DiT) fue destilado de un profesor de 8 pasos a 4 pasos sin CFG (cfg_scale=1.0), con perdida perceptual log-STFT multirresolucion sobre audio decodificado y regularizacion explicita de energia de silencio, decodificando latentes de 25 Hz x 64-d a 48 kHz mediante el AudioVAE V2 congelado de openbmb/VoxCPM2 sin post-gate de supresion de inactividad. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Separacion multi-hablante de 1 a N hablantes sobre una mezcla mono, con salida de pistas individuales a 48 kHz nativos.
- Extraccion de hablante objetivo (target speaker extraction) sin necesidad de clips de inscripcion ni marcas temporales manuales.
- Diarizacion interna opcional (via nvidia/Nemotron-3-Diarization) para autoextraer referencias de voz por hablante.
- Acepta opcionalmente turnos de hablante o prompts de voz personalizados por parte del usuario.
- Condicionamiento por probabilidades suaves de actividad de hablante a 12,5 Hz (Silencio, Objetivo, No objetivo, Solapamiento).
- Manejo de tramos solapados entre hablantes mediante CS-MHA en la capa 18.
- Salida de audio lossless a 48 kHz sin gating heuristico de ruido.
- Soporte multilingue en 9 idiomas: en, es, pt, fr, de, zh, ja, ar, hi.
- No se mencionan capacidades de generacion de texto, codigo, vision, tool calling ni agentes; el modelo es exclusivamente audio-to-audio.

## Casos de uso

- Transcripcion de reuniones y llamadas multi-hablante: el modelo separa las voces de una mezcla mono en pistas individuales a 48 kHz, lo que permite alimentar un ASR por pista y reducir la tasa de pista erronea (0,27% en llamadas limpias de 2 hablantes) antes de generar actas o resumenes.
- Atencion al cliente y analitica de llamadas duplex: en llamadas reales de 9 idiomas el modelo obtiene un WER macro del 9,8% frente al 22,3% de MT-Sidon, lo que lo hace adecuado para pipelines de QA y deteccion de fraude sobre grabaciones telefonicas.
- Reuniones en campo lejano (far-field): con una tasa de pista erronea del 10,4% y una tasa de explosion de ruido del 0,26% en reuniones dificiles, es util para salas con microfonos de techo o arrays lejanos donde la mezcla es ruidosa.
- Postproduccion de audio y podcasting: la salida a 48 kHz nativos sin gating heuristico permite editar pistas por hablante (nivelado, reduccion de ruido, doblaje) sin perder calidad de muestreo.
- Extraccion de un hablante concreto en grabaciones legales o forenses: el modo de extraccion de hablante objetivo permite aislar la voz de una persona concreta a partir de una mezcla, opcionalmente con un prompt de voz o turnos indicados por el usuario.
- Generacion de datos de entrenamiento para ASR y diarizacion: la capacidad de separar hasta N hablantes con pistas limpias a 48 kHz facilita crear corpus etiquetados por hablante a partir de grabaciones existentes.
- Doblaje y localizacion multilingue: el soporte de 9 idiomas y la salida por pista permiten separar voces originales antes de doblar o mezclar versiones en distintos idiomas.

## Benchmarks y rendimiento

Todos los modelos se evaluaron sobre audio retenido identico y sin pistas de hablante del usuario (zero caller hints). Menor es mejor.

| Benchmark | Metrica | Trelis/speaker-separation-1 (Apache-2.0, 48 kHz) | MT-Sidon (CC-BY-NC-4.0 ref, 24 kHz) | FastDialogueSidon-v2 (Apache-2.0, 24 kHz) |
|---|---|---:|---:|---:|
| Llamadas duplex reales en 9 idiomas | Macro Word Error Rate | 9,8% | 22,3% | 26,8% |
| Estudio no visto en 9 idiomas | Macro Word Error Rate | 6,4% | 8,7% | 13,8% |
| Estudio no visto en 9 idiomas | Supresion de companero en solapamiento | -21,6 dB | -20,2 dB | -13,1 dB |
| Reuniones far-field dificiles | Tasa de pista erronea | 10,4% | 17,4% | 15,1% |
| Reuniones far-field dificiles | Tasa de explosion de ruido | 0,26% | 4,73% | 10,33% |
| Llamadas limpias de 2 hablantes | Tasa de pista erronea (baseline) | 0,27% | 0,27% | 0,44% |
| Reuniones far-field AMI/ICSI (CC-BY-4.0) | cpWER humano / residuo solo | 9,61% / -47,1 dB | N/A | 10,02% / -24,4 dB |
| Controles negativos de 1 hablante | Fuga fantasma en pista vacia | 0,20% | 0,05% | 2,69% |

Ganancias destacadas por idioma en estudio no visto frente a MT-Sidon: WER en mandarin 7,3% frente a 31,9%; hindi 6,9% frente a 13,2%; portugues en llamadas duplex reales 5,3% frente a 15,3%; aleman en llamadas duplex reales 4,1% frente a 6,8%; arabe en llamadas duplex reales 30,9% frente a 130,9%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 638.772.865 parametros en safetensors de precision completa o media, el modelo ocupa aproximadamente 2,5 GB en fp16 y unos 1,3 GB en int8 solo en pesos, a lo que hay que sumar el decoder AudioVAE V2 y las activaciones del encoder de 24 capas; el repo completo ocupa 8,4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el modelo es compatible con GPU consumer de gama alta (por ejemplo, RTX 4090) y con GPU de datacenter (A100, H100), pero el autor no publica requisitos especificos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el autor distribuye pesos safetensors con config.json y release-manifest.json para verificacion offline fail-closed; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe ademas una API alojada en trelis.com con retencion cero de datos y salida en FLAC 24-bit a 48 kHz para 1 a 14 hablantes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis/speaker-separation-1 | 638.772.865 | No disponible | WER macro 9,8% en llamadas duplex reales; 6,4% en estudio no visto; supresion de solapamiento -21,6 dB | Apache 2.0 | Hugging Face + API alojada |
| MT-Sidon | No disponible | No disponible | WER macro 22,3% en llamadas duplex reales; 8,7% en estudio no visto; -20,2 dB | CC-BY-NC-4.0 (solo investigacion) | Referencia de investigacion |
| FastDialogueSidon-v2 | No disponible | No disponible | WER macro 26,8% en llamadas duplex reales; 13,8% en estudio no visto; -13,1 dB | Apache 2.0 | Referencia publica |

Trelis/speaker-separation-1 supera a ambas alternativas en WER macro en llamadas duplex reales y en estudio no visto, y obtiene la mejor supresion de solapamiento (-21,6 dB). Frente a MT-Sidon, que solo permite uso no comercial, ofrece licencia Apache 2.0 y salida a 48 kHz frente a 24 kHz. El unico punto donde MT-Sidon es mejor es en la fuga fantasma en controles negativos de 1 hablante (0,05% frente a 0,20%).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el rendimiento por idioma es desigual (el arabe en llamadas duplex reales alcanza un 30,9% de WER frente a un 4,1% en aleman).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de fuga fantasma en pistas vacias (0,20% en controles negativos de 1 hablante) y de explosion de ruido en reuniones far-field dificiles (0,26%).
- Limitaciones de contexto o idioma: solo se soportan los 9 idiomas listados; no se especifica la duracion maxima de audio procesable ni la longitud de contexto del encoder.
- Restricciones de licencia: los pesos y artefactos de Trelis/speaker-separation-1 son Apache 2.0, pero el componente opcional nvidia/Nemotron-3-Diarization se rige por NVIDIA Open Model License, y facebook/w2v-bert-2.0 por MIT; conviene revisar las condiciones de cada componente en despliegues comerciales.
- Caveats para produccion: el modelo depende de la diarizacion interna para autoextraer referencias de voz; si un hablante tiene menos de 0,96 s de habla en solitario se degrada a condicionamiento soft-STNO puro. El repo ocupa 8,4 GB y no se documentan cuantizaciones, por lo que el despliegue en entornos con VRAM limitada puede requerir conversion propia. No se publican requisitos de hardware ni latencias, lo que dificulta la planificacion de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/speaker-separation-1
- API y demo alojada: https://trelis.com/api/speaker-separation/
- Encoder base: https://huggingface.co/facebook/w2v-bert-2.0
- Decoder AudioVAE V2: https://huggingface.co/openbmb/VoxCPM2
- Diarizacion opcional: https://huggingface.co/nvidia/Nemotron-3-Diarization
