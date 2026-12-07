# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria

## Resumen

OmniASR CTC 1B v2 Korean Dysarthria es un modelo de reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica, publicado por el usuario PL-HFT. Se trata de un checkpoint fusionado (merge) que parte del modelo nativo OmniASR CTC 1B v2 de Meta y le incorpora un adaptador LoRA entrenado sobre corpus coreanos de habla disartrica (AI-Hub 013) y habla tipica (AI-Hub 109). El resultado es un modelo autonomo en FP32 que no requiere descargar los pesos base ni cargar un adaptador PEFT por separado.

La arquitectura es un `wav2vec2_asr` nativo de fairseq2 con decodificacion CTC y 975.675.056 parametros (aproximadamente 1B). El modelo trabaja con audio mono a 16 kHz y fue entrenado con segmentos de hasta 29,5 segundos. Su relevancia radica en la mejora del reconocimiento de habla atipica en coreano, un nicho poco cubierto por los modelos ASR generalistas, manteniendo un rendimiento razonable sobre habla tipica.

La licencia es Apache 2.0 y el repositorio ocupa 3,9 GB en formato safetensors. El modelo esta pensado para inferencia mediante la libreria fairseq2 y el runtime `omnilingual-asr`, no para ecosistemas habituales como Transformers o whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fairseq2 `wav2vec2_asr` (variante `1b_v2`) con decodificacion CTC |
| Parametros totales | 975.675.056 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (segmentos de entrenamiento de hasta 29,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP32 con tokenizer SentencePiece incluido) |

## Arquitectura y entrenamiento

El modelo es un `wav2vec2_asr` de fairseq2 en su variante `1b_v2`, con un cabezal CTC para la transcripcion. La fusion se realizo sumando `(128 / 64) * (B @ A)` a 288 pesos de proyeccion del encoder en FP32; el cabezal CTC y el resto de tensores conservaron sus valores originales. El checkpoint resultante incluye todos los pesos y el tokenizer nativo, de modo que el loader funciona sin descargar los pesos base ni aplicar un adaptador PEFT.

El adaptador se entreno sobre un corpus combinado de habla disartrica (AI-Hub 013) y habla tipica (AI-Hub 109): 321.135 enunciados y 514,37 horas en entrenamiento, 38.459 enunciados y 64,77 horas en validacion, y 38.599 enunciados en test interno. El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB durante 5.020 actualizaciones del optimizador (una epoca nominal, semilla 42), con micro-batches de 8 y acumulacion de gradientes hasta un batch efectivo de 64 enunciados. Se uso AdamW fusionado con learning rate 0,0001, 350 pasos de warmup, decaimiento lineal, weight decay 0,01 y norma maxima de gradiente 1,0. La seleccion se hizo por menor perdida CTC de validacion (4,57254), con CER 4,92 % y WER 17,33 % sobre las 38.459 utterances de validacion.

## Capacidades

- Reconocimiento automatico del habla en coreano con decodificacion CTC.
- Transcripcion de habla disartrica, con mejoras especificas frente al modelo base.
- Transcripcion de habla tipica en coreano con rendimiento aceptable.
- Procesamiento de audio mono a 16 kHz, con segmentos de hasta 29,5 segundos.
- Inferencia por lotes (`batch_size` configurable) mediante el pipeline de fairseq2.
- Tokenizer SentencePiece nativo incluido en el repositorio.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de habla disartrica en aplicaciones de accesibilidad: el modelo esta ajustado sobre AI-Hub 013 y reduce el CER a 2,11 % en ese dominio, lo que lo hace adecuado para interfaces de voz para personas con trastornos del habla.
- Subtitulado de clases y ponencias en coreano: con segmentos de hasta 29,5 segundos y un CER de 5,7 % en habla tipica, puede emplearse para generar subtitulos automaticos de material docente.
- Sistemas de dictado medico o asistencial en coreano: la combinacion de habla tipica y disartrica permite cubrir pacientes con y sin alteraciones del habla en un mismo pipeline.
- Investigacion en ASR de habla atipica: sirve como checkpoint de referencia para comparar tecnicas de adaptacion LoRA y fusion de pesos en coreano.
- Preprocesado de corpus de audio coreano: transcripcion por lotes de grabaciones para construir datasets etiquetados o indices de busqueda sobre audio.
- Prototipos de asistentes de voz en coreano: integrable en un servicio de inferencia con fairseq2 para transcripcion de consultas cortas.
- Evaluacion de robustez en dominios externos: el rendimiento sobre AI-Hub 71627 (CER 16,49 %, WER 42,53 %) permite medir la degradacion fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

Los resultados proceden del benchmark del LoRA de origen declarado por el autor; el benchmark completo no se volvio a ejecutar sobre los pesos fusionados. Las cifras no estan verificadas de forma independiente.

| Conjunto de evaluacion | CER (%) | WER (%) |
|---|---:|---:|
| Test combinado disartria + habla tipica (AI-Hub 013 + 109) | 4,30 | 15,69 |
| Test de habla disartrica (AI-Hub 013) | 2,11 | 7,24 |
| Test de habla tipica (AI-Hub 109) | 5,70 | 20,96 |
| Test externo de habla de conferencias (AI-Hub 71627) | 16,49 | 42,53 |

En validacion durante el entrenamiento se obtuvo CER 4,92 % y WER 17,33 % sobre 38.459 utterances, con perdida CTC de validacion 4,57254.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 4 GB solo para pesos (975,7 M de parametros), mas memoria para activaciones y audio; se recomienda al menos 8 GB para lotes pequenos.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en entrenamiento), H100 o cualquier GPU con suficiente VRAM para FP32; el runtime incluido en el repositorio apunta a CPU por defecto.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia en FP32 o con conversion a FP16/BF16.
- Opciones de despliegue: fairseq2 con el loader `load_omniasr` incluido y el runtime `omnilingual-asr`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniASR CTC 1B v2 Korean Dysarthria (este modelo) | 975,7 M | segmentos hasta 29,5 s | coreano | Apache 2.0 | Hugging Face, fairseq2 |
| OmniASR CTC 1B v2 (base de Meta) | ~1 B | no disponible | multilingue | no disponible | pesos nativos de Meta |
| Modelos ASR coreanos generalistas (p. ej. Whisper) | variable | ventana de 30 s | multilingue | variable | Hugging Face, multiples runtimes |

La comparacion con alternativas generalistas no puede cuantificarse con los datos disponibles: no se han publicado resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta coreano; no se ha validado para otros idiomas.
- Los benchmarks declarados provienen del LoRA de origen y no se han vuelto a ejecutar sobre los pesos fusionados; no estan verificados de forma independiente.
- El rendimiento cae de forma notable fuera del dominio: CER 16,49 % y WER 42,53 % en habla de conferencias externa (AI-Hub 71627).
- El audio debe ser mono a 16 kHz; segmentos superiores a 29,5 segundos quedan fuera del rango de entrenamiento.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, solapamiento de hablantes o acentos no representados en el corpus.
- No se documentan sesgos especificos, pero el corpus se limita a AI-Hub 013 y 109, lo que puede introducir sesgos de dominio y de hablantes.
- El despliegue requiere fairseq2 y el runtime `omnilingual-asr`; no hay soporte documentado para ecosistemas estandar como Transformers, vLLM o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los corpus AI-Hub utilizados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria
- LoRA de origen (combine): https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora
- Modelo base OmniASR CTC 1B v2 (Meta): https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Repositorio fairseq2: https://github.com/facebookresearch/fairseq2
- Proyecto omnilingual-asr: https://github.com/facebookresearch/omnilingual-asr
