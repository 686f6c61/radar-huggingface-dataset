# SpeechAntiSpoofingBenchmarks/WhisperMFCCMesoNet

## Resumen

WhisperMFCCMesoNet es un contramedida de anti-spoofing de audio (deteccion de deepfakes de voz) publicado por el proyecto SpeechAntiSpoofingBenchmarks. Su objetivo no es generar texto ni audio, sino clasificar una grabacion de voz como genuina o sintetica, un problema creciente a medida que los sistemas text-to-speech y de clonacion de voz se abaratan y resultan mas convincentes.

El modelo combina dos tipos de caracteristicas acusticas: embeddings extraidos de un encoder Whisper junto con coeficientes cepstrales de mel-frecuencia (MFCC) clasicos, que se alimentan a una red neuronal ligera de tipo MesoNet. Esta hibridacion es la innovacion central del trabajo de referencia, "Improved DeepFake Detection Using Whisper Features" (arXiv:2306.01428), que muestra que las representaciones autosupervisadas de Whisper aportan senal complementaria a las caracteristicas espectrales tradicionales.

El repositorio es pequeno (0,3 GB) y se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia sin necesidad de un stack de PyTorch completo. Su relevancia practica radica en que ofrece un detector rapido y ligero, evaluado en una veintena de corpus de referencia (ASVspoof, ADD, InTheWild, SONAR, entre otros), con resultados especialmente fuertes en ASVspoof2021_DF (EER del 0,46 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder Whisper para extraccion de caracteristicas + MFCC + clasificador MesoNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio, no texto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; cuantizacion INT8 posible via tooling ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo clasifica voz, no transcribe; su comportamiento es agnostico al idioma en teoria, sin datos por idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es una pipeline de dos etapas. Primero se extraen caracteristicas del audio: por un lado, embeddings de un encoder Whisper (modelo preentrenado de reconocimiento de voz, reutilizado como extractor de representaciones) y, por otro, MFCC convencionales. Ambas representaciones se concatenan o combinan y se introducen en una red MesoNet, una CNN de pocas capas disenada originalmente para deteccion de deepfakes visuales y adaptada aqui al dominio espectral. El resultado es una puntuacion de autenticidad por utterance.

El trabajo de referencia (arXiv:2306.01428) evalua el uso de caracteristicas Whisper frente a front-ends clasicos en tareas de deteccion de speech deepfake. No se detalla en la informacion disponible el volumen exacto de datos de entrenamiento, la composicion del dataset ni si se aplico aumento de datos o fine-tuning especifico; la model card solo indica la procedencia metodologica y los resultados de evaluacion. Tampoco se documenta si hubo entrenamiento con perdidas adicionales (por ejemplo, metric learning) mas alla de la clasificacion binaria estandar.

## Capacidades

- Clasificacion binaria genuino/sintetico de audio de voz (contramedida anti-spoofing).
- Deteccion de deepfakes de voz generados por TTS y voice conversion.
- Extraccion de caracteristicas basada en Whisper combinada con MFCC, lo que aporta robustez frente a artefactos espectrales.
- Inferencia via ONNX Runtime, sin dependencia obligatoria de frameworks de deep learning pesados.
- Evaluacion multi-corpus: el autor publica EER en mas de 20 conjuntos de test (ASVspoof 2019/2021/5, ADD 2022/2023, InTheWild, SONAR, HABLA, EmoFake, entre otros).
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso; es un clasificador de audio puro.
- No se documentan capacidades multilingues explicitas ni modo thinking.

## Casos de uso

- Verificacion en sistemas de autenticacion por voz: antes de aceptar una muestra biometrica, el modelo puntua si el audio es genuino, mitigando ataques de replay y de sintesis en pipelines de speaker verification.
- Moderacion de contenido en plataformas de audio: filtrado automatico de clips sospechosos de ser generados por IA antes de su publicacion o difusion.
- Analisis forense de grabaciones: apoyo a peritajes que necesitan una primera senal de alarma sobre la autenticidad de una prueba de audio.
- Deteccion de fraude telefonico: integracion en centralitas o gateways VoIP para marcar llamadas con voz sintetica (vishing, suplantacion de identidad).
- Monitorizacion de medios y fact-checking: triaje de audios virales para priorizar la revision humana de posibles deepfakes.
- Investigacion en anti-spoofing: linea base reproducible y ligera (ONNX, 0,3 GB) para comparar nuevos front-ends o tecnicas de aumento de datos frente a los EER publicados.
- Control de calidad en generacion de voz: evaluar si un modelo TTS propio produce muestras demasiado facilmente detectables y ajustar el entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (EER, salvo donde se indica 1-SRR). Menor es mejor en EER.

| Corpus | Metrica | Valor |
|---|---|---|
| ASVspoof2021_DF | EER | 0,46 % |
| ASVspoof2019_LA | EER | 5,83 % |
| ASVspoof2021_LA | EER | 15,96 % |
| ASVspoof5 | EER | 22,55 % |
| InTheWild | EER | 26,72 % |
| SONAR | EER | 49,64 % |
| LibriSeVoc | EER | 15,36 % |
| CD-ADD | EER | 18,90 % |
| CFAD | EER | 31,93 % |
| CVoiceFake_small | EER | 30,19 % |
| DeepVoice | EER | 31,34 % |
| ArAD | EER | 43,80 % |
| DECRO | EER | 30,19 % |
| J-SPAW_LA | EER | 22,50 % |
| ODSS | EER | 32,37 % |
| HABLA | EER | 21,15 % |
| DFADD | EER | 24,13 % |
| PyAra | EER | 15,17 % |
| XMAD | EER | 43,63 % |
| LRLspoof | 1-SRR | 47,62 % |
| ADD22_eval_31 | EER | 23,82 % |
| ADD2023_track12_test_r1 | EER | 43,70 % |
| EmoFake_test | EER | 12,91 % |
| EmoSpoofTTS | 1-SRR | 70,51 % |

No se han publicado en la informacion disponible comparaciones directas con otros sistemas en forma de tabla; el autor remite a la SpeechAntiSpoofingArena para el ranking.

## Requisitos de hardware

- VRAM estimada: muy baja; el repo completo pesa 0,3 GB y el modelo es un clasificador ligero sobre caracteristicas precalculadas o extraidas en linea.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 4 GB o mas de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion en servicios Python, exportacion a TensorRT u OpenVINO si se requiere optimizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por utterance en GPU consumer, pero es una estimacion, no un dato del autor.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto de audio | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| WhisperMFCCMesoNet | Whisper + MFCC + MesoNet | no disponible | MIT | ONNX | EER 0,46 % en ASVspoof2021_DF; 5,83 % en ASVspoof2019_LA |
| AASIST (referencia clasica) | Grafo atencional sobre espectrograma | no disponible | MIT (implementacion publica) | PyTorch | EER tipico bajo en ASVspoof2019_LA; no comparable directamente sin datos en esta ficha |
| Front-ends clasicos (LFCC/CQCC + GMM/CNN) | Caracteristicas espectrales + clasificador | no disponible | variable | variable | EER mas alto que enfoques con Whisper segun el paper de referencia |

No se dispone en la informacion proporcionada de una comparativa numerica homogenea entre estos sistemas; los datos de AASIST y front-ends clasicos no se incluyen aqui para no inventar cifras.

## Limitaciones y advertencias

- Rendimiento muy desigual entre corpus: excelente en ASVspoof2021_DF (0,46 %) pero pobre en SONAR (49,64 %), XMAD (43,63 %) o ADD2023 (43,70 %), lo que indica escasa generalizacion fuera del dominio de entrenamiento.
- Riesgo de falsos positivos y negativos en condiciones acusticas no vistas (ruido, canales telefonicos, codecs agresivos).
- No hay informacion sobre sesgos por idioma, genero, edad o acento; el modelo puede comportarse de forma distinta en hablantes subrepresentados.
- El modelo clasifica, no explica: no proporciona justificacion de la decision, lo que dificulta su uso como unica prueba en contextos forenses.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias de robustez en produccion; se recomienda validacion propia antes de desplegar.
- Al ser un detector, puede ser objeto de ataques adversariales especificos (perturbaciones disenadas para evadir la clasificacion).
- No se documentan limitaciones de longitud de audio ni requisitos exactos de preprocesado (sample rate, normalizacion) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/WhisperMFCCMesoNet
- Paper de referencia: https://arxiv.org/abs/2306.01428
- SpeechAntiSpoofingArena (ranking y demo): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Ficha del sistema en la arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=whisper-mfcc-mesonet
