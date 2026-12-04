# SpeechAntiSpoofingBenchmarks/RawTFNet

## Resumen

RawTFNet es una red neuronal convolucional (CNN) ligera que opera directamente sobre la forma de onda de audio en bruto para detectar voz sintetica o manipulada (audio anti-spoofing, tambien conocido como deteccion de deepfakes de voz). Lo proponen Xiao, Dang y Das en el articulo "RawTFNet: A Lightweight CNN Architecture for Speech Anti-spoofing" (2025) y este repositorio lo publica el proyecto SpeechAntiSpoofingBenchmarks como punto de referencia dentro de su arena de evaluacion. El modelo recibe una onda de voz y devuelve una puntuacion donde un valor mayor indica mayor probabilidad de que la muestra sea genuina (bona fide).

Su interes practico radica en el tamano: apenas 177.540 parametros (0,178 M), sin necesidad de extraccion previa de caracteristicas como MFCC o espectrogramas, lo que lo hace extremadamente barato de ejecutar. Frente a los sistemas de deteccion de deepfakes basados en modelos grandes, RawTFNet sirve como baseline reproducible y como candidato para despliegue en entornos con recursos limitados, aunque su robustez cae de forma notable en dominios alejados del conjunto de entrenamiento (ASVspoof2019 LA), como muestran sus tasas de error en benchmarks cross-dataset.

El modelo se distribuye en formato ONNX y con licencia MIT, lo que facilita su integracion en pipelines de produccion. Es relevante ahora porque el ecosistema de deteccion de voz sintetica necesita referencias ligeras y auditables frente a la explosion de generadores TTS y de clonacion de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sobre forma de onda en bruto (raw waveform), propuesta en RawTFNet (Xiao, Dang & Das, 2025) |
| Parametros totales | 177.540 (0,178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | no disponible (independiente del idioma en teoria, entrena sobre ASVspoof2019 LA) |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,2 GB); el checkpoint original es `Best_RawTFNet_32.pth` |
| Entrada | onda de audio en bruto (raw speech waveform) |
| Salida | puntuacion continua (mayor = mas bona fide) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

RawTFNet es una CNN ligera que consume directamente la senal de audio sin pasar por un front-end de caracteristicas (no hay MFCC, no hay espectrograma mel). Esta decision reduce la latencia y el coste computacional, y elimina la dependencia de un extractor concreto, a costa de que la red tenga que aprender por si misma las representaciones temporales y espectrales relevantes. Con 0,178 M de parametros, el modelo esta disenado para inferencia muy barata, incluso en CPU.

Segun la model card, el modelo se entrena y evalua principalmente sobre ASVspoof2019 LA (Logical Access), donde alcanza un EER del 1,99 %. No se detalla en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, RLHF/DPO (no aplicables aqui) u otras innovaciones. El checkpoint publicado es `Best_RawTFNet_32.pth` y el repositorio incluye la version ONNX lista para inferencia.

## Capacidades

- Deteccion de audio deepfake / anti-spoofing: clasifica una onda de voz como genuina o sintetica devolviendo una puntuacion continua.
- Operacion sobre waveform en bruto: no requiere extraccion previa de caracteristicas acusticas.
- Inferencia ligera: 0,178 M de parametros, viable en CPU y en dispositivos con recursos limitados.
- Formato ONNX: portable entre runtimes (onnxruntime, etc.) y facil de desplegar.
- Independiente del idioma en diseno (procesa senal acustica, no texto), aunque su entrenamiento se centra en ASVspoof2019 LA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador binario/puntuador de audio.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Filtro previo en plataformas de voz: puntuar llamadas o mensajes de voz entrantes para marcar posibles muestras sinteticas antes de un analisis mas profundo, aprovechando su bajo coste de inferencia.
- Baseline en investigacion de anti-spoofing: servir como referencia reproducible en experimentos de deteccion de deepfakes de voz, dado que el proyecto lo integra en la SpeechAntiSpoofingArena con metricas EER publicadas en multiples datasets.
- Deteccion en dispositivos edge: al tener 0,178 M de parametros y formato ONNX, puede ejecutarse en moviles, Raspberry Pi o navegadores mediante onnxruntime-web para prefiltrar audio localmente.
- Monitorizacion de contenidos en podcasts y medios: procesar lotes de audio para senalar segmentos sospechosos de sintesis antes de la revision humana.
- Verificacion en pipelines de autenticacion por voz: capa adicional de defensa frente a ataques de replay o voz clonada, combinada con un sistema ASV (speaker verification).
- Analisis forense de audio: herramienta de triaje para peritajes que necesiten una primera puntuacion objetiva antes de un analisis mas costoso.
- Evaluacion comparativa de generadores TTS: usar la puntuacion del modelo como metrica auxiliar de "realismo" al comparar sistemas de sintesis.

## Benchmarks y rendimiento

Resultados de EER (%) publicados en la model card (menor es mejor; en LRLspoof y EmoSpoofTTS se reporta 1-SRR %, donde mayor es mejor):

| Dataset | Metrica | Valor |
|---|---|---|
| ASVspoof2019 LA | EER % | 1,99 |
| ASVspoof2021 LA | EER % | 8,03 |
| ASVspoof2021 DF | EER % | 15,16 |
| InTheWild | EER % | 38,51 |
| CD-ADD | EER % | 52,85 |
| SONAR | EER % | 55,85 |
| LibriSeVoc | EER % | 29,76 |
| CFAD | EER % | 36,62 |
| CVoiceFake_small | EER % | 54,94 |
| ASVspoof5 | EER % | 45,07 |
| DeepVoice | EER % | 50,16 |
| ArAD | EER % | 48,35 |
| DECRO | EER % | 23,73 |
| J-SPAW LA | EER % | 41,01 |
| ODSS | EER % | 52,59 |
| HABLA | EER % | 37,60 |
| DFADD | EER % | 22,87 |
| PyAra | EER % | 15,76 |
| XMAD | EER % | 43,12 |
| LRLspoof | 1-SRR % | 52,95 |
| ADD22_eval_31 | EER % | 35,15 |
| ADD2023_track12_test_r1 | EER % | 38,60 |
| EmoFake_test | EER % | 13,59 |
| EmoSpoofTTS | 1-SRR % | 76,57 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros sistemas; la arena del proyecto permite consultar el ranking completo.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; con 0,178 M de parametros el modelo ocupa pocos MB en memoria, incluso sumando buffers intermedios de la CNN sobre la onda.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona bien en CPU. Para lotes grandes, una RTX 4090 o una A100 aportarian throughput, pero no son necesarias.
- Cabe en cualquier GPU consumer (e integrada) y en CPU; tambien en dispositivos edge.
- Opciones de despliegue: onnxruntime (CPU/GPU), integracion en Python, y potencialmente onnxruntime-web para navegador. No aplica vLLM, llama.cpp ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por clip en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos alternativos de anti-spoofing (por ejemplo AASIST, RawNet2 u otros) para una comparacion rigurosa. La SpeechAntiSpoofingArena del proyecto permite comparar el rendimiento de RawTFNet frente a otros sistemas registrados, pero sus cifras no se incluyen aqui.

| Modelo | Parametros | Contexto | EER ASVspoof2019 LA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RawTFNet | 0,178 M | no aplica | 1,99 % | MIT | Hugging Face (ONNX) |
| Alternativas (AASIST, RawNet2, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fuerte degradacion fuera de dominio: el EER pasa del 1,99 % en ASVspoof2019 LA a valores superiores al 35-55 % en varios datasets (InTheWild, SONAR, CVoiceFake, DeepVoice, ODSS), lo que indica escasa generalizacion a ataques y condiciones no vistas.
- Entrenado principalmente sobre ASVspoof2019 LA; puede no cubrir generadores TTS o de clonacion recientes ni codificaciones o canales telefonicos diversos.
- Riesgo de falsos negativos y positivos en produccion: no debe usarse como unico mecanismo de decision en autenticacion o forense.
- No hay informacion sobre sesgos por idioma, genero, edad o acento; al operar sobre senal acustica podria comportarse de forma desigual en grupos subrepresentados.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; conviene revisar el articulo y el repositorio para condiciones adicionales.
- Modelo puramente discriminativo: no genera texto ni audio, no soporta agentes ni tool calling.
- No se documentan en la model card los datos exactos de entrenamiento ni posibles contaminaciones con los conjuntos de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/RawTFNet
- Paper (arXiv): https://arxiv.org/abs/2507.08227
- Codigo (GitHub): https://github.com/swagshaw/RawTFNet-Pytorch
- SpeechAntiSpoofingArena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=rawtfnet
- Checkpoint: `Best_RawTFNet_32.pth` (incluido en el repositorio)
