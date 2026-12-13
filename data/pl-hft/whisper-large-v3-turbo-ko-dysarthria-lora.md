# PL-HFT/whisper-large-v3-turbo-ko-dysarthria-lora

## Resumen

El modelo `PL-HFT/whisper-large-v3-turbo-ko-dysarthria-lora` es un adaptador LoRA (PEFT) sobre `openai/whisper-large-v3-turbo`, desarrollado por PL-HFT y especializado en reconocimiento automatico del habla (ASR) en coreano, con enfasis en habla disartrica (trastorno motor del habla). El adaptador se entrena sobre un corpus combinado de habla disartrica y habla tipica coreana, con el objetivo de resolver el compromiso clasico entre especializacion y olvido catastrofico: un ajuste fino solo sobre disartria mejora mucho ese dominio pero degrada gravemente el rendimiento en hablantes tipicos.

La propuesta tecnica es un ajuste LoRA de una sola epoca sobre el corpus combinado (perfil `combine`), con `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2` (232 modulos). Esto supone 55.705.600 parametros entrenables sobre 864.583.680 totales, un 6,4431 %. El resultado declarado mejora simultaneamente el error en disartria y en habla tipica, y ademas generaliza sobre un conjunto externo de clases magistrales en coreano no visto durante el entrenamiento.

Es relevante porque aborda un caso de uso con alto impacto social (accesibilidad y transcripcion de habla con trastornos neuromotores) sin sacrificar el rendimiento en habla estandar, y porque se publica como adaptador ligero (repo de 0,2 GB) con licencia MIT, lo que facilita su integracion sobre el modelo base de OpenAI. El modelo base es un transformer encoder-decoder Whisper con ventana de audio de 30 segundos (contrato de segmentos de hasta 29,5 s a 16 kHz mono).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptador PEFT LoRA |
| Parametros totales | 864.583.680 (modelo base) |
| Parametros activos | no disponible (no es MoE); 55.705.600 parametros entrenables LoRA (6,4431 %) |
| Longitud de contexto | no disponible en tokens; ventana de audio de 30 s (segmentos de hasta 29,5 s) |
| Tipos de cuantizacion | no disponible en esta ficha; existe una version GGUF publicada por el autor |
| Idiomas soportados | coreano (`ko`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); existe version GGUF en repo aparte |

## Arquitectura y entrenamiento

El adaptador se monta sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR. La adaptacion se realiza mediante LoRA con rango `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y `bias="none"`, aplicado a los modulos de atencion y a las capas fully-connected del transformer (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`), con 232 modulos coincidentes. Esto entrena 55.705.600 de los 864.583.680 parametros totales.

El entrenamiento se hace durante una sola epoca sobre el corpus combinado de habla disartrica y habla tipica coreana (perfiles `combine`, fuentes AI-Hub 013 y 109 segun los conjuntos de evaluacion declarados). La motivacion declarada es evitar el sobreajuste al dominio disartrico y el olvido catastrofico en hablantes tipicos que produce un ajuste fino mono-dominio. No se detalla en la informacion disponible el numero exacto de horas de audio, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables de forma habitual en ASR). La tarea se configura como `transcribe` con idioma `Korean` y `condition_on_prev_tokens=False` en el ejemplo de inferencia.

## Capacidades

- Transcripcion de voz a texto (ASR) en coreano, tarea `transcribe`.
- Reconocimiento mejorado de habla disartrica (habla con trastornos motores) en coreano.
- Mantenimiento del rendimiento en hablantes tipicos coreanos gracias al entrenamiento combinado.
- Generalizacion sobre dominio externo de clases magistrales en coreano (segun los resultados declarados por el autor).
- Entrada de audio a 16 kHz mono con segmentos de hasta 29,5 s.
- Integracion como adaptador PEFT sobre el modelo base Whisper, con opcion de fusionar pesos (`merge_and_unload`) para inferencia mas rapida.
- No se declaran capacidades de tool calling, agentes, vision, audio generation ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Subtitulacion y transcripcion de habla con disartria en entornos clinicos o de rehabilitacion: el adaptador esta entrenado especificamente para reducir el CER en hablantes con trastornos motores, lo que permite generar transcripciones utilizables en terapias de logopedia y seguimiento.
- Accesibilidad en interfaces de voz para personas con dificultades del habla: al mantener buen rendimiento en habla tipica y disartrica, puede servir como capa ASR unica en aplicaciones de dictado o control por voz sin necesidad de dos modelos separados.
- Transcripcion de clases y conferencias en coreano: los resultados declarados sobre el conjunto externo de clases magistrales (AI-Hub 71627) indican cierta capacidad de generalizacion a dominio lecture, util para actas automaticas y subtitulado de material docente.
- Generacion de actas y notas de reunion en coreano: con segmentacion de audio en fragmentos de hasta 29,5 s, se puede encadenar la transcripcion por ventanas para reuniones largas.
- Investigacion en ASR y adaptacion de dominio: al ser un adaptador LoRA ligero (0,2 GB) sobre un modelo base conocido, es un punto de partida reproducible para estudiar olvido catastrofico y ajuste combinado en habla patologica.
- Despliegue en entornos con recursos limitados: el adaptador se puede fusionar con el modelo base o usar la version GGUF publicada por el autor para inferencia en CPU o GPU de gama media, lo que facilita prototipos y demos.
- Preprocesado de datos de voz para pipelines de NLP en coreano: transcripcion por lotes de corpus de audio para alimentar sistemas de analisis de texto, busqueda o mineria de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Conjunto de evaluacion | Split | Muestra (N) | CER (%) | WER (%) |
|---|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | test | 38.599 | 1,17 | 4,93 |
| Disartria coreana (AI-Hub 013) | test | 15.495 | 0,59 | 1,83 |
| Habla tipica coreana (AI-Hub 109) | test | 23.104 | 1,53 | 6,86 |
| Clases magistrales externas en coreano (AI-Hub 71627) | test | 10.000 | 11,69 | 28,80 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos conjuntos, ni cifras del modelo base sin adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper large-v3-turbo en fp16 requiere aproximadamente 1,6-2 GB de pesos; con activaciones y buffers de decodificacion, un entorno de 4-6 GB de VRAM suele ser suficiente. El adaptador LoRA anade unos 0,2 GB en el repo.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En CPU es viable con la version GGUF publicada por el autor.
- Cabe en GPU de consumo: si, en modelos como RTX 3060/4060/4090 con fp16; en GPUs con menos VRAM puede requerirse cuantizacion o la version GGUF.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), fusion de pesos con `merge_and_unload` para inferencia con `transformers`, y la version GGUF del autor orientada a `transcribe.cpp` (segun la model card). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-lora (este) | 864,6 M base + 55,7 M LoRA | Ventana de audio 30 s | Coreano | MIT | Adaptador especializado en disartria coreana |
| openai/whisper-large-v3-turbo | 864,6 M | Ventana de audio 30 s | Multilingue | MIT (modelo base) | Modelo base sin ajuste; referencia de partida |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria | 864,6 M | Ventana de audio 30 s | Coreano | MIT | Version fusionada del mismo ajuste, publicada por el autor |
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF | 864,6 M | Ventana de audio 30 s | Coreano | MIT | Version cuantizada GGUF para `transcribe.cpp` |

No se dispone en la informacion proporcionada de comparativas con otros adaptadores ASR para disartria coreana ni con modelos ASR coreanos de otros autores.

## Limitaciones y advertencias

- Resultados no verificados: todas las metricas de la model card estan marcadas como `verified: false`; conviene reproducirlas antes de usarlas en produccion.
- Dominio y idioma restringidos: solo coreano (`ko`) y tarea `transcribe`; no se declara soporte multilingue ni de traduccion.
- Contrato de audio estricto: 16 kHz mono y segmentos de hasta 29,5 s; audio mas largo requiere segmentacion externa y puede degradar la coherencia entre ventanas.
- Degradacion en dominio externo: el CER sube al 11,69 % y el WER al 28,80 % en el conjunto externo de clases magistrales, muy por encima de los conjuntos en dominio; el rendimiento en audio fuera de dominio puede ser notablemente peor.
- Riesgo de alucinacion en ASR: como todo modelo generativo de transcripcion, puede producir texto plausible no presente en el audio, especialmente con ruido, silencios o habla muy degradada.
- Sesgos: no se documentan analisis de sesgo por edad, sexo, grado de disartria u otras condiciones; el corpus AI-Hub puede no representar toda la variabilidad de hablantes.
- Licencia MIT: permite uso comercial, pero el modelo base Whisper tambien debe cumplirse; conviene revisar los terminos de `openai/whisper-large-v3-turbo` y de los datasets AI-Hub empleados en el entrenamiento.
- Al ser un adaptador PEFT, requiere cargar el modelo base ademas del adaptador, salvo que se use la version fusionada o la GGUF; esto afecta al despliegue y al consumo de memoria.
- No se documentan limitaciones especificas sobre ruido ambiental, solapamiento de hablantes ni audio telefónico de baja calidad.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Version fusionada: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria
- Version GGUF: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF
- Coleccion del autor: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-lora/blob/main/README.ko.md
