# RogerioFreitas/redimnet2-b0-distill-ptbr-onnx

## Resumen

ReDimNet2-B0 Distilled PT-BR es un modelo ligero de extracción de embeddings de hablante (192 dimensiones) destilado del modelo ReDimNet2-B6 de PalabraAI hacia la variante compacta ReDimNet2-B0. Lo desarrolla el usuario RogerioFreitas y está optimizado específicamente para portugués de Brasil (PT-BR), con especial atención a enunciados cortos (entre 1,0 y 4,0 segundos), entornos ruidosos e inferencia en tiempo real sobre CPU ARM64 mediante ONNX Runtime. El artefacto es un único fichero ONNX de 5,75 MB con 1,11 millones de parámetros y 0,33 GMACs.

El modelo no genera texto ni responde preguntas: es un extractor de características acústicas que convierte una forma de onda mono a 16 kHz en un vector de 192 dimensiones que representa la identidad vocal del hablante. Sobre ese vector se aplican similitud coseno o normalización AS-Norm para tareas de verificación, identificación y diarización de hablantes. Su interés actual reside en que ofrece un rendimiento en PT-BR superior al checkpoint base sin destilar, con un tamaño lo bastante reducido como para ejecutarse en dispositivos de borde (móviles, SBC, sistemas empotrados).

La ficha se basa exclusivamente en la información publicada en la model card del repositorio de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2-B0 (red neuronal de embeddings de hablante, variante compacta de ReDimNet2) |
| Parametros totales | 1.115.220 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1,0 s a 4,0 s (recomendada) |
| Tipos de cuantizacion | FP32 (único artefacto publicado); no se documentan otras precisiones |
| Idiomas soportados | pt (PT-BR), en, multilingüe |
| Licencia | CC-BY-4.0 (pesos y model card), preservando el aviso MIT de la arquitectura y checkpoints base de PalabraAI/redimnet2 |
| Formato de pesos | ONNX (onnxruntime), FP32 con ejes dinámicos para formas de onda de longitud variable |
| Tamano del artefacto | 5.749.490 bytes (5,75 MB) |
| Entrada | waveform mono 16 kHz float32, shape [batch, num_samples]; normalización recomendada normalize_rms(0.05) con recorte a [-1,0; 1,0] |
| Salida | embedding de hablante de 192 dimensiones (float32); aplicar normalización L2 para similitud coseno / AS-Norm |
| Computo | 0,33 GMACs |
| Modelo base | PalabraAI/redimnet2 (b0-vox2-lm.pt como inicialización; b6-vox2-lm.pt como profesor) |
| SHA-256 | 394200f575320596090e1ae40f52d0303df2e7cb479bc67ff8210c3930ddea8c |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ReDimNet2 en su variante B0, una red convolucional para extracción de embeddings de hablante. El proceso de destilación parte del profesor ReDimNet2-B6 (b6-vox2-lm.pt) e inicializa el estudiante desde ReDimNet2-B0 (b0-vox2-lm.pt). Se congelan el stem y las etapas stage0 y stage1 (156 tensores, 114.972 parámetros) y se ajustan el backbone de stage2 a stage5 (356 tensores, 468.696 parámetros) y la cabeza de proyección (11 tensores, 531.552 parámetros).

El corpus de entrenamiento comprende 102.883 clips de 4 segundos provenientes de 13 fuentes públicas (2.640 hablantes etiquetados y 38.000 clips sin etiquetar de The People's Speech clean/dirty), con muestreo balanceado de datos (K=64 clústeres del profesor, sobremuestreo de PT-BR de 3,5x) y separación estricta de hablantes y corpus respecto a todos los benchmarks de evaluación. La función de pérdida es compuesta: destilación coseno hacia el profesor mediante cabeza MLP descartable (192→384→192, peso 0,50, descartada en la exportación), MSE relacional in-batch (peso 1,50), KL relacional (peso 0,50, tau 0,15), autodestilación EMA(clean)→Student(noisy) con 50% de audio limpio y 50% aumentado (ruido suave/severo y bandpass de códec, peso 0,50), SphereFace2-C sobre hablantes etiquetados (peso 0,30, s=32, lambda=0,7, t=3, m de 0,20 a 0,30 en LMFT) y pérdida de uniformidad gaussiana (peso 0,10, t=2,0). El calendario es de 17 épocas (2 de warmup, 12 principales y 3 de LMFT), seguidas de interpolación de pesos WiSE-FT (alpha=0,65) y recalibración de BatchNorm.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno o AS-Norm sobre los embeddings normalizados.
- Identificación de hablante en conjunto abierto (open-set) con agregación de múltiples turnos.
- Diarización de hablantes en línea (online), evaluada sobre sesiones completas.
- Robustez específica en portugués de Brasil, incluyendo condiciones ruidosas (evaluado a 9 dB de SNR).
- Rendimiento optimizado para enunciados cortos (curva de 1,0 s a 4,0 s).
- Inferencia en tiempo real sobre CPU ARM64 de gama baja mediante ONNX Runtime.
- Soporte multilingüe declarado (pt, en, multilingual), aunque el ajuste fino se centra en PT-BR.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo puramente acústico.

## Casos de uso

- Verificación biométrica de voz en aplicaciones móviles: el modelo convierte un enunciado corto del usuario en un embedding de 192 dimensiones que se compara contra la plantilla registrada, con un EER de 2,552% en LapsBM PT-BR y un tamaño de 5,75 MB que permite incluirlo en el binario de la app.
- Autenticación en dispositivos empotrados ARM64: gracias a su RTF de aproximadamente 0,05 y a un pico de RSS de 217,67 MB, puede ejecutarse en SoCs de gama baja (por ejemplo Unisoc T7250 con 2 núcleos Cortex-A75) para desbloqueo por voz sin conexión.
- Diarización de reuniones y transcripciones: con un Macro-F1 de 94,81% ± 6,46% en LapsBM S01–S15, permite etiquetar quién habla en cada segmento de una grabación multihablante, integrándose en pipelines de transcripción.
- Identificación de locutor en centros de llamadas: la agregación de 3 turnos eleva el KnownOK al 72,95% en el holdout ciego de 60 hablantes, lo que permite enrutar llamadas al agente o al historial correcto.
- Detección de fraude y suplantación de identidad: la verificación 1:1 con AS-Norm y un minDCF(0,01) de 0,3993 en LapsBM permite marcar accesos con voz sospechosa en banca telefónica o soporte.
- Indexación y búsqueda de archivos de audio por hablante: al generar embeddings de 192 dimensiones, se pueden construir índices vectoriales para recuperar todas las intervenciones de una persona en un archivo de audio o archivo de podcasts.
- Control de acceso físico o kioscos interactivos: la baja latencia (81,96 ms p50 para 1,5 s de audio) permite validaciones casi instantáneas en terminales con recursos limitados.
- Preprocesado para pipelines de habla más grandes: los embeddings pueden alimentar sistemas de separación de hablantes, resumen de reuniones o análisis de participación en entornos con ruido.

## Benchmarks y rendimiento

Verificación de hablante (PT-BR e inglés):

| Benchmark | Métrica | Este modelo (B0 destilado) | b0-vox2-lm (zero-shot) |
|---|---|---:|---:|
| LapsBM PT-BR (AS-Norm) | EER / TAR@1% / minDCF(0,01) | 2,552% / 93,54% / 0,3993 | 2,963% / 92,41% / 0,4054 |
| LapsBM Stress 9 dB (AS-Norm) | EER / TAR@1% / minDCF(0,01) | 6,422% / 67,08% / 0,7780 | 7,073% / 62,22% / no disponible |
| Common Voice PT-100 (AS-Norm) | EER / TAR@1% / minDCF(0,01) | 3,500% / 92,83% / 0,2550 | 5,000% / no disponible / no disponible |
| VoxCeleb1-O (37.720 trials, coseno) | EER / TAR@1% / minDCF(0,01) | 2,084% / 96,20% / 0,1989 | 1,580% / 97,74% / 0,1419 |

Curva de duración corta (LapsBM PT-BR, AS-Norm):

| Duración | EER este modelo | TAR@1% este modelo | EER b0-vox2-lm | TAR@1% b0-vox2-lm |
|---|---:|---:|---:|---:|
| 1,0 s | 12,228% | 50,81% | 12,673% | 47,17% |
| 1,5 s | 6,936% | 72,14% | 7,433% | 68,64% |
| 2,0 s | 4,830% | 84,28% | 5,275% | 80,87% |
| 3,0 s | 3,271% | 91,06% | 3,937% | 88,20% |

Holdout ciego de 60 hablantes PT-BR (Common Voice PT, separación por hablante, bootstrap B=2.000, WrongName=0,0%, UnkFA=0,0%): EER de verificación 3,106%; identificación open-set con M=1 turno KnownOK=46,51% (IC 95%: 32,0%–64,0%); con M=3 turnos KnownOK=72,95% (IC 95%: 60,0%–88,0%). Diarización online en LapsBM S01–S15 (validación cruzada de 5 folds): Macro-F1=94,81% ± 6,46%, Collapse=1,36%.

Rendimiento en CPU ARM64 (Unisoc T7250, 2× Cortex-A75, ONNX Runtime 1.32.0 MLAS + KleidiAI, intra_op_num_threads=2, inter_op_num_threads=1, allow_spinning=0): carga en frío p50 de 795,11 ms; latencia p50 de 81,96 ms para 1,5 s de audio (RTF 0,0546); 110,07 ms para 2,0 s (RTF 0,0550); 207,96 ms para 4,0 s en soak y 226,23 ms en matriz (RTF 0,0520); pico de RSS (VmHWM) de 217,67 MB; paridad escritorio vs ARM64 con 0 NaN/Inf y min_cos=0,99999.

Nota de compromiso: la optimización para PT-BR, turnos cortos y ruido incrementa deliberadamente el EER en inglés sobre VoxCeleb1-O (de 1,580% a 2,084% en coseno). La paridad de preprocesado entre normalize_rms(0.05) y normalización de pico se verificó en LapsBM con ΔEER=0,000%.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto es de 5,75 MB en FP32; el pico de memoria residente medido en ARM64 es de 217,67 MB (VmHWM), dominado por el runtime y los buffers de audio más que por los pesos.
- GPU recomendadas: no se documentan requisitos de GPU; el modelo está diseñado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no aporta ventaja significativa dado el tamaño.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, incluso iGPU) y en CPU de gama baja; validado en un SoC ARM64 Unisoc T7250 con 2 núcleos Cortex-A75.
- Opciones de despliegue: ONNX Runtime (MLAS + KleidiAI para ARM64), con ejes dinámicos para formas de onda de longitud variable. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: RTF de aproximadamente 0,052–0,055 en el SoC de referencia; latencia p50 de 81,96 ms para 1,5 s de audio, 110,07 ms para 2,0 s y 207,96 ms para 4,0 s. Carga en frío p50 de 795,11 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Embedding | Contexto / ventana | Rendimiento PT-BR (LapsBM EER) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| ReDimNet2-B0 Distilled PT-BR (este) | 1,11 M | 192-D | 1,0–4,0 s | 2,552% (AS-Norm) | CC-BY-4.0 | ONNX, Hugging Face |
| ReDimNet2-B0 (b0-vox2-lm) | no disponible | no disponible | no disponible | 2,963% (AS-Norm) | MIT (según aviso preservado) | Hugging Face (PalabraAI/redimnet2) |
| ReDimNet2-B6 (b6-vox2-lm, profesor) | no disponible | no disponible | no disponible | no disponible | MIT (según aviso preservado) | Hugging Face (PalabraAI/redimnet2) |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, ECAPA-TDNN o WavLM) en la información proporcionada; por tanto, la comparación se limita a las variantes de la familia ReDimNet2 documentadas en la model card.

## Limitaciones y advertencias

- El ajuste fino está orientado a PT-BR; el rendimiento en inglés empeora respecto al checkpoint base (EER en VoxCeleb1-O de 1,580% a 2,084%), por lo que no es la mejor opción para verificación en inglés.
- El rendimiento cae notablemente en enunciados muy cortos: EER de 12,228% a 1,0 s frente a 3,271% a 3,0 s; se recomienda usar al menos 1,5–2,0 s cuando sea posible.
- En condiciones ruidosas el EER sube a 6,422% a 9 dB, aunque sigue siendo mejor que el checkpoint base.
- La identificación open-set con un único turno es limitada (KnownOK de 46,51%); se recomienda agregar varios turnos (con 3 turnos sube a 72,95%).
- El modelo no genera texto ni razona: cualquier uso que requiera comprensión semántica debe combinarse con otro modelo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en verificación e identificación, especialmente con audio ruidoso o hablantes no vistos.
- Sesgos conocidos: no se documentan análisis de sesgo por género, edad o acento; el corpus incluye fuentes públicas diversas, pero la model card no cuantifica posibles sesgos.
- Licencia CC-BY-4.0 para pesos y model card, con aviso MIT preservado para la arquitectura y checkpoints base; es necesario mantener la atribución correspondiente en usos derivados.
- El único artefacto publicado es FP32 ONNX; no se ofrecen versiones cuantizadas (INT8, FP16), lo que limita optimizaciones adicionales en algunos despliegues.
- La model card no documenta el comportamiento en otras lenguas distintas de pt y en, pese a la etiqueta multilingüe.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RogerioFreitas/redimnet2-b0-distill-ptbr-onnx
- Modelo base: https://huggingface.co/PalabraAI/redimnet2
- Licencia del repositorio: https://huggingface.co/RogerioFreitas/redimnet2-b0-distill-ptbr-onnx/blob/main/LICENSE
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Dataset People's Speech: https://huggingface.co/datasets/MLCommons/peoples_speech
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repos de código o demos adicionales.
