# SpeechAntiSpoofingBenchmarks/UTCN-XLSR2B-LogReg

## Resumen

UTCN-XLSR2B-LogReg es un detector de audio falsificado (anti-spoofing) empaquetado por el proyecto Speech Anti-Spoofing Benchmarks para su participacion en la Speech Anti-Spoofing Arena. El sistema no es un modelo generativo, sino un clasificador binario que distingue voz real (bona fide) de voz sintetica o manipulada. Se construye sobre el codificador wav2vec 2.0 XLS-R 2B, congelado y truncado a sus primeras 9 capas transformer, sobre cuyas representaciones (1920 dimensiones, con mean-pooling temporal) se entrena una regresion logistica. El trabajo subyacente es de Combei et al. (Interspeech 2025), con enfoque data-centric y validacion en condiciones reales.

La relevancia actual radica en la explosion de deepfakes de voz y en la necesidad de detectores robustos que generalicen fuera de los corpus de entrenamiento. Este wrapper destaca por su rendimiento en el conjunto In-the-Wild (EER del 0,37 %) y por combinar un backbone autosupervisado multilingue de gran tamano con un cabezal lineal extremadamente simple, lo que lo hace interpretable y reproducible.

El repositorio de Hugging Face no aloja los pesos: el autor original no concede licencia para redistribuirlos, por lo que solo se enlaza el checkpoint original. El paquete incluye la logica de inferencia, la configuracion de preprocesado y los resultados de evaluacion por dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R 2B truncado a 9 capas transformer + mean-pooling temporal + regresion logistica (C=1e6) |
| Parametros totales | 433,05 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 4 s en la Arena (primeros 64600 muestras); el app.py original puntua segmentos de hasta 60 s |
| Tipos de cuantizacion | FP32 (TF32 desactivado, atencion eager); no se documentan otras |
| Idiomas soportados | no disponible (el backbone XLS-R es multilingue, pero no se detalla cobertura) |
| Licencia | other (sin licencia explicita para los pesos; no se redistribuyen) |
| Formato de pesos | checkpoint PyTorch del autor original (no re-alojado); el repo contiene codigo y configuracion (0,2 GB) |

## Arquitectura y entrenamiento

El sistema congela el checkpoint "wav2vec2-xls-r-2b_truncated" del autor, que corresponde a las primeras 9 capas transformer de XLS-R 2B. Las caracteristicas se extraen de `hidden_states[9]` (salida de la capa 9 tras el LayerNorm final del encoder), se agregan con mean-pooling temporal para obtener un vector de 1920 dimensiones y se clasifican con una regresion logistica entrenada con C=1e6. La puntuacion final se reescala con un MinMax scaler del autor; valores mas altos indican voz bona fide (clase 1 = real). El preprocesado aplica normalizacion por enunciado a media cero y varianza unitaria, con entrada a 16 kHz.

El entrenamiento del cabezal se realizo sobre la union depurada por margen de siete corpus cientificos ("ALL"): ASVspoof 2019 LA, FoR-norm, un subconjunto de ASVspoof 2021, TIMIT-TTS, ODSS, MLAAD v5 + M-AILABS y ASVspoof 5 train/dev. Es importante senalar que se usaron todos los splits, incluidos los de test, de ASVspoof 2019 LA, FoR, ASVspoof 2021 DF y ODSS, por lo que la Arena marca esos conjuntos como no aplicables por solapamiento con entrenamiento. La configuracion liberada se selecciono sobre In-the-Wild. No se emplearon tecnicas de RLHF ni DPO (no es un modelo generativo).

## Capacidades

- Deteccion binaria de voz real frente a voz sintetica o manipulada (anti-spoofing / deepfake detection).
- Puntuacion continua calibrada (MinMax) con umbral derivado del EER en DeepVoice.
- Procesamiento de audio a 16 kHz con padding por repeticion para clips cortos.
- Evaluacion en segmentos de hasta 60 s en la implementacion original.
- Backbone multilingue (XLS-R) que aporta representaciones robustas a distintas lenguas, aunque no se documenta cobertura oficial.
- Inferencia en FP32 con atencion eager; existe una clase equivalente en TensorRT reportada por el autor.
- No soporta tool calling, agentes, generacion de texto ni vision: es exclusivamente un clasificador de audio.

## Casos de uso

- Moderacion de contenido en plataformas de audio: filtrar llamadas, notas de voz o podcasts generados sinteticamente antes de su publicacion, usando la puntuacion continua para priorizar revision humana.
- Verificacion en banca y telecomunicaciones: autenticacion por voz con capa anti-spoofing que detecta reproducciones o sintesis, aprovechando su bajo EER en In-the-Wild (0,37 %).
- Analisis forense de evidencia sonora: puntuar grabaciones sospechosas en peritajes, con segmentacion manual de hasta 60 s por fragmento.
- Monitorizacion de campanas de desinformacion: procesar lotes de audios virales para identificar voces clonadas y priorizar su verificacion.
- Investigacion en deteccion de deepfakes: servir como baseline fuerte y reproducible en la Speech Anti-Spoofing Arena para comparar nuevos sistemas.
- Filtrado previo en pipelines de ASR o diarizacion: descartar segmentos sinteticos antes de transcribir, reduciendo ruido en datasets de entrenamiento.
- Control de calidad de datasets de voz: detectar muestras generadas por TTS que contaminen corpus de habla real.

## Benchmarks y rendimiento

Resultados de la Speech Anti-Spoofing Arena (EER %, menor es mejor; EmoSpoofTTS y LRLspoof usan 1-SRR % en el umbral EER de DeepVoice):

| Conjunto de evaluacion | EER % |
|---|---|
| ASVspoof2019_LA | 2,43 (marcado n/a* por solapamiento) |
| ASVspoof2021_LA | 7,92 |
| ASVspoof2021_DF | 4,08 (marcado n/a* por solapamiento) |
| ASVspoof5 | 12,68 |
| InTheWild | 0,37 |
| ADD22_eval_31 | 3,66 |
| ADD2023_track12_test_r1 | 12,08 |
| CFAD | 7,68 |
| CD-ADD | 1,45 |
| CVoiceFake_small | 8,21 |
| DeepVoice | 5,40 |
| LibriSeVoc | 1,06 |
| SONAR | 4,78 |
| ArAD | 8,07 |

No se dispone de resultados de MMLU, HumanEval ni GSM8K por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB en FP32 para los 433 M de parametros del backbone truncado, mas overhead de activaciones para segmentos de 4 s.
- GPU recomendadas: RTX 4070 Ti SUPER, RTX 5060 Ti y RTX 4060 Ti (usadas por el autor en la evaluacion); cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en tarjetas de gama media como RTX 3060, 4060 o superiores.
- Opciones de despliegue: PyTorch nativo (wrapper incluido) y clase drop-in en TensorRT reportada por el autor; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput: no disponibles de forma oficial; el autor reporta coincidencia entre PyTorch y TensorRT (|dEER| <= 0,25, Spearman >= 0,999) en el conjunto completo J-SPAW_LA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UTCN-XLSR2B-LogReg | 433,05 M | 4 s (Arena) / 60 s (app) | XLS-R 2B truncado + regresion logistica | other (sin licencia para pesos) | Pesos no re-alojados; solo enlace |
| AASIST y variantes | no disponible | segmentos cortos | Red neuronal anti-spoofing especifica | habitualmente abierta | repositorios publicos |
| wav2vec 2.0 + clasificador (baselines ASVspoof) | variable | variable | Backbone SSL + cabezal | variable | ampliamente disponible |

No se dispone de datos comparativos homogeneos de EER entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Solapamiento de entrenamiento: se usaron todos los splits (incluido test) de ASVspoof 2019 LA, FoR, ASVspoof 2021 DF y ODSS, por lo que sus metricas no son validas como evaluacion independiente.
- Sin licencia explicita: el autor original no concede licencia para los pesos, lo que impide su redistribucion y limita el uso comercial sin autorizacion.
- Rendimiento desigual: EER elevados en ASVspoof5 (12,68 %), ADD2023 (12,08 %) y CVoiceFake (8,21 %) indican menor robustez ante ataques desconocidos.
- Riesgo de falsos negativos y positivos en condiciones acusticas adversas (ruido, reverberacion, codecs) no cubiertas en el entrenamiento.
- Sesgos derivados de los corpus cientificos usados: posible infrarrepresentacion de lenguas de bajos recursos y de voces no estandar.
- Limitacion de contexto: el cap de 4 s en la Arena puede degradar la deteccion en grabaciones largas; el app original admite hasta 60 s por segmento.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta agentes; cualquier expectativa en ese sentido es erronea.
- Despliegue en FP32 con atencion eager; no se documentan versiones cuantizadas ni optimizadas fuera de TensorRT.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/UTCN-XLSR2B-LogReg
- Speech Anti-Spoofing Arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Checkpoint original del autor: https://huggingface.co/DavidCombei/deepfake-detection/tree/5f39744bc81762529e19f76e2bb7318e7e69f3fb/audio-detection_core/model
- Codigo del autor (app.py): https://huggingface.co/DavidCombei/deepfake-detection/blob/5f39744bc81762529e19f76e2bb7318e7e69f3fb/audio-detection_core/app.py
- Paper (Interspeech 2025): https://arxiv.org/abs/2506.09606
