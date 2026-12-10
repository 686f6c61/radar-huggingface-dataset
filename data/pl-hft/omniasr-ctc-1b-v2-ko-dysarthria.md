# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria

## Resumen

omniasr-ctc-1b-v2-ko-dysarthria es un modelo de reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica (구음장애), desarrollado por PL-HFT. Se trata de un checkpoint fusionado (merge) que integra un adaptador LoRA sobre el modelo base OmniASR CTC 1B v2 de Meta, dando como resultado un unico fichero de pesos en float32 que no requiere descargar los pesos base ni envolver el modelo con PEFT en tiempo de ejecucion.

El modelo aborda un problema concreto: al ajustar el checkpoint base unicamente con habla disartrica, el error sobre habla tipica empeoraba (de 11,75 % a 13,31 % CER en fine-tuning completo). El autor resuelve este compromiso de dominio mediante un ajuste LoRA conjunto de una epoca sobre un corpus combinado, reduciendo simultaneamente el CER tanto en habla disartrica (11,78 % a 2,11 %) como en habla tipica (11,75 % a 5,70 %).

Tecnicamente es un modelo de ~975 millones de parametros con arquitectura wav2vec2_asr nativa de fairseq2 y decodificador CTC, entrenado para coreano, con licencia Apache 2.0 y un contrato de audio estricto de 16 kHz mono y segmentos de hasta 29,5 segundos. Es relevante por su enfoque en accesibilidad para personas con trastornos del habla, un nicho poco cubierto por los modelos ASR generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2_asr (fairseq2) con decodificador CTC |
| Parametros totales | 975.675.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 807 tensores, 3.902.793.128 bytes) + tokenizador `omniASR_tokenizer_written_v2.model` |

## Arquitectura y entrenamiento

El modelo parte de OmniASR CTC 1B v2 de Meta, un sistema ASR multilingue con arquitectura wav2vec2_asr implementada en fairseq2 y cabeza de decodificacion CTC. Sobre este base se aplico un adaptador LoRA con rango r=64 y alpha=128 sobre 288 proyecciones del encoder (q_proj, k_proj, v_proj, output_proj, inner_proj), dejando sin modificar la cabeza CTC y los 519 tensores restantes. Posteriormente el adaptador se fusiono en los pesos base en float32, produciendo un checkpoint autonomo.

El entrenamiento se realizo durante una sola epoca de LoRA sobre un corpus combinado (`combine`) que une dos conjuntos de datos publicos coreanos de AI-Hub: el conjunto de habla disartrica (AI-Hub 013, "구음장애 음성인식 데이터", con 161.911 segmentos y 283,86 horas, el 40,66 % de los segmentos y el 44,20 % de la duracion) y el conjunto de habla tipica (AI-Hub 109). Los datos fueron preprocesados con `Speech-dataset-pipeline` y no se redistribuyen en el repositorio. La innovacion tecnica principal es el entrenamiento conjunto multi-dominio que evita la degradacion cruzada entre habla disartrica y habla tipica.

## Capacidades

- Reconocimiento automatico del habla en coreano mediante CTC.
- Transcripcion robusta de habla disartrica, con CER del 2,11 % en el conjunto de test de disartria.
- Transcripcion de habla tipica coreana, con CER del 5,70 % en el conjunto de test tipico.
- Procesamiento por lotes (`batch_size` configurable en la API `transcribe`).
- Carga directa de pesos safetensors y tokenizador mediante el runtime nativo de fairseq2 (`load_omniasr.py`).
- Ejecucion en CPU o GPU (segun wheels de PyTorch y fairseq2 instalados).
- No soporta tool calling, agentes, vision ni audio multimodal; es un modelo puramente ASR.

## Casos de uso

- Subtitulado y transcripcion de habla disartrica: el modelo transcribe grabaciones de personas con disartria con un CER del 2,11 %, lo que lo hace adecuado para generar subtitulos automaticos en contenidos de accesibilidad.
- Aplicaciones de comunicacion aumentativa y alternativa (CAA): integrado en un sistema de voz a texto para usuarios con trastornos motores del habla, aprovechando su robustez especifica en este dominio.
- Transcripcion de habla tipica en coreano: con un CER del 5,70 % en habla tipica, sirve para dictado, actas de reuniones o notas de voz en produccion.
- Procesamiento por lotes de corpus de audio: la API `transcribe` con `batch_size` permite transcribir grandes volumenes de segmentos de hasta 29,5 s en pipelines de datos.
- Investigacion en ASR para habla patologica: sirve como checkpoint de referencia fusionado para comparar tecnicas de adaptacion (LoRA vs. fine-tuning completo) en dominios de habla con trastornos.
- Despliegue en CPU para entornos con recursos limitados: el `requirements.txt` incluido apunta a runtime de CPU, lo que permite ejecutar el modelo sin GPU en servicios de transcripcion de baja concurrencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de test coreanos:

| Conjunto de test | N (segmentos) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + tipico (AI-Hub 013 + 109) | 38.599 | 4,3 | 15,69 |
| Disartria (AI-Hub 013) | 15.495 | 2,11 | 7,24 |
| Tipico (AI-Hub 109) | 23.104 | 5,70 | 20,96 |
| Externo, habla de conferencias (AI-Hub 71627) | 10.000 | 16,49 | 42,53 |

Comparativa de CER declarada por el autor entre configuraciones:

| Configuracion | CER disartria (%) | CER tipico (%) |
|---|---|---|
| Base omniASR_CTC_1B_v2 | 11,78 | 11,75 |
| Fine-tuning completo solo disartria | no disponible | 13,31 |
| LoRA solo disartria | no disponible | 12,35 |
| LoRA combinado (este modelo) | 2,11 | 5,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 3,9 GB; en GPU se necesita al menos ese espacio mas el overhead del runtime (estimacion orientativa de 5-6 GB en float32).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo cabe holgadamente en todas ellas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: runtime nativo de fairseq2 (`load_omniasr.py` del repositorio); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER disartria (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-1b-v2-ko-dysarthria (este) | 975.675.056 | 29,5 s de audio | 2,11 % | Apache 2.0 | Hugging Face |
| omniASR_CTC_1B_v2 (base, Meta) | 975.675.056 | 29,5 s de audio | 11,78 % | no disponible en la informacion | Descarga directa (dl.fbaipublicfiles.com) |
| PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA | 975.675.056 (base) + adaptador | 29,5 s de audio | no disponible (CER tipico 12,35 %) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no es multilingue.
- El contrato de audio exige 16 kHz mono y segmentos de hasta 29,5 s; audios mas largos deben trocearse.
- El rendimiento cae notablemente en dominio externo: CER del 16,49 % y WER del 42,53 % en el conjunto de habla de conferencias (AI-Hub 71627), lo que indica escasa generalizacion fuera de los dominios de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, solapamiento de hablantes o acentos no cubiertos por el corpus.
- No se redistribuyen los datos de entrenamiento; cualquier uso que requiera reproducir el entrenamiento debe obtener los corpus de AI-Hub por separado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta sesgos especificos ni evaluaciones de robustez fuera de los conjuntos de test citados.
- Dependencia del ecosistema fairseq2; no hay integraciones documentadas con otros runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Coleccion Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Pesos base OmniASR CTC 1B v2 (Meta): https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Dataset disartria AI-Hub 013: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- Portal AI-Hub: https://www.aihub.or.kr
