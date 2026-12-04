# SpeechAntiSpoofingBenchmarks/AASIST-L

## Resumen
AASIST-L es la variante ligera de AASIST (Audio Anti-Spoofing using Integrated Spectro-Temporal Graph Attention Networks), un sistema de deteccion de voz sintetica y deepfakes de audio presentado por Jung et al. en ICASSP 2022. Lo desarrolla el grupo Clova AI de Naver, y este repositorio concreto lo publica SpeechAntiSpoofingBenchmarks como checkpoint de referencia para su arena de evaluacion. Resuelve el problema de distinguir audio bona fide (voz real) de audio spoofed (TTS, voice conversion, replay), una tarea critica para la seguridad de sistemas de verificacion de hablante y para la deteccion de desinformacion audiovisual.

El modelo recibe una forma de onda de voz en bruto y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de audio genuino. Frente a AASIST completo, la variante L reduce el numero de canales y la anchura de las capas para abaratar inferencia, a costa de una perdida de rendimiento fuera de dominio que resulta muy marcada en los benchmarks modernos.

El checkpoint se distribuye en formato ONNX (repo de 0,2 GB) y esta pensado como linea base historica: obtiene un EER del 0,99 % en ASVspoof2019 LA, pero degrada hasta el 28-57 % en conjuntos de evaluacion recientes como ASVspoof5, InTheWild o CVoiceFake, lo que lo hace inadecuado como unico detector en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con graph attention spectro-temporal (SincNet + HS-GAL + graph pooling), variante ligera |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa segmentos de forma de onda; el checkpoint upstream se entrena con recortes de 4 s aprox.) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (depende del dominio acustico, no del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
AASIST combina un front-end SincNet que aprende filtros de banda sobre la forma de onda en bruto, una pila de bloques residuales con self-attention, y un modulo de graph attention heterogeneo (HS-GAL) que modela simultaneamente relaciones espectrales y temporales mediante dos subgrafos y un nodo maestro que los integra. La variante L reduce canales y dimensiones ocultas respecto al AASIST original, lo que rebaja el coste computacional pero limita la capacidad de generalizacion.

El checkpoint publicado corresponde al preentrenamiento sobre ASVspoof2019 LA (train) del repositorio clovaai/aasist, sin reentrenamiento adicional por parte del publicador de este repo. No se detalla en la informacion disponible el numero exacto de tokens ni la composicion completa del dataset, aunque la literatura del paper describe entrenamiento con audio bona fide y ataques TTS/VC del corpus ASVspoof2019 LA. No consta RLHF ni ajuste por preferencias, al no ser un modelo generativo.

## Capacidades
- Deteccion binaria de audio spoofed frente a bona fide a partir de forma de onda en bruto.
- Salida de una puntuacion continua (mayor = mas genuino) apta para umbralizar.
- Deteccion de ataques de sintesis de voz (TTS) y conversion de voz (VC) en el dominio de ASVspoof2019 LA.
- Inferencia via ONNX Runtime, sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, agentes, generacion de texto, vision ni audio generativo.
- No es multilingue en sentido estricto: la decision depende de artefactos acusticos, no de la lengua.
- No dispone de modo thinking ni de capacidades multimodales.

## Casos de uso
- Linea base en investigacion de anti-spoofing: usar el checkpoint como referencia minima contra la que comparar detectores nuevos sobre ASVspoof2019 LA, donde su EER del 0,99 % es competitivo.
- Filtro de primera etapa en pipelines de verificacion de hablante: descartar muestras claramente sinteticas antes de invocar un detector mas caro, aceptando su alta tasa de error fuera de dominio.
- Pruebas de regresion de infraestructura: validar que un pipeline ONNX de audio (preprocesado, inferencia, umbral) funciona correctamente antes de sustituir el modelo por uno mas moderno.
- Docencia y demostraciones: ilustrar el funcionamiento de graph attention networks aplicadas a audio con un modelo pequeno y de licencia permisiva.
- Auditoria de conjuntos de datos: detectar contaminacion por muestras TTS/VC en corpus de entrenamiento de ASR o de hablante, restringido a dominios similares a ASVspoof2019 LA.
- Evaluacion comparativa en la SpeechAntiSpoofingArena: obtener una referencia publica de un modelo de 2022 frente a detectores recientes en mas de veinte conjuntos de test.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| ASVspoof2019 LA | EER % | 0,99 |
| ASVspoof2021 LA | EER % | 13,15 |
| ASVspoof2021 DF | EER % | 15,96 |
| InTheWild | EER % | 44,45 |
| CD-ADD | EER % | 50,72 |
| SONAR | EER % | 51,55 |
| LibriSeVoc | EER % | 37,07 |
| CFAD | EER % | 47,40 |
| CVoiceFake_small | EER % | 57,45 |
| ASVspoof5 | EER % | 37,53 |
| DeepVoice | EER % | 49,68 |
| ArAD | EER % | 47,52 |
| DECRO | EER % | 28,99 |
| J-SPAW_LA | EER % | 40,26 |
| ODSS | EER % | 47,14 |
| HABLA | EER % | 34,84 |
| DFADD | EER % | 32,72 |
| PyAra | EER % | 30,78 |
| XMAD | EER % | 50,38 |
| LRLspoof | 1-SRR % | 31,86 |
| ADD22_eval_31 | EER % | 28,26 |
| ADD2023_track12_test_r1 | EER % | 45,43 |
| EmoFake_test | EER % | 12,63 |
| EmoSpoofTTS | 1-SRR % | 69,08 |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint ONNX de 0,2 GB; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime. Para lotes grandes, cualquier GPU moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, en todas las gamas, incluidas integradas.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), integracion en servicios Python, contenedores ligeros. No hay pesos GGUF ni soporte nativo en vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por segmento en CPU, pero no se aporta medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EER ASVspoof2019 LA | Licencia | Formato |
|---|---|---|---|---|---|
| AASIST-L (este) | no disponible | no disponible | 0,99 % | MIT | ONNX |
| AASIST (completo) | no disponible | no disponible | mejor que L segun el paper, valor no disponible aqui | MIT (repo clovaai) | PyTorch |
| RawNet2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Wav2Vec2-AASIST | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Generalizacion muy pobre fuera de dominio: EER superior al 28 % en la mayoria de conjuntos modernos y cercano al 50 % en varios, lo que invalida su uso como detector unico en produccion.
- Sesgo hacia el dominio de entrenamiento (ASVspoof2019 LA): puede fallar sistematicamente ante codecs, idiomas o condiciones acusticas no vistas.
- Riesgo elevado de falsos negativos y falsos positivos con deepfakes generados por modelos recientes (difusion, TTS neuronales de ultima generacion).
- No es un modelo generativo: no admite prompting, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.
- La licencia MIT permite uso comercial, pero el autor del repo no ofrece garantias; conviene verificar la procedencia del checkpoint upstream.
- El umbral de decision no viene calibrado en la model card; hay que ajustarlo por dominio.
- No se documentan sesgos demograficos ni por idioma; la evaluacion disponible no los cubre.

## Enlaces
- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/AASIST-L
- Repositorio de codigo: https://github.com/clovaai/aasist
- Paper: https://arxiv.org/abs/2110.01200
- SpeechAntiSpoofingArena (evaluacion): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=aasist-l
