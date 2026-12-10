# PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-lora

## Resumen

El modelo `PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-lora` es un adaptador LoRA de reconocimiento automatico del habla (ASR) para coreano, especializado en habla disartrica (trastornos motores del habla). Lo desarrolla el usuario PL-HFT y se construye sobre el modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`, un FastConformer de 24 capas con decodificador RNNT y capacidad de streaming. El adaptador anade 12,58 millones de parametros entrenables (1,93 % del total) mediante PEFT LoRA inyectado en el encoder.

El problema que aborda es la baja precision de los ASR genericos ante habla disartrica, donde la articulacion atipica degrada la tasa de error. El adaptador se entrena sobre un corpus combinado de habla disartrica y habla tipica coreana (perfiles de AI-Hub 013 y 109), buscando no sacrificar el rendimiento en habla normal mientras mejora la inteligibilidad patologica. Es relevante para aplicaciones de accesibilidad, transcripcion clinica y sistemas de comunicacion asistida en coreano.

El modelo mantiene la configuracion de streaming del base (`att_context_size=[56, 13]`, `target_lang="ko-KR"`), lo que permite inferencia en tiempo real con latencia reducida. El adaptador se distribuye en safetensors y en el formato `.pt` original de NeMo, y requiere un procedimiento de carga especifico mediante `inject_adapter_in_model` en lugar del `PeftModel` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer (24 capas) + decodificador RNNT, adaptador LoRA |
| Parametros totales | 650.580.000 (modelo base) |
| Parametros activos | 12.582.912 entrenables en el adaptador (1,9341 %) |
| Longitud de contexto | `att_context_size=[56, 13]` (ventana de atencion en streaming); segmentos de audio de hasta 29,5 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko), `target_lang="ko-KR"` |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | `adapter_model.safetensors` (recomendado) y `adapter_model.pt` (original NeMo) |

## Arquitectura y entrenamiento

El modelo base es un `EncDecRNNTBPEModel` de NeMo: un encoder FastConformer con atencion cache-aware de 24 capas y un decodificador RNNT con tokenizacion BPE. La configuracion de contexto de atencion `[56, 13]` habilita streaming con una ventana limitada, lo que reduce la latencia frente a un encoder de atencion completa. El adaptador LoRA se inyecta con `peft.inject_adapter_in_model(...)` sobre las proyecciones `linear_q`, `linear_k`, `linear_v`, `linear_out`, `linear_fc1` y `linear_fc2`, con `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y `bias="none"`. Segun la model card, se aplicaron 96 proyecciones `self_attn` del encoder en las 24 capas.

El entrenamiento consistio en una unica epoca sobre un corpus combinado de habla disartrica y tipica coreana (perfil `combine` del proyecto PL-HFT, fuentes AI-Hub 013 y 109). La model card advierte de que el scheduler de NeMo mantuvo la tasa de aprendizaje en `min_lr = 1.0e-06` tras el calentamiento, lo que produjo actualizaciones conservadoras y una mejora modesta sobre la linea base zero-shot: de 7,11 % a 6,82 % de CER en el test combinado. No se documentan etapas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en coreano, con enfasis en habla disartrica.
- Transcripcion en streaming gracias a la atencion cache-aware del encoder FastConformer.
- Procesamiento de segmentos de audio de hasta 29,5 s a 16 kHz mono.
- Salida con tokenizacion BPE mediante el decodificador RNNT.
- Idioma fijado mediante prompt `target_lang="ko-KR"`.
- No soporta tool calling ni function calling (es un modelo puramente ASR).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision ni audio mas alla de la transcripcion de voz.
- No se documentan capacidades multilingues: solo coreano.

## Casos de uso

- Accesibilidad para personas con disartria: transcripcion de voz con articulacion atipica en aplicaciones de comunicacion asistida, aprovechando el ajuste especifico sobre el corpus disartrico.
- Subtitulado en tiempo real de intervenciones de hablantes con trastornos motores del habla: el modo streaming y la ventana `[56, 13]` permiten baja latencia en entornos de videollamada o eventos.
- Documentacion clinica: transcripcion de sesiones de logopedia o evaluacion fonoaudiologica donde el paciente presenta disartria, con CER reportado del 7,22 % en el test especifico.
- Asistentes de voz para pacientes con movilidad reducida: el modelo puede alimentar interfaces de control por voz en coreano con habla degradada.
- Transcripcion de clases y conferencias en coreano: el modelo reporta un CER del 14,08 % en un test externo de habla de conferencias (AI-Hub 71627), adecuado para actas automaticas con revision posterior.
- Investigacion en ASR clinico: el adaptador sirve como punto de partida para experimentos de fine-tuning sobre habla patologica, dado su bajo coste de parametros entrenables (1,93 %).
- Integracion en pipelines de transcripcion por lotes: al ser un adaptador LoRA sobre NeMo, puede combinarse con el modelo base para procesar grabaciones de habla tipica y disartrica en un mismo flujo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`verified: false`):

| Dataset de test | N | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | 38.599 | 6,82 | 23,75 |
| Disartria coreana (AI-Hub 013) | 15.495 | 7,22 | 24,25 |
| Habla tipica coreana (AI-Hub 109) | 23.104 | 6,57 | 23,42 |
| Habla de conferencias externa (AI-Hub 71627) | 10.000 | 14,08 | 34,97 |

La model card indica que la linea base zero-shot obtenia 7,11 % de CER en el test combinado, frente al 6,82 % del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 650,58 M de parametros totales, la inferencia en fp32 requeriria aproximadamente 2,6 GB solo para pesos, mas activaciones y buffers de streaming.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo (RTX 3060, RTX 4090) y con aceleradores de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: si, por el reducido numero de parametros, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`) con PEFT para cargar el adaptador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (disartria coreana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-lora | 650,58 M (12,58 M entrenables) | `[56, 13]` streaming | 7,22 % | OpenMDW-1.1 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 650,58 M | `[56, 13]` streaming | 7,11 % (combinado, zero-shot) | OpenMDW-1.1 | Hugging Face |
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria (merged) | 650,58 M | `[56, 13]` streaming | no disponible | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de otros modelos ASR coreanos especializados en disartria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre la linea base es modesta (7,11 % a 6,82 % de CER) debido a que el scheduler mantuvo `min_lr = 1.0e-06` tras el calentamiento, segun reconoce la model card.
- Entrenamiento de una sola epoca, lo que limita la convergencia del adaptador.
- Solo soporta coreano; no hay capacidades multilingues documentadas.
- Requiere un procedimiento de carga no estandar (`inject_adapter_in_model`), incompatible con `PeftModel.from_pretrained(...)`.
- El WER es elevado (23-35 %) incluso con CER bajo, lo que sugiere errores en palabras completas que pueden afectar a transcripciones literales.
- El CER del 14,08 % en habla de conferencias externa indica una degradacion notable fuera del dominio de entrenamiento.
- Riesgo de sesgo hacia las caracteristicas de los corpus AI-Hub 013 y 109; el rendimiento en otras variedades de disartria o acentos no esta documentado.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial, ya que la model card la etiqueta como `license: other`.
- No se documentan resultados de benchmarks verificados de forma independiente (`verified: false` en todos los resultados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-lora
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo fusionado (merged): https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria
- Coleccion "Korean Dysarthria Speech Recognition (ASR)": https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- NeMo Toolkit: https://github.com/NVIDIA-NeMo/NeMo
