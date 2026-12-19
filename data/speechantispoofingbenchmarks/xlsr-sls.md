# SpeechAntiSpoofingBenchmarks/XLSR-SLS

## Resumen

XLSR-SLS es un detector de deepfakes de audio (anti-spoofing) construido sobre un front-end auto-supervisado wav2vec 2.0 XLS-R de 300 millones de parametros, acoplado a un clasificador SLS (Sensitive Layer Selection). Lo desarrolla el grupo SpeechAntiSpoofingBenchmarks y corresponde al trabajo "Audio Deepfake Detection with Self-Supervised XLS-R and SLS Classifier" (Zhang, Wen y Hu, ACM MM 2024). El modelo recibe una forma de onda de voz en bruto y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de voz bona fide (autentica), es decir, funciona como clasificador binario de autenticidad.

Su relevancia radica en que aplica el clasificador SLS sobre las 24 capas del transformer de XLS-R, tratandolas como una piramide de caracteristicas y aprendiendo a ponderarlas, en lugar de usar solo la representacion de la ultima capa. El modelo se distribuye en formato ONNX (repo de 2,9 GB) bajo licencia MIT y se evalua de forma publica en el espacio SpeechAntiSpoofingArena, con resultados muy fuertes en ASVspoof2019_LA (EER del 0,23 %) y HABLA (EER del 1,59 %), aunque con degradacion notable en conjuntos mas dificiles como ArAD (31,2 %) o DeepVoice (27,07 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R (300M) + clasificador SLS |
| Parametros totales | aproximadamente 300 millones (front-end XLS-R) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana por utterance) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datos multilingues XLS-R; idiomas concretos no especificados) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo combina un front-end auto-supervisado XLS-R de 300 millones de parametros (wav2vec 2.0 preentrenado en habla multilingue) con el clasificador SLS. SLS, Sensitive Layer Selection, trata las 24 capas del transformer de XLS-R como una piramide de caracteristicas y aprende pesos para seleccionar y combinar las capas mas informativas para la tarea de deteccion, en lugar de basarse unicamente en la ultima capa. El resultado es una puntuacion continua donde valores mas altos corresponden a voz bona fide.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un clasificador). El trabajo de referencia es "Audio Deepfake Detection with Self-Supervised XLS-R and SLS Classifier" (Zhang, Wen y Hu, ACM MM 2024), con codigo publico en GitHub.

## Capacidades

- Deteccion de audio deepfake / anti-spoofing: clasifica una forma de onda de voz como bona fide o spoof.
- Salida de puntuacion continua (mayor valor = mas bona fide), utilizable con umbral configurable.
- Operacion sobre audio en bruto (raw waveform), sin necesidad de extraccion manual de caracteristicas.
- Evaluacion en multiples benchmarks: ASVspoof2019_LA, ASVspoof2021_LA/DF, ASVspoof5, InTheWild, ADD, DFADD, HABLA, entre otros.
- No es un modelo generativo: no produce texto, no tiene tool calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio generativo.

## Casos de uso

- Verificacion antifraude en banca y telefonia: puntuar llamadas entrantes para detectar voz sintetica antes de autorizar operaciones, usando la puntuacion continua con un umbral ajustado al riesgo.
- Proteccion de sistemas de verificacion de locutor (ASV): actuar como contramedida que filtra intentos de spoof antes de que lleguen al verificador biometrico, alineado con los benchmarks ASVspoof.
- Moderacion de contenido en plataformas de audio: analizar clips subidos por usuarios para marcar posibles deepfakes de voz en revision humana.
- Monitorizacion de medios y desinformacion: procesar audio de noticias, podcasts o redes para detectar clips manipulados generados por TTS o clonacion de voz.
- Evaluacion de calidad de datos de entrenamiento: filtrar muestras sinteticas o sospechosas en pipelines de construccion de datasets de voz.
- Investigacion en anti-spoofing: usar el modelo como sistema de referencia en el espacio SpeechAntiSpoofingArena para comparar nuevos detectores.
- Integracion en pipelines de autenticacion por voz en dispositivos: al distribuirse en ONNX, puede ejecutarse en entornos con restricciones de framework.

## Benchmarks y rendimiento

Resultados publicados en la model card (EER, salvo indicacion; menor es mejor; en LRLspoof y EmoSpoofTTS se reporta 1-SRR):

| Benchmark | Metrica | Valor |
|---|---|---|
| ASVspoof2019_LA | EER | 0,23 % |
| ASVspoof2021_LA | EER | 7,39 % |
| ASVspoof2021_DF | EER | 3,93 % |
| InTheWild | EER | 7,46 % |
| CD-ADD | EER | 9,81 % |
| SONAR | EER | 24,19 % |
| LibriSeVoc | EER | 1,86 % |
| CFAD | EER | 12,81 % |
| CVoiceFake_small | EER | 10,53 % |
| ASVspoof5 | EER | 18,76 % |
| LRLspoof | 1-SRR | 19,68 % |
| ADD22_eval_31 | EER | 14,31 % |
| DeepVoice | EER | 27,07 % |
| ArAD | EER | 31,2 % |
| DECRO | EER | 12,1 % |
| J-SPAW_LA | EER | 8,7 % |
| ODSS | EER | 25,47 % |
| HABLA | EER | 1,59 % |
| DFADD | EER | 7,48 % |
| PyAra | EER | 5,24 % |
| XMAD | EER | 15,27 % |
| ADD2023_track12_test_r1 | EER | 19,37 % |
| EmoFake_test | EER | 0,61 % |
| EmoSpoofTTS | 1-SRR | 62,12 % |

No se han publicado en la informacion disponible comparativas numericas directas con otros modelos concretos; el espacio SpeechAntiSpoofingArena permite consultar ranking y tier del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un front-end XLS-R de 300M y pesos ONNX, el repo ocupa 2,9 GB, por lo que cabe holgadamente en GPUs consumer de 8 GB o mas en precision estandar.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM para lotes pequenos; A100/H100 solo necesarias para procesamiento masivo por lotes.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060/4060 (8 GB) o superiores.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numericos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio autor mantiene el espacio SpeechAntiSpoofingArena, donde XLSR-SLS se compara con otros sistemas de anti-spoofing mediante ranking y tier, pero no se incluyen aqui sus cifras.

## Limitaciones y advertencias

- Rendimiento muy variable segun el dominio: excelente en ASVspoof2019_LA (0,23 % EER) pero debil en ArAD (31,2 %), DeepVoice (27,07 %), ODSS (25,47 %) y SONAR (24,19 %), lo que sugiere poca generalizacion a ciertos ataques y condiciones.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario con puntuacion continua, requiere calibracion de umbral por caso de uso; no se documentan curvas ROC ni tasas a umbrales concretos.
- Sesgos conocidos: no documentados; al heredar el preentrenamiento multilingue de XLS-R, el comportamiento puede variar segun idioma y acento, pero no se especifican los idiomas cubiertos.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no obstante, el modelo se distribuye como benchmark de investigacion y no se documentan garantias de produccion.
- Caveats para produccion: repo de 2,9 GB en ONNX; no se documentan requisitos de preprocesado (frecuencia de muestreo, duracion maxima de audio) en la informacion disponible, por lo que deben consultarse en el codigo de referencia.
- No es un modelo generativo ni conversacional; no debe esperarse soporte de texto, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/XLSR-SLS
- Codigo de referencia: https://github.com/QiShanZhang/SLSforASVspoof
- SpeechAntiSpoofingArena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=xlsr-sls
