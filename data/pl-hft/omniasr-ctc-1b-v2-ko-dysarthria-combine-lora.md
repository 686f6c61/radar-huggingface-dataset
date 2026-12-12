# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora

## Resumen

omniasr-ctc-1b-v2-ko-dysarthria-combine-lora es un adaptador LoRA de PEFT para reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica y entrenado conjuntamente con habla tipica. Lo publica el usuario PL-HFT como adaptador sobre el checkpoint base de Meta Omnilingual ASR `omniASR_CTC_1B_v2`, un modelo de aproximadamente 1.046 millones de parametros (1B) con arquitectura `wav2vec2_asr` de fairseq2 y cabeza CTC.

El problema que resuelve es el deterioro cruzado de dominio: al ajustar el modelo base solo con habla disartrica, el error sobre habla tipica empeora (de 11,75 % a 12,35 % CER en LoRA solo-disartria). Este adaptador aplica un ajuste LoRA de una epoca sobre un corpus combinado (disartria + habla tipica, perfil `combine` del proyecto PL-HFT) y reduce el CER simultaneamente en ambos dominios: de 11,78 % a 2,11 % en disartria y de 11,75 % a 5,70 % en habla tipica, ademas de mejorar ligeramente el habla de conferencias externa (16,86 % a 16,49 %).

Es relevante para investigadores y desarrolladores que necesiten ASR accesible en coreano para poblaciones con trastornos del habla, con un coste de adaptacion bajo (solo el 6,76 % de los parametros entrenables) y licencia Apache 2.0. El repositorio pesa 0,3 GB e incluye el adaptador en safetensors, el tokenizador de caracteres nativo v2 y un script de carga (`load_omniasr.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wav2vec2_asr` (fairseq2) con cabeza CTC; adaptador LoRA sobre proyecciones del encoder |
| Parametros totales | 1.046.453.936 (modelo base) |
| Parametros activos | no aplica (no es MoE); 70.778.880 parametros entrenables en el adaptador (6,7637 %) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (contrato de audio); no se especifica ventana en tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en float32; el base en el checkpoint oficial) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, `adapter_model.safetensors`); base en `.pt` de fairseq2 |
| Modelo base | `omniASR_CTC_1B_v2` (Meta Omnilingual ASR) |
| Tipo de adaptador | LoRA: `r=64`, `lora_alpha=128`, `lora_dropout=0.05`, `bias="none"`, `task_type="FEATURE_EXTRACTION"` |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `output_proj`, `inner_proj` (288 proyecciones del encoder, 576 tensores en float32) |
| Contrato de audio | 16 kHz mono, duracion <= 29,5 s |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder `wav2vec2_asr` de fairseq2 con cabeza CTC de aproximadamente 1B de parametros. El adaptador LoRA congela el modelo base y la cabeza CTC e inyecta matrices de bajo rango en 288 proyecciones del encoder (`q_proj`, `k_proj`, `v_proj`, `output_proj`, `inner_proj`), con rango 64 y alpha 128. La aritmetica LoRA se mantiene en float32 antes de sumarse a la proyeccion base, y el cargador incluido (`load_omniasr.py`) conecta el tokenizador de caracteres `omniASR_tokenizer_written_v2.model` y el pipeline de decodificacion CTC.

El entrenamiento usa el perfil `combine`, que fusiona dos conjuntos publicos coreanos de calidad verificada del proyecto Open AI Dataset (AI-Hub), financiado por el Ministerio de Ciencia y TIC de Corea y apoyado por la Agencia Nacional de la Sociedad de la Informacion (NIA), preprocesados con `Speech-dataset-pipeline`. El ajuste es de una sola epoca sobre el corpus combinado. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, y no se menciona uso de RLHF ni DPO (no aplica a un modelo CTC de ASR).

## Capacidades

- Reconocimiento automatico del habla en coreano con salida CTC a nivel de caracter.
- Transcripcion de habla disartrica (trastornos del habla) con CER de 2,11 % en el conjunto de test AI-Hub 013.
- Transcripcion de habla tipica coreana con CER de 5,70 % en el conjunto de test AI-Hub 109.
- Generalizacion a dominio externo de conferencias (AI-Hub 71627) con CER de 16,49 %.
- Procesamiento por lotes (`batch_size` configurable en el pipeline de transcripcion).
- Inferencia en CPU (float32) o GPU con ruedas CUDA de fairseq2 y PyTorch.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; no dispone de modo de razonamiento.

## Casos de uso

- Subtitulado y transcripcion de habla disartrica: el adaptador reduce el CER a 2,11 % en el conjunto de disartria, por lo que es adecuado para generar subtitulos o actas de sesiones con personas con trastornos del habla.
- Accesibilidad en interfaces de voz: integrado en asistentes o sistemas de dictado para usuarios con disartria, donde el modelo base sin ajuste cometeria aproximadamente cinco veces mas errores de caracter.
- Transcripcion de reuniones y clases en coreano: con CER de 5,70 % en habla tipica, sirve para generar actas automaticas de audio de hasta 29,5 s por segmento, troceando grabaciones largas.
- Investigacion en ASR clinico: como punto de partida reproducible (licencia Apache 2.0, adaptador de 0,3 GB) para comparar tecnicas de adaptacion en corpus de habla patologica.
- Evaluacion de pipelines de preprocesado: el modelo permite medir el impacto de `Speech-dataset-pipeline` y de distintos perfiles de datos (solo disartria frente a `combine`) sobre el CER.
- Despliegue en entornos sin GPU: el adaptador y el script de carga funcionan en CPU con float32, util para prototipos o estaciones de trabajo sin acelerador.
- Transcripcion de material docente o conferencias en coreano: aunque el CER sube a 16,49 % en el dominio externo, sigue siendo util para indexacion y busqueda aproximada de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero):

| Conjunto de test | Muestras | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | 38.599 | 4,30 | 15,69 |
| Disartria (AI-Hub 013) | 15.495 | 2,11 | 7,24 |
| Habla tipica (AI-Hub 109) | 23.104 | 5,70 | 20,96 |
| Conferencias externas en coreano (AI-Hub 71627) | 10.000 | 16,49 | 42,53 |

Comparacion con el modelo base y con ajustes alternativos segun la model card:

| Configuracion | CER disartria (%) | CER habla tipica (%) | CER conferencias (%) |
|---|---|---|---|
| Base `omniASR_CTC_1B_v2` | 11,78 | 11,75 | 16,86 |
| LoRA solo disartria | no disponible | 12,35 | no disponible |
| Fine-tuning completo solo disartria | no disponible | 13,31 | no disponible |
| Este adaptador (LoRA `combine`) | 2,11 | 5,70 | 16,49 |

## Requisitos de hardware

- VRAM estimada: el modelo base de 1B en float32 ocupa aproximadamente 4 GB de pesos; con el adaptador y estados de inferencia, se recomienda al menos 6-8 GB de VRAM para GPU. En CPU, el consumo de RAM es del orden de 4-6 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es pequeno para su categoria y no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas.
- Opciones de despliegue: fairseq2 con PyTorch (ruta oficial documentada); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de adaptador PEFT sobre fairseq2. El script `load_omniasr.py` gestiona la carga del adaptador sobre el checkpoint base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La primera carga requiere acceso a red para descargar el checkpoint base oficial `omniASR-CTC-1B-v2.pt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este adaptador (sobre omniASR CTC 1B v2) | 1B (70,8M entrenables) | segmentos <= 29,5 s | coreano | Apache 2.0 | ASR CTC con adaptacion LoRA a disartria |
| omniASR_CTC_1B_v2 (base) | 1B | segmentos <= 29,5 s | multilingue (segun checkpoint de Meta) | no disponible en la informacion | ASR CTC multilingue sin ajuste a disartria |
| PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria (fusionado) | 1B | segmentos <= 29,5 s | coreano | Apache 2.0 | Misma adaptacion, pesos fusionados en fairseq2 |

No se dispone de datos de benchmarks de otros modelos ASR coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no se ha validado para otros idiomas.
- El dominio externo (conferencias) muestra un CER de 16,49 % y un WER de 42,53 %, muy superior al de los conjuntos de test internos, lo que indica degradacion fuera de la distribucion de entrenamiento.
- El contrato de audio exige 16 kHz mono y segmentos de 29,5 s o menos; audio mas largo debe trocearse.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- No se detalla la composicion del corpus de entrenamiento ni el numero de tokens; el riesgo de sesgo hacia las condiciones de grabacion de AI-Hub es desconocido.
- El adaptador requiere el checkpoint base oficial de fairseq2 y acceso a red en la primera carga; no es un modelo autocontenido en formato transformers.
- La licencia Apache 2.0 permite uso comercial, pero el corpus AI-Hub tiene sus propias condiciones de uso que no se redistribuyen en este repositorio; conviene revisarlas antes de un despliegue en produccion.
- No se han documentado sesgos especificos ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-combine-lora
- Modelo fusionado: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria
- Adaptador LoRA relacionado: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Coleccion del proyecto: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Checkpoint base oficial: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- AI-Hub (Open AI Dataset Project): https://www.aihub.or.kr
