# nguyenhuulong312/zaic2026-lifemate

## Resumen

LifeMate es un sistema compuesto presentado por el equipo Contrastive al desafio ZAIC 2026, publicado en Hugging Face bajo el identificador `nguyenhuulong312/zaic2026-lifemate`. No se trata de un unico modelo de lenguaje, sino de un ensemble que combina un motor de reconocimiento automatico del habla (ASR) y un modelo de lenguaje con multiples adaptadores LoRA. El ASR es un PhoWhisper-large ajustado con LoRA sobre audio del split TRAIN y fusionado en fp16; el LLM base es Qwen3.5-4B, sobre el que se aplican tres adaptadores LoRA de rango 16 entrenados con datos SFT distintos.

El sistema resuelve una tarea de conversacion por voz en vietnamita: transcribe el audio del usuario y genera respuestas mediante un voto por mayoria a nivel de paso entre tres "votantes" (variantes del LLM con distintos adaptadores y parametros de decodificacion). La imagen Docker enviada al concurso sirve un unico GGUF Q8_0 del LLM y aplica los tres adaptadores por peticion.

La relevancia de esta ficha es documental: el repositorio contiene pesos, adaptadores, datos de entrenamiento y codigo de entrenamiento, lo que permite reproducir el sistema. El conjunto suma 5.840 B de parametros (4.297 B del LLM, menos de 5 B, mas el ASR), y el repo ocupa 6.0 GB. La licencia es Apache 2.0 y el unico idioma declarado es el vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: ASR PhoWhisper-large (encoder-decoder transformer) con LoRA fusionado en fp16 + LLM Qwen3.5-4B con tres adaptadores LoRA (r=16) y voto por mayoria a nivel de paso |
| Parametros totales | 5.840 B (LLM 4.297 B + ASR) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 para el LLM; ASR en fp16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores y ASR), GGUF Q8_0 (LLM servido) |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos etapas. La primera es un PhoWhisper-large ajustado con LoRA sobre el audio del split TRAIN del concurso, fusionado en fp16 y guardado en `asr_a1/`; se conservan tambien el adaptador (`asr_a1_adapter/`) y los prompts de contexto Whisper de los clips de entrenamiento (`asr_a1_prompts/asr_prompts_train.json`). La segunda etapa es un LLM Qwen3.5-4B sobre el que se entrenaron tres adaptadores LoRA de rango 16 con datos SFT distintos: `llm_adapter_v2/` (votante 0, `all_q35h_e3`), `llm_adapters_v5/all_b2_k0/` (votante 1) y `llm_adapters_v5/all_b1n1/` (votante 2).

El entrenamiento se realizo exclusivamente con el split TRAIN de los organizadores (`data/train`), segun declara el autor. El votante 2 utiliza ademas variantes contrafactuales del TRAIN (`b1_data/synth_b1all`) reproducidas en el entorno de herramientas del TRAIN (`ToolEnv`), junto con la lista de identificadores `b1all_n1.json`. En inferencia, la imagen enviada aplica los tres adaptadores sobre un unico GGUF Q8_0 y combina las salidas mediante voto por mayoria a nivel de paso, con parametros de decodificacion k=3 para los votantes 0 y 2 y k=0 para el votante 1. El repositorio incluye tambien dos votantes extra (3 y 4, `all_nz1` y `all_rn2`) que no forman parte de la imagen enviada, y modelos y datos de versiones anteriores (v1/v2) que tampoco se usan.

## Capacidades

- Reconocimiento automatico del habla en vietnamita mediante PhoWhisper-large ajustado.
- Generacion de texto en vietnamita con Qwen3.5-4B y adaptadores especificos de la tarea.
- Conversacion por voz de extremo a extremo (transcripcion mas respuesta).
- Uso de entorno de herramientas (ToolEnv) en el entrenamiento del votante 2, segun la model card.
- Ensemble con voto por mayoria a nivel de paso entre tres votantes para robustecer la respuesta.
- Capacidades multilingues: solo vietnamita declarado.
- Capacidades de vision, audio nativo del LLM o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional por voz en vietnamita: el pipeline ASR mas LLM permite transcribir la intervencion del usuario y generar una respuesta en el mismo idioma, adecuado para aplicaciones de atencion al ciudadano o soporte telefonico en vietnamita.
- Transcripcion de audio con contexto: el ASR conserva los prompts de contexto Whisper de los clips de entrenamiento, lo que permite reutilizar ese contexto en la transcripcion de audios similares.
- Generacion de respuestas con ensemble para reducir varianza: el voto por mayoria entre tres adaptadores aporta robustez frente a respuestas atipicas de un unico modelo, util en entornos donde la consistencia importa.
- Reproduccion de experimentos de investigacion: el repositorio incluye codigo de entrenamiento, adaptadores y datos SFT, lo que permite reproducir el sistema y estudiar el efecto del voto por mayoria y de los datos contrafactuales.
- Evaluacion de tecnicas de adaptacion eficiente: los adaptadores LoRA de rango 16 sobre Qwen3.5-4B sirven como caso de estudio para ajuste con recursos limitados.
- Despliegue en contenedor: la imagen Docker con GGUF Q8_0 y aplicacion de adaptadores por peticion facilita el despliegue reproducible en entornos con GPU modesta.
- Prototipado de agentes con herramientas: el uso de ToolEnv durante el entrenamiento del votante 2 sugiere escenarios de razonamiento multi-paso con llamadas a herramientas, aunque la informacion disponible no detalla el alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el LLM Q8_0 de 4.297 B ocupa aproximadamente 4,5-5 GB de pesos; con overhead de contexto y los tres adaptadores aplicados por peticion, se estima un consumo de 6-8 GB, aunque no hay medicion publicada.
- El ASR PhoWhisper-large en fp16 anade aproximadamente 1,5 GB de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el sistema es compatible con GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y con A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, segun el tamano del LLM cuantizado; el ASR en fp16 requiere VRAM adicional.
- Opciones de despliegue: la imagen Docker del autor sirve GGUF Q8_0, por lo que es compatible con llama.cpp y derivados como Ollama; vLLM o TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LifeMate (este modelo) | 5.840 B (LLM 4.297 B + ASR) | no disponible | Apache 2.0 | Hugging Face, repo de 6.0 GB |
| Qwen3.5-4B (base del LLM) | 4 B | no disponible | no disponible en esta ficha | Hugging Face |
| PhoWhisper-large (base del ASR) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa con alternativas de la misma categoria (sistemas de conversacion por voz en vietnamita) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El unico idioma declarado es el vietnamita; el rendimiento en otros idiomas no esta documentado.
- El sistema se entreno exclusivamente con el split TRAIN del concurso, lo que puede limitar la generalizacion fuera de la distribucion de esos datos.
- El LLM base es Qwen3.5-4B, con la consiguiente propension a alucinaciones inherente a modelos de ese tamano; el voto por mayoria mitiga pero no elimina el riesgo.
- No hay benchmarks publicados, por lo que no es posible cuantificar la calidad frente a alternativas.
- La longitud de contexto no esta documentada.
- El repositorio incluye votantes extra y versiones antiguas que no forman parte de la imagen enviada; es necesario distinguir que artefactos se usan realmente.
- La licencia Apache 2.0 permite uso comercial, pero los pesos base de Qwen3.5-4B y PhoWhisper-large pueden tener condiciones propias que deben verificarse.
- El sistema depende de un pipeline de dos etapas (ASR y LLM), por lo que los errores de transcripcion se propagan a la respuesta.
- No hay informacion sobre sesgos especificos ni sobre el proceso de alineacion (RLHF/DPO) del LLM base.

## Enlaces

- Hugging Face: https://huggingface.co/nguyenhuulong312/zaic2026-lifemate
- Modelo base del LLM: https://huggingface.co/Qwen/Qwen3.5-4B (referenciado en la model card)
- PhoWhisper-large: no disponible enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
