# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-lora

## Resumen

El modelo `PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA` es un adaptador LoRA en formato PEFT para reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica. Lo desarrolla el usuario PL-HFT partiendo del checkpoint base `omniASR_CTC_1B_v2` de Meta (familia Omnilingual ASR), un modelo de aproximadamente 1.046 millones de parametros con encoder `wav2vec2_asr` de fairseq2 y cabeza CTC.

El problema que aborda es el deterioro cruzado de dominio: al ajustar el modelo base solo con habla disartrica, el error sobre habla tipica empeora (de 11,75 % a 13,31 % CER en ajuste completo, y a 12,35 % en LoRA solo con disartria). Este adaptador resuelve ese compromiso mediante un ajuste LoRA conjunto de una epoca sobre un corpus combinado de habla disartrica y tipica, reduciendo el CER en ambos dominios a la vez (2,11 % en disartria y 5,70 % en habla tipica).

Es relevante porque demuestra que un adaptador de bajo rango (6,76 % de parametros entrenables, 70.778.880 de 1.046.453.936) puede especializar un modelo ASR multilingue de 1B en un dominio de accesibilidad sin sacrificar el rendimiento en habla general, y con un coste de almacenamiento de solo 0,3 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder `wav2vec2_asr` (fairseq2) + cabeza CTC; adaptador LoRA PEFT |
| Parametros totales | 1.046.453.936 (modelo base) |
| Parametros activos | No aplica (no es MoE); 70.778.880 parametros entrenables en el adaptador (6,7637 %) |
| Longitud de contexto | Segmentos de audio de hasta 29,5 s (contrato de audio); contexto textual no aplica |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en float32; el modelo base no documenta cuantizaciones) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); modelo base en checkpoint nativo fairseq2 (`.pt`) |

## Arquitectura y entrenamiento

El modelo base es un encoder `wav2vec2_asr` de fairseq2 con cabeza CTC, de aproximadamente 1B de parametros, perteneciente a la familia Omnilingual ASR de Meta. Sobre el se aplica un adaptador LoRA con rango `r=64`, `lora_alpha=128`, `lora_dropout=0.05`, `bias="none"` y `task_type="FEATURE_EXTRACTION"`. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `output_proj` e `inner_proj`, con 288 proyecciones del encoder afectadas y 576 tensores de adaptador en float32. El modelo base y la cabeza CTC permanecen congelados.

El entrenamiento consiste en un ajuste LoRA conjunto de una sola epoca sobre el corpus `combine`, que fusiona dos conjuntos de datos publicos coreanos de AI-Hub (proyecto Open AI Dataset, financiado por MSIT y apoyado por NIA): habla disartrica (AI-Hub 013) y habla tipica (AI-Hub 109). El preprocesado se realizo con el pipeline `Speech-dataset-pipeline`; el audio y las transcripciones originales no se redistribuyen. El contrato de audio exige 16 kHz mono y segmentos de hasta 29,5 s. Se incluye el tokenizador de caracteres nativo v2 (`omniASR_tokenizer_written_v2.model`) y un script auxiliar `load_omniasr.py` que adjunta el adaptador al modelo fairseq2 preservando la aritmetica float32 del LoRA antes de sumarla a la proyeccion base.

## Capacidades

- Reconocimiento automatico del habla en coreano mediante decodificacion CTC.
- Especializacion en habla disartrica, con mejora simultanea en habla tipica y en habla de conferencias externa.
- Procesamiento por lotes de segmentos de audio (`batch_size` configurable en el pipeline).
- Inferencia en CPU o GPU segun los wheels de PyTorch y fairseq2 instalados.
- Tokenizacion de caracteres nativa v2 incluida en el repositorio.
- No soporta tool calling, agentes, vision ni audio mas alla de ASR; es un modelo puramente de transcripcion.

## Casos de uso

- Subtitulacion y transcripcion de habla disartrica: el adaptador reduce el CER al 2,11 % en el conjunto de test de disartria (AI-Hub 013), lo que lo hace adecuado para herramientas de accesibilidad para personas con trastornos del habla.
- Sistemas de dictado asistido: con un CER del 5,70 % en habla tipica coreana, puede integrarse en aplicaciones de escritura por voz que necesiten cubrir tanto usuarios con habla tipica como disartrica con un unico modelo.
- Transcripcion de conferencias y clases en coreano: el modelo mejora el CER externo de 16,86 % a 16,49 % sobre AI-Hub 71627, por lo que sirve para generar actas o apuntes de charlas tecnicas.
- Atencion al cliente por voz en coreano: al mantener buen rendimiento en habla general y procesar segmentos de hasta 29,5 s, puede alimentar pipelines de transcripcion de llamadas.
- Investigacion en ASR clinico: el adaptador y su script de carga facilitan reproducir experimentos de ajuste LoRA sobre dominios de habla patologica sin reentrenar el modelo base completo.
- Despliegue en entornos con recursos limitados: al ocupar solo 0,3 GB y requerir unicamente el adaptador sobre el checkpoint base, permite especializar un ASR de 1B en infraestructura modesta, incluyendo ejecucion en CPU con float32.
- Evaluacion comparativa de estrategias de ajuste: sirve como referencia para estudiar el compromiso entre dominios (ajuste completo frente a LoRA solo disartria frente a LoRA combinado).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados independientemente):

| Conjunto de test | N | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + tipico (AI-Hub 013 + 109) | 38.599 | 4,30 | 15,69 |
| Disartria (AI-Hub 013) | 15.495 | 2,11 | 7,24 |
| Tipico (AI-Hub 109) | 23.104 | 5,70 | 20,96 |
| Conferencias externo (AI-Hub 71627) | 10.000 | 16,49 | 42,53 |

Comparativa de CER declarada en la model card frente al checkpoint base y otras estrategias de ajuste:

| Estrategia | CER disartria (%) | CER tipico (%) | CER externo (%) |
|---|---|---|---|
| Base `omniASR_CTC_1B_v2` | 11,78 | 11,75 | 16,86 |
| Ajuste completo solo disartria | no disponible | 13,31 | no disponible |
| LoRA solo disartria | no disponible | 12,35 | no disponible |
| LoRA combinado (este modelo) | 2,11 | 5,70 | 16,49 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en float32 requiere aproximadamente 4 GB de pesos; con overhead de activaciones y decodificacion CTC, se recomienda al menos 6-8 GB de VRAM en GPU. El adaptador anade unos 0,3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). El modelo es pequeno para su categoria y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: el repositorio proporciona un pipeline propio basado en fairseq2 y PEFT (`load_omniasr.py`), con soporte de CPU y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de audio con checkpoint nativo fairseq2.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre omniASR_CTC_1B_v2) | 1B base + 70,8M LoRA | Segmentos <= 29,5 s | Coreano | Apache 2.0 | Hugging Face (PEFT) |
| omniASR_CTC_1B_v2 (base) | 1B | Segmentos <= 29,5 s | Multilingue | No disponible en la informacion | Checkpoint oficial fairseq2 |
| Modelo fusionado PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria | 1B | Segmentos <= 29,5 s | Coreano | Apache 2.0 | Hugging Face (fairseq2) |

No se dispone de datos de benchmarks de otros modelos ASR coreanos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no es un modelo multilingue pese a provenir de una familia omnilingue.
- El dominio de audio esta limitado a segmentos de hasta 29,5 s y a 16 kHz mono; audio fuera de ese contrato puede degradar la transcripcion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El CER en habla de conferencias externa (16,49 %) y el WER asociado (42,53 %) siguen siendo altos, lo que limita su uso en dominios acusticos alejados del entrenamiento.
- Riesgo de alucinacion y errores de sustitucion en habla disartrica severa no cuantificado en la informacion disponible.
- La primera carga requiere acceso a red para descargar el checkpoint base oficial (`omniASR-CTC-1B-v2.pt`); el repositorio solo contiene el adaptador.
- El entrenamiento se limita a una epoca sobre el corpus combinado; no se documentan datos de sesgos demograficos ni de robustez ante ruido.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento originales de AI-Hub no se redistribuyen y pueden tener sus propias condiciones de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-lora
- Modelo fusionado (fairseq2): https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria
- Coleccion Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Checkpoint base oficial v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- AI-Hub (Open AI Dataset Project): https://www.aihub.or.kr
