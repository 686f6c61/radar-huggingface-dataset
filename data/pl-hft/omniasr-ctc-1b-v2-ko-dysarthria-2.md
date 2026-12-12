# PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria

## Resumen

omniASR-CTC-1B-v2-ko-dysarthria es un modelo de reconocimiento automático del habla (ASR) en coreano, publicado por el usuario PL-HFT, especializado en habla con disartria (trastorno motor del habla) y que mantiene además un buen rendimiento en habla típica. Se construye fusionando un adaptador LoRA sobre el checkpoint base de Meta `omniASR_CTC_1B_v2`, un modelo de la familia Omnilingual ASR con arquitectura `wav2vec2_asr` y decodificador CTC, de 975.675.056 parámetros.

El problema que resuelve es un compromiso de dominio habitual: ajustar el modelo base solo con habla disártrica degrada el reconocimiento de habla típica (el CER sube de 11,75 % a 13,31 % con fine-tuning completo y a 12,35 % con LoRA solo de disartria). El autor aplica un fine-tuning LoRA conjunto de una época sobre un corpus combinado, logrando reducir el CER en ambos dominios a la vez (disartria de 11,78 % a 2,11 %; típica de 11,75 % a 5,70 %).

El resultado se distribuye como checkpoint fusionado en `float32` (807 tensores, 3,9 GB), de modo que no requiere descargar los pesos base ni envolver un adaptador PEFT en tiempo de ejecución. La licencia es Apache 2.0 y el único idioma soportado es el coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2_asr con decodificador CTC (fairseq2) |
| Parámetros totales | 975.675.056 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (16 kHz mono) |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 807 tensores, 3.902.793.128 bytes) + tokenizador `omniASR_tokenizer_written_v2.model` |

## Arquitectura y entrenamiento

El modelo parte de `omniASR_CTC_1B_v2` de Meta, un sistema ASR de la familia Omnilingual ASR con backbone `wav2vec2_asr` y cabeza CTC. Sobre él se aplicó un adaptador LoRA con rango `r=64` y `lora_alpha=128`, que modifica 288 proyecciones del codificador (`q_proj`, `k_proj`, `v_proj`, `output_proj`, `inner_proj`); la cabeza CTC y los 519 tensores restantes permanecen sin cambios. El adaptador se fusionó posteriormente en los pesos base en `float32` mediante `base_model_relation: merge`.

El entrenamiento se realizó durante una época sobre el corpus combinado `combine`, que une dos conjuntos públicos coreanos de AI-Hub (proyecto Open AI Dataset Project, financiado por MSIT y apoyado por NIA): el conjunto de habla disártrica (AI-Hub 013, 161.911 segmentos, 283,86 horas, 40,66 % de los segmentos y 44,20 % de la duración) y un conjunto de habla típica. El audio y las transcripciones no se redistribuyen en el repositorio. El contrato de audio exige 16 kHz mono y segmentos de duración menor o igual a 29,5 s.

## Capacidades

- Transcripción de voz a texto en coreano mediante decodificación CTC.
- Reconocimiento robusto de habla disártrica, con CER del 2,11 % en el conjunto de test de disartria.
- Mantenimiento del rendimiento en habla típica coreana tras el ajuste conjunto (CER del 5,70 %).
- Procesamiento por lotes (`batch_size` configurable) a través del pipeline de fairseq2.
- Inferencia en CPU o GPU según la instalación de PyTorch y fairseq2.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de habla con disartria: el modelo está optimizado específicamente para este dominio, con un CER del 2,11 % en el test de AI-Hub 013, lo que lo hace adecuado para generar transcripciones de pacientes con trastornos motores del habla.
- Accesibilidad y comunicación asistida: integración en herramientas de dictado para personas con disartria, donde los ASR genéricos fallan con frecuencia; el modelo mantiene además un CER bajo en habla típica (5,70 %), de modo que un mismo sistema sirve para usuarios con y sin trastorno.
- Documentación clínica: transcripción de sesiones de logopedia o evaluación fonoaudiológica en coreano, procesando segmentos de hasta 29,5 s por lote.
- Transcripción de material educativo y conferencias: aunque el modelo está orientado a disartria, su rendimiento en habla típica permite transcribir clases o ponencias en coreano, con la cautela de que en el test externo de conferencias el CER sube al 16,49 %.
- Investigación en ASR: el checkpoint fusionado sirve como línea base reproducible para estudiar el compromiso entre dominios (disartria frente a habla típica) sin necesidad de gestionar adaptadores PEFT.
- Procesamiento por lotes en servidores: al publicarse como checkpoint único en safetensors y con pipeline de fairseq2, puede desplegarse en pipelines de transcripción masiva en CPU o GPU sin dependencias de PEFT.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Conjunto de test | Métrica | Valor | N |
|---|---|---|---|
| Combinado disartria + típico (AI-Hub 013 + 109) | CER (%) | 4,30 | 38.599 |
| Combinado disartria + típico (AI-Hub 013 + 109) | WER (%) | 15,69 | 38.599 |
| Disartria (AI-Hub 013) | CER (%) | 2,11 | 15.495 |
| Disartria (AI-Hub 013) | WER (%) | 7,24 | 15.495 |
| Típico (AI-Hub 109) | CER (%) | 5,70 | 23.104 |
| Típico (AI-Hub 109) | WER (%) | 20,96 | 23.104 |
| Externo de conferencias (AI-Hub 71627) | CER (%) | 16,49 | 10.000 |
| Externo de conferencias (AI-Hub 71627) | WER (%) | 42,53 | 10.000 |

El autor reporta además las cifras del modelo base y de las variantes de ajuste: CER de 11,75 % en habla típica con el checkpoint base, 13,31 % con fine-tuning completo solo de disartria y 12,35 % con LoRA solo de disartria; el ajuste conjunto reduce el CER de disartria de 11,78 % a 2,11 % y el de habla típica de 11,75 % a 5,70 %.

## Requisitos de hardware

- VRAM estimada: el checkpoint en float32 ocupa 3,9 GB, por lo que la inferencia requiere al menos unos 4-5 GB de memoria (GPU) o RAM equivalente en CPU, más el margen del runtime.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100 o H100 no son necesarias para un modelo de 975 M de parámetros.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: fairseq2 con el script `load_omniasr.py` incluido en el repositorio; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER disartria (AI-Hub 013) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-1B-v2-ko-dysarthria (este) | 975.675.056 | segmentos de hasta 29,5 s | 2,11 % | Apache 2.0 | Hugging Face (fairseq2) |
| omniASR_CTC_1B_v2 (base, Meta) | 975.675.056 | segmentos de hasta 29,5 s | 11,78 % (según el autor) | no disponible | checkpoint de Meta |
| omniASR-CTC-1B-v2-ko-dysarthria-LoRA | 975.675.056 + adaptador | segmentos de hasta 29,5 s | no disponible | Apache 2.0 | Hugging Face (PEFT) |

No se dispone de datos de otros modelos ASR coreanos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no se ha entrenado ni evaluado para otros idiomas.
- El rendimiento cae notablemente en dominios distintos del entrenamiento: CER del 16,49 % y WER del 42,53 % en el test externo de conferencias (AI-Hub 71627).
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El audio debe cumplir el contrato de 16 kHz mono y segmentos de hasta 29,5 s; no se documenta el comportamiento con entradas más largas.
- No se documentan sesgos específicos del modelo; al entrenarse con datos públicos coreanos, puede heredar sesgos de esos corpus.
- Riesgo de alucinación en transcripciones: como todo modelo CTC, puede producir salidas plausibles pero incorrectas en audio ruidoso o fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (AI-Hub) no se redistribuyen y pueden tener sus propias condiciones de uso.
- El repositorio tiene pocas descargas (32) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria
- Adaptador LoRA: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Colección Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Checkpoint base de Meta OmniASR CTC 1B v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Dataset de disartria AI-Hub 013: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- Portal AI-Hub: https://www.aihub.or.kr
