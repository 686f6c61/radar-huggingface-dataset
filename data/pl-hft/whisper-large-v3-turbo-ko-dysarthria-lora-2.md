# PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA

## Resumen

El modelo `PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA` es un adaptador LoRA (PEFT) sobre el modelo base `openai/whisper-large-v3-turbo`, especializado en reconocimiento automático del habla (ASR) en coreano para hablantes con disartria, un trastorno del habla de origen neurológico que degrada la articulación. Lo desarrolla el proyecto PL-HFT y se publica bajo licencia MIT.

El problema que aborda es doble: el ajuste fino exclusivo sobre habla disártrica mejora el reconocimiento de estos hablantes pero provoca un deterioro severo en hablantes típicos (olvido catastrófico). Este adaptador se entrena conjuntamente sobre un corpus combinado de habla disártrica y habla típica coreana (perfil "combine"), logrando mejoras simultáneas en ambos dominios y mejor generalización en un conjunto externo no visto.

El adaptador entrena únicamente 55.705.600 de los 864.583.680 parámetros del modelo base (un 6,44 %), lo que lo hace ligero (0,2 GB en el repositorio) y fácil de integrar sobre el Whisper original mediante `peft`. Requiere audio de 16 kHz mono en segmentos de hasta 29,5 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-Decoder Transformer (Whisper large-v3-turbo) con adaptador PEFT LoRA |
| Parametros totales | 864.583.680 (modelo base) |
| Parametros activos | 55.705.600 entrenables en el adaptador (6,4431 %) |
| Longitud de contexto | Segmentos de audio de hasta 29,5 s |
| Tipos de cuantizacion | No disponible en este repositorio (existe una variante GGUF separada para transcribe.cpp) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tipo de adaptador | LoRA: r=64, lora_alpha=128, lora_dropout=0.05, bias="none" |
| Modulos objetivo | q_proj, k_proj, v_proj, out_proj, fc1, fc2 (232 modulos) |
| Contrato de audio | 16 kHz mono, duracion <= 29,5 s |
| Tarea | automatic-speech-recognition (`transcribe`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR. La capa LoRA se inserta en los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `out_proj`) y en las capas feed-forward (`fc1`, `fc2`), cubriendo 232 modulos con rango 64 y `lora_alpha` 128. Solo se actualizan 55,7 millones de parametros, lo que permite un ajuste eficiente en memoria sin modificar los pesos base.

El entrenamiento se realiza durante una sola epoca sobre un corpus combinado de habla disartrica y habla tipica coreana (perfil "combine" del proyecto PL-HFT, derivado de los conjuntos AI-Hub 013 y 109). La motivacion declarada es evitar el sobreajuste al dominio disartrico y el olvido catastrofico en hablantes tipicos. No se detalla en la informacion disponible el numero exacto de horas de audio, la composicion precisa del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en ASR). Se ofrece tambien una version fusionada (`transformers`) y una cuantizada GGUF para `transcribe.cpp`.

## Capacidades

- Transcripcion de voz a texto en coreano (`transcribe`) sobre audio de 16 kHz mono.
- Reconocimiento mejorado de habla disartrica, con CER declarado del 0,59 % en el conjunto de test de disartria.
- Mantenimiento del rendimiento en hablantes tipicos (CER del 1,53 % en test tipico), evitando el olvido catastrofico.
- Generalizacion a dominios externos no vistos (por ejemplo, habla de conferencias: CER del 11,69 %).
- Integracion sencilla mediante `peft` y `transformers` sobre el modelo base.
- Posibilidad de fusionar los pesos LoRA en el modelo base para inferencia mas rapida.
- No soporta tool calling, agentes, vision ni audio multimodal mas alla de ASR.

## Casos de uso

- Accesibilidad para personas con disartria: transcripcion de voz en tiempo (casi) real para usuarios con trastornos neuromotores del habla, aprovechando el CER bajo (0,59 %) en el dominio disartrico.
- Subtitulado de contenido coreano: generacion de subtitulos para videos, clases o reuniones, con buen rendimiento tanto en habla tipica como en habla deteriorada.
- Historial clinico y documentacion medica: dictado de notas por parte de pacientes o profesionales con habla afectada, reduciendo errores de transcripcion frente a Whisper sin ajustar.
- Asistentes de voz para personas mayores o con patologias del habla: integracion en interfaces de control por voz donde el habla no es nitida.
- Transcripcion de conferencias y clases magistrales en coreano: el modelo generaliza a dominios externos (CER del 11,69 % en AI-Hub 71627), aunque con mayor tasa de error que en dominios de entrenamiento.
- Investigacion en ASR clinico: base ligera (0,2 GB) para experimentar con adaptadores LoRA sobre Whisper en otros idiomas o patologias, reutilizando la receta de entrenamiento combinado.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 55,7 M de parametros, puede cargarse junto al modelo base en una sola GPU consumer y fusionarse para reducir latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en la model card:

| Conjunto de test | Muestras (N) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + tipico (AI-Hub 013 + 109) | 38.599 | 1,17 | 4,93 |
| Disartria (AI-Hub 013) | 15.495 | 0,59 | 1,83 |
| Tipico (AI-Hub 109) | 23.104 | 1,53 | 6,86 |
| Externo coreano, conferencias (AI-Hub 71627) | 10.000 | 11,69 | 28,80 |

No se han publicado en la informacion disponible resultados comparativos frente a Whisper large-v3-turbo sin ajustar ni frente a otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base large-v3-turbo en fp16 ocupa aproximadamente 1,7 GB de pesos; con el adaptador LoRA y activaciones, el consumo tipico ronda los 2-4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en Apple Silicon via MPS.
- Opciones de despliegue: `transformers` + `peft`, modelo fusionado con `merge_and_unload`, y variante GGUF para `transcribe.cpp`. No se menciona soporte explicito para vLLM, TGI o llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA | 55,7 M entrenables (base 864,6 M) | <= 29,5 s | Coreano | MIT | Hugging Face (adaptador PEFT) |
| openai/whisper-large-v3-turbo | 864,6 M | <= 30 s | Multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | <= 30 s | Multilingue | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras variantes ajustadas para disartria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no esta pensado para otros idiomas.
- Limita la entrada a segmentos de hasta 29,5 s; audios mas largos deben trocearse.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El rendimiento en dominios externos (conferencias) es notablemente peor (CER del 11,69 %, WER del 28,80 %) que en los dominios de entrenamiento.
- Riesgo de alucinacion en pasajes de silencio o ruido, comun en modelos Whisper.
- Posibles sesgos derivados de la composicion del corpus AI-Hub (hablantes coreanos, condiciones de grabacion concretas).
- Requiere cargar el modelo base `openai/whisper-large-v3-turbo` ademas del adaptador; no es un modelo autonomo.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones de los datasets AI-Hub empleados en el entrenamiento.
- No se documentan tasas de error por subgrupos (edad, sexo, gravedad de la disartria).

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-LoRA
- Modelo fusionado: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria
- Version GGUF: https://huggingface.co/PL-HFT/whisper-large-v3-turbo-ko-dysarthria-GGUF
- Coleccion: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
