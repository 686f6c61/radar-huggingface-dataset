# PL-HFT/qwen3-asr-0.6b-ko-dysarthria-lora

## Resumen

El modelo `PL-HFT/qwen3-asr-0.6b-ko-dysarthria-lora` es un adaptador LoRA de reconocimiento automatico del habla (ASR) para coreano, especializado en habla disartrica (trastornos del habla de origen neurologico) y afinado sobre el modelo base `Qwen/Qwen3-ASR-0.6B-hf`, que combina un LLM Qwen3 de 0.6B parametros con un codificador de audio AuT. Lo desarrolla el usuario PL-HFT y se distribuye como adaptador PEFT sobre el modelo base, con licencia Apache 2.0.

El problema que resuelve es concreto y bien documentado en la model card: cuando el modelo base se afina unicamente con habla disartrica, su rendimiento en habla tipica coreana se degrada de forma acusada (CER del 4,63 % al 15,01 % en fine-tuning completo, y al 8,02 % con LoRA solo sobre disartria). Este adaptador aplica un fine-tuning LoRA conjunto de una epoca sobre un corpus combinado de habla disartrica y habla tipica, lo que elimina ese compromiso entre dominios y reduce el CER simultaneamente en ambos: del 4,26 % al 0,79 % en disartria y del 4,63 % al 1,97 % en habla tipica.

Es relevante ahora porque demuestra que un adaptador ligero (5,62 % de parametros entrenables sobre un modelo de menos de 1B) puede corregir el sesgo de dominio tipico de los fine-tunings especializados en ASR clinico, manteniendo el rendimiento en el dominio general. El repositorio ocupa 0,2 GB y esta pensado para integrarse en pipelines con `transformers >= 5.13.0` y `peft >= 0.14.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-ASR-0.6B (LLM Qwen3-0.6B + codificador de audio AuT) |
| Parametros totales | 828.989.440 (modelo base); adaptador LoRA de 46.563.328 parametros entrenables (5,6169 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 29,5 s) |
| Tipos de cuantizacion | no disponible en este repositorio; existe una version GGUF en `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF` |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos base en safetensors, GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-ASR-0.6B-hf`, un modelo de reconocimiento de voz que empareja un LLM Qwen3 de 0.6B parametros con un codificador de audio AuT. El adaptador es un PEFT LoRA con rango `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y `bias="none"`, aplicado sobre 250 modulos objetivo: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento emplea SFT con plantilla de chat, donde la salida del asistente sigue el formato `language Korean<asr_text>{transcript}`. El contrato de audio exige 16 kHz mono y segmentos de duracion menor o igual a 29,5 s.

El punto tecnico central es el entrenamiento conjunto sobre el perfil `combine` del proyecto PL-HFT: un corpus que mezcla habla disartrica coreana (AI-Hub 013) y habla tipica coreana (AI-Hub 109), con una sola epoca de fine-tuning LoRA. La model card documenta que este enfoque evita la degradacion cruzada entre dominios que aparece al afinar solo con disartria, y que el resultado mejora ambos dominios a la vez. No se detalla en la informacion disponible el numero total de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en coreano, con especial robustez ante habla disartrica.
- Transcripcion de habla tipica coreana sin la degradacion tipica de los fine-tunings especializados.
- Salida con prefijo de idioma (`language Korean<asr_text>...`) que debe recortarse tras la etiqueta `<asr_text>`.
- Procesamiento de audio a 16 kHz mono con segmentos de hasta 29,5 s.
- Integracion con el ecosistema `transformers` y `peft` mediante `Qwen3ASRForConditionalGeneration` y `PeftModel`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio de entrada adicional ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado y transcripcion de habla disartrica en entornos clinicos o de accesibilidad: el adaptador reduce el CER al 0,79 % en el conjunto de test de disartria (AI-Hub 013), lo que lo hace adecuado para generar transcripciones de pacientes con trastornos neurologicos del habla.
- Sistemas de dictado asistido para personas con disartria: al mantener un CER del 1,97 % en habla tipica, el mismo modelo sirve tanto para el usuario con dificultades como para interlocutores sin ellas, sin necesidad de cambiar de modelo.
- Transcripcion de reuniones y clases en coreano: el modelo conserva buen rendimiento en habla tipica (CER 1,97 % en AI-Hub 109), por lo que puede usarse en pipelines de actas y subtitulado de contenido general.
- Investigacion en ASR clinico: el adaptador sirve como punto de partida reproducible para experimentos de fine-tuning conjunto disartria + habla tipica, con hiperparametros LoRA documentados (r=64, alpha=128) y un porcentaje de parametros entrenables del 5,62 %.
- Evaluacion comparativa de estrategias de adaptacion: al existir versiones merged, LoRA y GGUF del mismo modelo, permite comparar fine-tuning completo frente a LoRA frente a cuantizacion sobre el mismo corpus.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo base de 0.6B, puede cargarse junto al base en GPUs de consumo y en CPU/MPS, segun el codigo de ejemplo de la model card.
- Preprocesado de audio para pipelines de datos: la salida estructurada con etiqueta `<asr_text>` facilita el parseo automatico de transcripciones en procesos ETL de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Muestras (N) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | 38.599 | 1,51 | 5,70 |
| Disartria coreana (AI-Hub 013) | 15.495 | 0,79 | 1,98 |
| Habla tipica coreana (AI-Hub 109) | 23.104 | 1,97 | 8,02 |
| Test externo de habla de conferencias en coreano (AI-Hub 71627) | 10.000 | 13,11 | 32,03 |

La model card documenta ademas la evolucion del CER frente al modelo base: disartria de 4,26 % a 0,79 % y habla tipica de 4,63 % a 1,97 % con el entrenamiento conjunto. El test externo de conferencias (AI-Hub 71627) muestra una degradacion notable (CER 13,11 %), lo que indica que el adaptador no generaliza igual de bien fuera de los dominios de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 828.989.440 parametros; en bfloat16 ocupa aproximadamente 1,6 GB y el adaptador LoRA anade unos 0,09 GB (46,5 M de parametros), por lo que la huella total ronda los 1,7-1,8 GB en precision nativa.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 4090, A100 o H100 ofrecen margen sobrado, pero el modelo esta claramente en el rango de GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; el codigo de ejemplo soporta CUDA, MPS y CPU.
- Opciones de despliegue: `transformers` (>= 5.13.0) con `peft` (>= 0.14.0) segun el quickstart; existe una version GGUF para `transcribe.cpp` en el repositorio `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF`, lo que abre la puerta a llama.cpp y entornos similares.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER disartria (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/qwen3-asr-0.6b-ko-dysarthria-lora (este) | 0,6B base + 46,5M LoRA | segmentos <= 29,5 s | 0,79 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-ASR-0.6B-hf (base) | 0,6B | segmentos <= 29,5 s | 4,26 % (segun model card) | no disponible en la informacion | Hugging Face |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria (merged) | 0,6B | segmentos <= 29,5 s | no disponible | Apache 2.0 | Hugging Face (transformers) |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF | 0,6B cuantizado | segmentos <= 29,5 s | no disponible | Apache 2.0 | Hugging Face (GGUF) |

No se dispone en la informacion proporcionada de modelos de terceros comparables con metricas verificables en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Solo soporta coreano; no se documenta capacidad multilingue en este adaptador.
- El test externo de habla de conferencias (AI-Hub 71627) arroja un CER del 13,11 % y un WER del 32,03 %, muy superior al de los dominios de entrenamiento; la generalizacion fuera de disartria y habla tipica de los corpus AI-Hub es limitada.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; no hay evaluacion independiente.
- El audio debe ser 16 kHz mono y segmentos de hasta 29,5 s; audios mas largos requieren segmentacion previa.
- Requiere `transformers >= 5.13.0` y `peft >= 0.14.0`; versiones anteriores pueden no cargar `Qwen3ASRForConditionalGeneration`.
- La salida incluye prefijos (`language Korean<asr_text>...`) que deben eliminarse antes de usar la transcripcion en produccion.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al tratarse de un modelo de 0.6B, cabe esperar errores en audio ruidoso o con solapamiento de hablantes, aunque no hay datos especificos.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base `Qwen/Qwen3-ASR-0.6B-hf`, que no se detalla en la informacion proporcionada.
- El adaptador no incluye capacidades de agente, tool calling ni vision; su uso esta acotado a transcripcion de voz.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Version merged: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria
- Version GGUF: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Coleccion del proyecto: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Model card en coreano: https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria-lora/blob/main/README.ko.md
