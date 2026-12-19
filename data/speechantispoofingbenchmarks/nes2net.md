# SpeechAntiSpoofingBenchmarks/Nes2Net

## Resumen

Nes2Net es un modelo de deteccion de ataques de suplantacion de voz (anti-spoofing) y de audio generado por IA, desarrollado por el grupo SpeechAntiSpoofingBenchmarks. Se trata de un detector binario que recibe una onda de voz cruda y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de que la grabacion sea bona fide (voz real) frente a spoof (voz sintetica o manipulada). El modelo combina un front-end auto-supervisado wav2vec 2.0 (XLS-R de 300 millones de parametros) afinado de extremo a extremo con un back-end ligero Nes2Net-X de arquitectura Res2Net anidada, que opera directamente sobre las caracteristicas del modelo fundacional sin cuello reductor de dimensionalidad y con solo unos 0,51 millones de parametros en el back-end.

Es relevante porque aborda uno de los problemas practicos mas acuciantes de la verificacion de locutor y de los sistemas biométricos por voz: la deteccion de deepfakes de audio y de ataques de sintesis o conversion de voz. El modelo se publica en formato ONNX y con licencia MIT, lo que facilita su integracion en pipelines de produccion. Su referencia academica es el articulo "Nes2Net: A Lightweight Nested Architecture for Foundation Model Driven Speech Anti-Spoofing" (Liu, Truong, Das, Lee y Li, IEEE T-IFS 2025), y viene acompanado de una arena publica de evaluacion con resultados en mas de veinte conjuntos de datos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R 300M (front-end) + Nes2Net-X con Res2Net anidado (back-end) |
| Parametros totales | no disponible (back-end: ~0,51 M; front-end XLS-R: ~300 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada | onda de voz cruda (raw speech waveform) |
| Salida | puntuacion escalar (mayor = mas bona fide) |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas acopladas de extremo a extremo. El front-end es un wav2vec 2.0 XLS-R de 300 millones de parametros, preentrenado de forma auto-supervisada sobre audio multilingue y afinado conjuntamente con el back-end para la tarea de anti-spoofing. El back-end es Nes2Net-X, una arquitectura de tipo Res2Net anidada que procesa directamente las representaciones del modelo fundacional sin una capa intermedia de reduccion de dimensionalidad, lo que constituye la principal innovacion del trabajo. Con solo aproximadamente 0,51 millones de parametros en el back-end, el diseno busca mantener la capacidad discriminativa del modelo fundacional mientras anade un coste computacional minimo.

La model card no detalla el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de refuerzo como RLHF o DPO. El modelo se distribuye como artefacto ONNX, lo que sugiere un flujo de exportacion orientado a inferencia en produccion mas que a reentrenamiento. La referencia completa del metodo es el articulo de IEEE T-IFS 2025 citado en la model card.

## Capacidades

- Deteccion de audio sintetico y de ataques de suplantacion de voz (spoofing) a partir de una onda de voz cruda.
- Clasificacion binaria bona fide frente a spoof mediante una puntuacion escalar continua.
- Evaluado en mas de veinte conjuntos de datos de referencia de la comunidad anti-spoofing, incluyendo ASVspoof 2019 y 2021, ASVspoof5, InTheWild, ADD2022, ADD2023, DFADD, HABLA, EmoFake y otros.
- Funciona sobre audio independientemente del idioma, al estar basado en un modelo fundacional multilingue XLS-R.
- Inferencia en formato ONNX, adecuada para despliegue en entornos con runtime ONNX.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales mas alla del audio.

## Casos de uso

- Verificacion de locutor en sistemas biométricos: el modelo se coloca como filtro previo o posterior a un sistema de reconocimiento de locutor para rechazar grabaciones sinteticas o convertidas, usando la puntuacion de bona fide como umbral de decision.
- Proteccion de call centers y atencion al cliente telefonica: analizar en tiempo real o en diferido las grabaciones entrantes para detectar intentos de fraude por voz clonada antes de autorizar operaciones.
- Moderacion de contenido en plataformas de audio: clasificar automaticamente clips subidos por usuarios para marcar posibles deepfakes de voz antes de su publicacion.
- Analisis forense de audio: apoyo a peritajes donde se necesita una medida objetiva y reproducible de la probabilidad de que una grabacion sea sintetica.
- Evaluacion de sistemas TTS y de clonacion de voz: usar el modelo como discriminador de referencia para medir la calidad o la detectabilidad de voces generadas por modelos propios.
- Filtrado en pipelines de datos de entrenamiento: descartar muestras de audio sintetico en la construccion de corpus de voz para entrenar modelos de reconocimiento o de sintesis.
- Investigacion en anti-spoofing: el modelo sirve como linea base publica con resultados en la arena de SpeechAntiSpoofingBenchmarks para comparar nuevos detectores.

## Benchmarks y rendimiento

Los resultados publicados en la model card, expresados como tasa de error igual (EER) o como 1-SRR, son los siguientes:

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| ASVspoof2019_LA | EER | 0,13 % |
| ASVspoof2021_LA | EER | 6,14 % |
| ASVspoof2021_DF | EER | 3,61 % |
| InTheWild | EER | 8,48 % |
| CD-ADD | EER | 20,55 % |
| SONAR | EER | 33,33 % |
| LibriSeVoc | EER | 3,07 % |
| CFAD | EER | 18,06 % |
| CVoiceFake_small | EER | 13,92 % |
| ASVspoof5 | EER | 22,25 % |
| LRLspoof | 1-SRR | 25,27 % |
| ADD22_eval_31 | EER | 26,58 % |
| DeepVoice | EER | 28,66 % |
| ArAD | EER | 29,84 % |
| DECRO | EER | 12,43 % |
| J-SPAW_LA | EER | 11,25 % |
| ODSS | EER | 29,91 % |
| HABLA | EER | 1,98 % |
| DFADD | EER | 11,52 % |
| PyAra | EER | 4,01 % |
| XMAD | EER | 16,23 % |
| ADD2023_track12_test_r1 | EER | 21,42 % |
| EmoFake_test | EER | 1,25 % |
| EmoSpoofTTS | 1-SRR | 43,2 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos concretos; la model card enlaza a una arena publica donde se puede consultar el ranking y el tier del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 2,7 GB, lo que da una cota superior del peso en disco del artefacto ONNX; con un front-end XLS-R de 300 M de parametros, la huella en memoria es del orden de cientos de MB a unos pocos GB segun precision.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es razonable esperar que funcione en GPU de gama media, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos minimos.
- Opciones de despliegue: al distribuirse en ONNX, es compatible con runtimes ONNX (ONNX Runtime, entre otros). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de una comparativa directa con otros detectores de anti-spoofing (por ejemplo, AASIST, RawNet2 o variantes basadas en wav2vec 2.0). La model card remite a la arena publica de SpeechAntiSpoofingBenchmarks, donde el sistema aparece junto a otros y se le asigna un tier y un ranking, pero esos valores no se incluyen en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nes2Net | ~300 M (front-end) + ~0,51 M (back-end) | no disponible | EER 0,13 % en ASVspoof2019_LA | MIT | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento cae de forma marcada en conjuntos de evaluacion mas dificiles: la EER llega al 33,33 % en SONAR, 29,91 % en ODSS, 29,84 % en ArAD y 28,66 % en DeepVoice, frente al 0,13 % en ASVspoof2019_LA. No debe asumirse una precision uniforme en dominios no vistos.
- La model card no documenta sesgos conocidos, pero al ser un detector entrenado sobre corpus de voz, puede presentar sesgos por idioma, acento, genero o calidad de grabacion no evaluados explicitamente.
- Riesgo de falsos positivos y falsos negativos: al ser un clasificador binario con umbral, la eleccion del punto de operacion afecta criticamente a la tasa de error; no se proporciona una calibracion recomendada.
- No se especifican limitaciones de longitud de audio ni de frecuencia de muestreo en la informacion disponible, aunque el uso de XLS-R implica restricciones tipicas de audio de 16 kHz.
- La licencia MIT permite uso comercial sin restricciones de atribucion mas alla de la propia licencia, pero no hay declaraciones de responsabilidad sobre el uso en sistemas de seguridad.
- No se documentan requisitos de preprocesado (normalizacion, resampleado, recorte) en la informacion disponible; usarlo en produccion requiere verificar el pipeline de entrada esperado por el artefacto ONNX.
- El modelo no es un sistema de verificacion de locutor por si mismo: solo produce una puntuacion de autenticidad, no identifica al hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/Nes2Net
- Arena de evaluacion: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Articulo de referencia (arXiv): https://arxiv.org/abs/2504.05657
- Publicacion en IEEE T-IFS 2025: "Nes2Net: A Lightweight Nested Architecture for Foundation Model Driven Speech Anti-Spoofing" (Liu, Truong, Das, Lee y Li).
