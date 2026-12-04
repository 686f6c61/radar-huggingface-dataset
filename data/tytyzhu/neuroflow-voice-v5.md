# TYTYZhu/NeuroFlow-Voice-v5

## Resumen

NeuroFlow-Voice v5 (Plan A) es un conjunto de pesos preentrenados para decodificación neuronal del habla (brain-to-speech) desarrollado por TYTYZhu y publicado bajo el repositorio INNVATION1/NeuroFlow-Voice. El modelo aborda el problema de convertir senales de interfaz cerebro-computadora (BCI) en audio de voz sintetizada en tiempo real, con una arquitectura estrictamente causal que no utiliza informacion futura (0,0 ms de lookahead). Combina un frontend trimodal causal con un modelo generativo basado en MeanFlow de dos pasos y flow matching, y un puente de prediccion prosodica.

La relevancia del modelo radica en su enfoque de sintesis causal y streaming, que lo hace apto para aplicaciones de neuroprotesis del habla donde la latencia y la ausencia de fuga de informacion futura son criticos. El sistema se apoya en un modelo de voz base entrenado sobre LibriTTS-R (100 horas, 160 hablantes) y en corpus prospectivos duales (B2V25 y B2T25) con dos anclas temporales cronologicas, lo que permite evaluar el rendimiento frente a la deriva temporal de las senales neuronales.

La arquitectura incluye un frontend causal de 8 capas con dimension 512, un modelo de lenguaje causal de palabras de 3 capas en streaming, y dos modos de puente (S2 destilado y S1-Dense con LoRA). El conjunto de checkpoints ocupa aproximadamente 1,56 GB y se distribuye bajo licencia MIT, aunque los codecs de terceros (Vocos, Whisper, Wav2Vec2) no se redistribuyen y deben descargarse de sus repositorios oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeanFlow de 2 pasos + flow matching (OT-CFM), frontend trimodal causal, puente prosodico con LoRA |
| Parametros totales | no disponible (checkpoints suman ~1,56 GB en total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (streaming causal, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX estatico para CPU) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | .pt (PyTorch); exportacion a ONNX estatico |

## Arquitectura y entrenamiento

El modelo se estructura en tres componentes. El primero es un modelo de voz base agnostico al sujeto con 160 hablantes (80 femeninos y 80 masculinos), entrenado sobre LibriTTS-R (100 horas), con dimension oculta de 512 y un esquema MeanFlow de dos pasos (NFE=2) que refina las explosiones consonanticas mediante una trayectoria 0 -> 0,55 -> 1,0. Este modelo mapea una interfaz de 45 dimensiones (SAPPI: Subject-Agnostic Phoneme & Prosody Interface) a espectros Mel de 24 kHz mediante Vocos, permitiendo cambiar de voz sin reentrenamiento.

El segundo componente es un frontend causal trimodal con dos corpus prospectivos: B2V25 a 100 Hz y B2T25 a 50 Hz, con dos anclas temporales (prospective_day195 y prospective_2025_drift) y cero solapamiento de prompts. El tercer componente incluye dos puentes: el modo S2, con un predictor de prosodia causal con estado (CausalSAPPIProsodyPredictor) y un modelo de lenguaje causal de palabras de 3 capas en streaming con trie de prefijos, y el modo S1-Dense, con un puente LoRA de residual acotado y un marcapasos refractario para disartria con 0,0 ms de lookahead. El entrenamiento emplea flow matching con transporte optimo (OT-CFM) y destilacion cross-prosody; no se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Decodificacion neuronal del habla a audio (brain-to-speech) en modo causal y streaming.
- Sintesis de voz a 24 kHz con refinamiento de consonantes mediante MeanFlow de dos pasos.
- Cambio de voz sin reentrenamiento entre 160 hablantes del modelo base.
- Prediccion de prosodia y duracion con estado entre palabras (modo S2).
- Generacion de texto auxiliar mediante modelo de lenguaje causal de palabras en streaming (CausalWordLM).
- Control de ritmo para habla disartrica mediante marcapasos refractario (modo S1-Dense).
- Exportacion a grafos ONNX estaticos para inferencia en CPU.
- Soporte de evaluacion con doble ASR (Whisper y Wav2Vec2) para metricas de inteligibilidad.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Neuroprotesis del habla en tiempo real: el modelo convierte senales BCI en audio sintetizado con 0,0 ms de lookahead, adecuado para pacientes con paralisis que necesitan comunicacion fluida sin latencia perceptible.
- Investigacion en decodificacion neuronal: los dos anclas temporales permiten estudiar la deriva de las senales neuronales a lo largo del tiempo y evaluar la robustez del decodificador en sesiones no vistas.
- Rehabilitacion de habla disartrica: el modo S1-Dense con marcapasos refractario genera habla inteligible a partir de senales neuronales degradadas, con latencia P50 de aproximadamente 34 ms en CPU ONNX.
- Sintesis de voz personalizada: el modelo base de 160 hablantes permite seleccionar o cambiar la voz de salida sin reentrenar, util para adaptar la protesis a la identidad vocal del paciente.
- Evaluacion de pipelines BCI: los checkpoints y los informes JSON de telemetria permiten reproducir experimentos de decodificacion y comparar metricas de PER, WER y MCD entre configuraciones.
- Despliegue en dispositivos de borde: la exportacion a ONNX estatico y la inferencia en CPU (NVIDIA L4 para entrenamiento) facilitan la integracion en hardware de bajo consumo para protesis portatiles.
- Investigacion en modelos generativos causales: la combinacion de MeanFlow, flow matching y streaming sin fuga futura sirve como referencia para disenar arquitecturas de audio causal.

## Benchmarks y rendimiento

| Benchmark / metrica | v4 baseline | v5 ancla I (<= 2024.02.15) | v5 ancla II (<= 2025.01.10) |
|---|---|---|---|
| PER crudo test Stage 1 B2V25 | 14,27% | 9,82% | 9,71% |
| pitch_r / voicing_r Stage 1 | 0,716 / 0,812 | 0,728 / 0,818 | 0,729 / 0,815 |
| Held-out t15_day195 (0-shot -> 25 trials, 13 s) | 15,62% -> 14,07% | 10,01% -> 8,51% | 9,33% -> 8,73% (ref no causal) |
| WER texto comprometido modo S2 | 8,18% | 6,03% | 6,54% |
| WER Whisper femenino 2-Step (#7059) | — | 9,98% (W2V 40,82%) | 12,80% (W2V 38,81%) |
| WER Whisper masculino 2-Step (#8297) | — | 15,40% (1-Step: 16,88%) | 14,71% (1-Step: 19,43%) |
| Latencia E2E CPU ONNX P50 modo S1-Dense | 32,17 ms | 33,95 ms (step 13,95 ms) | 33,62 ms (step 13,62 ms) |
| WER Whisper sin LM modo S1-Dense | > 130% (sin pacer) | 50,32% (MCD 2,91 dB) | 40,68% (MCD 2,87 dB) |
| PER en 5 sesiones de deriva 2025 no vistas (0-shot -> 50 trials, 16,6 s) | — | 72,06% -> 55,83% | 54,57% -> 45,87% (-17,5 pts 0-shot) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints suman aproximadamente 1,56 GB, por lo que la inferencia completa cabe en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: NVIDIA L4 para entrenamiento (segun la model card); para inferencia se documenta exportacion a ONNX estatico y ejecucion en CPU.
- Cabe en GPU de consumo: si, dado el tamano reducido de los checkpoints (el mayor es de 375 MB), es viable en GPUs como RTX 3060 o superiores.
- Opciones de despliegue: PyTorch nativo, exportacion a ONNX estatico (StatefulONNXTriModalFrontend, StatefulONNXDenseMeanFlowV5), con descarga automatica de codecs de terceros mediante scripts/download_pretrained_codecs.py.
- Latencia y throughput: latencia E2E P50 en CPU ONNX de 33,62-33,95 ms para el modo S1-Dense, con paso de 13,62-13,95 ms; no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroFlow-Voice v5 | no disponible (~1,56 GB en checkpoints) | streaming causal | PER 9,71-9,82%, WER S2 6,03-6,54% | MIT | Hugging Face |
| Modelos BCI de decodificacion del habla comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta capacidad multilingue.
- Los resultados de PER y WER son moderados (PER cercano al 10%, WER S2 entre 6% y 15%), lo que indica inteligibilidad imperfecta en produccion.
- El rendimiento degrada en sesiones de deriva temporal no vistas (PER 45,87-55,83% en el mejor caso), lo que exige recalibracion periodica.
- El modo S1-Dense sin modelo de lenguaje presenta WER muy alto (40,68-50,32%), por lo que depende del componente LM para ser util.
- Los codecs de terceros (Vocos, Whisper, Wav2Vec2) no se redistribuyen y deben descargarse por separado, con sus propias licencias.
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al ser un modelo de sintesis de voz, el riesgo principal es la generacion de audio ininteligible o incorrecto.
- La licencia MIT permite uso comercial, pero el modelo se apoya en LibriTTS-R (CC BY 4.0) y corpus T15 (CC0 1.0), cuyas condiciones deben respetarse.
- No hay datos publicados sobre tool calling, agentes ni razonamiento multi-paso.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TYTYZhu/NeuroFlow-Voice-v5
- Repositorio GitHub: https://github.com/INNVATION1/NeuroFlow-Voice
- Demo de audio: https://innvation1.github.io/NeuroFlow-Voice/#v5-audio-demo
- Monorepo de investigacion BCI: https://github.com/INNVATION1/BCI-Research
- Informe tecnico (referencia en model card): 05_V5_PlanA_DualCorpus_2StepMeanFlow_Report.md
