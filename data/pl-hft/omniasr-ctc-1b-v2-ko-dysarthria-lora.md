# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora

## Resumen

omniasr-ctc-1b-v2-ko-dysarthria-lora es un adaptador LoRA de reconocimiento automatico del habla (ASR) para coreano, publicado por el usuario PL-HFT. No es un modelo completo: se trata de pesos PEFT (rank 64, alpha 128) que se aplican sobre el checkpoint base de Meta `omniASR_CTC_1B_v2`, un encoder fairseq2 con cabeza de salida CTC de aproximadamente 1.046 millones de parametros totales. El adaptador anade 70,78 millones de parametros entrenables (un 6,76 % del total) sobre 288 proyecciones del encoder.

El objetivo concreto es mejorar la transcripcion de habla disartrica en coreano (trastornos del habla de origen neurologico) sin degradar el rendimiento sobre habla tipica. Para ello se entreno sobre un corpus combinado de AI-Hub 013 (habla disartrica) y AI-Hub 109 (habla tipica), con 321.135 enunciados y 514,37 horas de audio en entrenamiento.

El modelo es relevante para nichos de accesibilidad y tecnologias asistivas: los sistemas ASR genericos suelen fallar de forma severa con habla disartrica, y este adaptador declara una tasa de error de caracteres (CER) del 2,11 % en el test de disartria de AI-Hub 013, un dato notablemente bajo para esa condicion. La licencia Apache 2.0 y el formato de pesos safetensors facilitan su reutilizacion, aunque el despliegue exige el runtime nativo de fairseq2 y el checkpoint base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer fairseq2 (Omnilingual ASR) con cabeza CTC; adaptador LoRA sobre proyecciones q_proj, k_proj, v_proj, output_proj e inner_proj |
| Parametros totales | 1.046.453.936 (modelo base + cabeza CTC) |
| Parametros activos | 70.778.880 entrenables en el adaptador (6,7637 %); el resto congelado |
| Longitud de contexto | No disponible como ventana de tokens; segmentos de audio de 16 kHz mono de hasta 29,5 segundos |
| Tipos de cuantizacion | No disponible (los pesos LoRA se publican en safetensors; el runtime de referencia usa float32) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el checkpoint base se descarga aparte en formato nativo fairseq2 (.pt) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `omniASR_CTC_1B_v2`, un modelo de Meta basado en encoder fairseq2 con cabeza de clasificacion CTC (Connectionist Temporal Classification), lo que implica una transcripcion sin modelo de lenguaje autorregresivo y con alineamiento implicito. El LoRA tiene rango 64, alpha 128 y dropout 0,05, sin sesgos entrenables, y afecta a 288 proyecciones del encoder (q_proj, k_proj, v_proj, output_proj e inner_proj). El fichero safetensors conserva los 576 tensores nativos del adaptador bit a bit bajo nombres PEFT, y el loader preserva el calculo en float32 de las actualizaciones LoRA antes de sumarlas a la proyeccion base.

El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB con 5.020 actualizaciones del optimizador, un epoch nominal, semilla 42, AdamW fusionado con learning rate 0,0001, 350 pasos de warmup, decaimiento lineal, weight decay 0,01 y norma de gradiente maxima 1,0. Los micro-lotes fueron de 8 con acumulacion sobre 8 micro-lotes (lote efectivo de 64 enunciados). La seleccion se hizo por menor perdida CTC de validacion (paso 5.020, perdida 4,57254, CER 4,92 %, WER 17,33 % sobre 38.459 enunciados). Los datos combinan AI-Hub 013 (disartria) y AI-Hub 109 (habla tipica): 321.135 enunciados y 514,37 horas en entrenamiento, 38.459 enunciados y 64,77 horas en validacion, y 38.599 enunciados en test interno. Se aplico relleno de ceros a la derecha a 40 segmentos de train y 3 de validacion para cumplir el minimo del frontend CTC.

## Capacidades

- Reconocimiento automatico del habla en coreano, con enfasis en habla disartrica y habla tipica.
- Transcripcion por lotes mediante `pipeline.transcribe([...], batch_size=N)`.
- Procesamiento de audio de 16 kHz mono en segmentos de hasta 29,5 segundos.
- Tokenizador SentencePiece nativo incluido en el repositorio, junto con el procesador de `omnilingual-asr`.
- Integracion con PEFT mediante la opcion `FEATURE_EXTRACTION`; la transcripcion usa el decodificador CTC nativo.
- No soporta tool calling, agentes, vision, audio generativo, modo de razonamiento ni capacidades multimodales mas alla del ASR.
- Capacidad multilingue limitada al coreano; el modelo base es omnilingue, pero este adaptador esta especializado en ko.

## Casos de uso

- Tecnologias asistivas para personas con disartria: el adaptador esta entrenado especificamente sobre AI-Hub 013 y declara un CER del 2,11 % en ese dominio, lo que lo hace adecuado para dictado y comunicacion aumentativa en coreano.
- Subtitulado de reuniones y clases con hablantes con trastornos del habla: la ventana de audio de hasta 29,5 segundos permite transcribir intervenciones completas por turnos sin fragmentacion excesiva.
- Transcripcion de habla tipica en coreano en entornos controlados: con un CER del 5,7 % en AI-Hub 109, sirve para notas de voz, actas y documentacion interna.
- Investigacion en ASR clinico: el adaptador y sus metadatos de entrenamiento (config, manifiesto de exportacion, metricas) permiten reproducir y comparar resultados sobre corpus de disartria.
- Preprocesado de corpus de audio coreano: transcripcion masiva por lotes mediante el pipeline de fairseq2 para generar transcripciones de referencia o datos de entrenamiento.
- Evaluacion comparativa de adaptadores LoRA: al conservar los tensores nativos y el tokenizador, sirve como base para experimentos de fine-tuning adicional sobre el mismo encoder.
- Despliegue en accesibilidad web o apps de voz: el modelo de 1B en float32 ocupa unos 4 GB, lo que permite ejecucion en servidores modestos o GPU de gama media para servicios de dictado en coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | CER (%) | WER (%) |
|---|---:|---:|
| Coreano combinado disartria + habla tipica (AI-Hub 013 + 109), test | 4,3 | 15,69 |
| Disartria coreana (AI-Hub 013), test | 2,11 | 7,24 |
| Habla tipica coreana (AI-Hub 109), test | 5,7 | 20,96 |
| Discurso de conferencia externo coreano (AI-Hub 71627), test | 16,49 | 42,53 |

En validacion interna durante el entrenamiento: perdida CTC 4,57254, CER 4,92 % y WER 17,33 % sobre 38.459 enunciados. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en float32 ocupa aproximadamente 4 GB de pesos; el adaptador LoRA anade unos 0,3 GB. Con overhead de activaciones y audio, se recomienda un minimo de 8 GB de VRAM para lotes pequenos.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (la usada en entrenamiento) o cualquier GPU con al menos 8-12 GB de VRAM para inferencia; H100 no es necesaria pero acelera el throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). En GPUs de 6 GB puede requerir ejecucion en float16 o segmentacion mas agresiva.
- Opciones de despliegue: runtime nativo fairseq2 con el loader incluido (`load_omniasr.py`) y PyTorch; el adaptador se integra via PEFT. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso micro-lotes de 8 enunciados en A100; la inferencia por lotes con `batch_size` configurable es el mecanismo previsto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| omniasr-ctc-1b-v2-ko-dysarthria-lora (este) | 1,046 M totales; 70,8 M entrenables | Segmentos de hasta 29,5 s | Coreano | Apache 2.0 | LoRA sobre CTC de Meta, especializado en disartria |
| omniASR_CTC_1B_v2 (base) | 1,046 M | No disponible | Omnilingue | No disponible en la informacion | Checkpoint base sin adaptacion a disartria |
| Whisper large-v3 | No disponible en la informacion | No disponible | Multilingue | No disponible en la informacion | ASR generativo con decoder autorregresivo |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa fiable. La comparativa se limita a categoria y enfoque arquitectonico.

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no debe esperarse buen rendimiento en otros idiomas aunque el modelo base sea omnilingue.
- Entrenado sobre corpus de AI-Hub (013, 109), lo que puede introducir sesgos de dominio, de canal de grabacion y de perfil de hablantes; el rendimiento en audio de telefono, ruido de fondo o microfonos de baja calidad no esta documentado.
- El WER en habla tipica (20,96 %) y en discurso de conferencia externo (42,53 %) es alto, lo que sugiere fragilidad fuera del dominio de entrenamiento; el CER bajo en disartria puede reflejar el estilo de referencia del corpus.
- Riesgo de alucinacion y de sustituciones en palabras poco frecuentes o nombres propios; al ser CTC sin modelo de lenguaje, no corrige errores lexicos por contexto.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Requiere descargar el checkpoint base oficial de Meta (enlace fbaipublicfiles) ademas del adaptador, y depende del stack fairseq2/omnilingual-asr; la instalacion en CUDA exige wheels compatibles de fairseq2 y PyTorch.
- Segmentos de audio limitados a 29,5 segundos; audios mas largos deben trocearse, con riesgo de cortes en fronteras de palabra.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint base de Meta y de los corpus AI-Hub, que pueden tener terminos propios.
- Repositorio con muy poca traccion (36 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora
- Model card en coreano: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora/blob/main/README.ko.md
- Checkpoint base oficial de Meta (omniASR_CTC_1B_v2): https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Configuracion de entrenamiento: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora/blob/main/metadata/training_config.yaml
- Manifiesto de exportacion: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora/blob/main/metadata/export_manifest.json
- Metricas de evaluacion: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora/blob/main/metadata/evaluation_metrics.json
