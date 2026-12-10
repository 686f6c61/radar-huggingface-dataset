# PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA

## Resumen

El modelo `PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA` es un adaptador LoRA de reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica, desarrollado por el usuario PL-HFT. Se construye sobre el modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b`, un sistema ASR en streaming de NVIDIA basado en FastConformer de 24 capas con decodificador RNNT (Recurrent Neural Network Transducer) y aproximadamente 650 millones de parametros. El adaptador anade 12,58 millones de parametros entrenables (un 1,93% del total) mediante PEFT LoRA.

El problema que aborda es la degradacion del reconocimiento del habla en personas con disartria, un trastorno neurologico del habla que afecta a la articulacion y que reduce severamente la precision de los sistemas ASR convencionales. El autor ha ajustado el modelo sobre un corpus combinado de habla disartrica y habla tipica coreana, con el objetivo de mejorar la transcripcion de estos usuarios sin sacrificar el rendimiento sobre habla convencional.

La relevancia actual radica en que los adaptadores LoRA permiten especializar modelos ASR de tamano medio con un coste de entrenamiento minimo y manteniendo la capacidad de streaming del modelo base. El adaptador se distribuye en formato safetensors y esta pensado para inyectarse sobre el modelo NeMo original, no como un modelo independiente. La mejora reportada es modesta (CER del 7,11% al 6,82% en el conjunto combinado), lo que el propio autor atribuye a una tasa de aprendizaje conservadora durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer (24 capas) + decodificador RNNT, con adaptador LoRA inyectado |
| Parametros totales | 650.580.000 (modelo base); adaptador LoRA: 12.582.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de tokens; ventana de atencion en streaming `att_context_size=[56, 13]`; segmentos de audio de hasta 29,5 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | OpenMDW-1.1 (licencia del modelo base NVIDIA) |
| Formato de pesos | `adapter_model.safetensors` (recomendado) y `adapter_model.pt` |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre un `EncDecRNNTBPEModel` de NeMo mediante `peft.inject_adapter_in_model(...)`, no mediante el flujo estandar `PeftModel.from_pretrained(...)`. La configuracion LoRA es `r=64`, `lora_alpha=128`, `lora_dropout=0.05` y `bias="none"`. Los modulos objetivo son `linear_q`, `linear_k`, `linear_v`, `linear_out`, `linear_fc1` y `linear_fc2`; en la practica se aplicaron a 96 proyecciones `self_attn` del encoder a lo largo de las 24 capas (`linear_q`, `linear_k`, `linear_v`, `linear_out`). El contrato de audio es 16 kHz mono con segmentos de duracion menor o igual a 29,5 s, y la configuracion de streaming usa `target_lang="ko-KR"`.

El entrenamiento se realizo sobre un perfil combinado de habla disartrica y habla tipica coreana (corpus AI-Hub 013 y 109) durante 1 epoca. El autor advierte que el scheduler de NeMo mantuvo la tasa de aprendizaje en `min_lr = 1.0e-06` tras el warmup, lo que produjo actualizaciones de pesos conservadoras y una mejora modesta frente al baseline zero-shot (CER del 7,11% al 6,82% en el conjunto combinado). No se documentan en la informacion disponible detalles sobre volumen total de horas de audio, composicion exacta del dataset ni uso de tecnicas de aumento de datos.

## Capacidades

- Reconocimiento automatico del habla en coreano, con enfasis en habla disartrica.
- Transcripcion en modo streaming gracias a la arquitectura Cache-Aware FastConformer del modelo base.
- Manejo de segmentos de audio de hasta 29,5 s a 16 kHz mono.
- Decodificacion RNNT con tokenizador BPE.
- Soporte de configuracion de idioma objetivo (`ko-KR`).
- No se documentan capacidades de tool calling, agentes, vision, audio multimodal ni modo de razonamiento extendido, por tratarse de un modelo puramente ASR.

## Casos de uso

- Subtitulacion y transcripcion asistida para personas con disartria: el adaptador mejora la transcripcion de habla con articulacion alterada, lo que resulta util en herramientas de accesibilidad y comunicacion aumentativa.
- Sistemas de dictado clinico o terapeutico: permite transcribir sesiones de logopedia o evaluaciones del habla para su analisis posterior, con un CER reportado del 7,22% en el conjunto de disartria.
- Atencion al cliente en coreano con habla atipica: el modelo base en streaming permite transcripcion en tiempo real de llamadas, y el adaptador reduce errores en usuarios con trastornos del habla.
- Investigacion en ASR clinico: sirve como punto de partida reproducible (adaptador LoRA ligero de 0,1 GB) para experimentos de ajuste fino sobre corpus de habla patologica.
- Transcripcion de clases y conferencias en coreano: el modelo reporta un CER del 14,08% en un conjunto externo de habla de conferencias (AI-Hub 71627), lo que lo hace util para actas automaticas.
- Integracion en pipelines de accesibilidad en dispositivos: al ser un adaptador de 12,58 millones de parametros sobre un modelo de 650 millones, puede desplegarse junto al modelo base en entornos con recursos moderados.
- Prototipado rapido de ASR especializado: la inyeccion LoRA permite intercambiar adaptadores sin recargar el modelo base completo, facilitando la experimentacion con distintos dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Conjunto de evaluacion | Muestras (N) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + habla tipica (AI-Hub 013 + 109) | 38.599 | 6,82 | 23,75 |
| Disartria (AI-Hub 013) | 15.495 | 7,22 | 24,25 |
| Habla tipica (AI-Hub 109) | 23.104 | 6,57 | 23,42 |
| Externo de conferencias en coreano (AI-Hub 71627) | 10.000 | 14,08 | 34,97 |

El autor indica que el CER en el conjunto combinado mejoro del 7,11% (baseline zero-shot) al 6,82% con el adaptador. No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base de 650 millones de parametros requiere el grueso de la memoria.
- VRAM estimada para inferencia en precision completa (fp32): en torno a 2,6 GB solo para pesos, mas overhead de activaciones y decodificacion; en fp16/bf16 aproximadamente 1,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput y streaming concurrente.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores, siempre que se use el modelo base en fp16.
- Opciones de despliegue: NeMo Toolkit (`nemo_toolkit[asr]`), con carga via `inject_adapter_in_model` y `set_peft_model_state_dict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA | 650 M base + 12,58 M adaptador | Coreano | ASR streaming + disartria (LoRA) | OpenMDW-1.1 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 650 M | Multilingue (segun modelo base) | ASR streaming general | OpenMDW-1.1 | Hugging Face |
| PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria | 650 M (fusionado) | Coreano | ASR + disartria (modelo fusionado) | OpenMDW-1.1 | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otras alternativas de ASR especializado en disartria.

## Limitaciones y advertencias

- La mejora sobre el baseline es modesta (CER del 7,11% al 6,82%), atribuida por el autor a una tasa de aprendizaje conservadora durante el entrenamiento; no debe esperarse una ganancia grande.
- El adaptador no es un modelo autonomo: requiere cargar el modelo base de NVIDIA y usar el flujo de inyeccion NeMo + PEFT, no `PeftModel.from_pretrained`.
- Solo soporta coreano; no se ha validado para otros idiomas.
- El WER es elevado (23-35% segun el conjunto), lo que limita su uso en escenarios que exijan transcripcion casi perfecta.
- El rendimiento cae en dominios externos (CER del 14,08% en habla de conferencias), lo que sugiere sobreajuste al dominio de entrenamiento.
- La licencia OpenMDW-1.1 impone condiciones; debe revisarse antes de uso comercial.
- No se documentan evaluaciones de sesgos, robustez ante ruido ni comportamiento con acentos regionales del coreano.
- Riesgo de alucinacion y errores de sustitucion propios de los sistemas RNNT, especialmente en audio con ruido o solapamiento de hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria-LoRA
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Version fusionada: https://huggingface.co/PL-HFT/nemotron-3.5-asr-streaming-0.6b-ko-dysarthria
- Coleccion: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Licencia OpenMDW-1.1 (referencia del modelo base): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- NeMo Toolkit: https://github.com/NVIDIA-NeMo/NeMo
