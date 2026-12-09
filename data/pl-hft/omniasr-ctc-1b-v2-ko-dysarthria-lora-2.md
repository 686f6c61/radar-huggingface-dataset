# PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA

## Resumen

omniASR-CTC-1B-v2-ko-dysarthria-LoRA es un adaptador LoRA para reconocimiento automatico del habla (ASR) en coreano, publicado por el usuario PL-HFT sobre el modelo base Meta Omnilingual ASR `omniASR_CTC_1B_v2`. El adaptador esta especializado en habla disartrica (trastornos del habla de origen neurologico) combinada con habla tipica, un escenario donde los sistemas ASR genericos suelen degradarse notablemente. El repositorio contiene unicamente los pesos LoRA (0,3 GB) y el tokenizer nativo v2, no el modelo completo.

Tecnicamente se trata de un adaptador de rango 64 y alpha 128 con dropout 0,05, aplicado sobre 288 proyecciones del encoder (q_proj, k_proj, v_proj, output_proj e inner_proj). Entrena 70.778.880 parametros sobre un total de 1.046.453.936 (6,7637%), manteniendo congelados tanto el encoder base como la cabeza CTC. La relevancia actual radica en que aborda un nicho poco cubierto —ASR para habla patologica en coreano— con metricas declaradas muy competitivas en el conjunto de evaluacion de disartria.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque requiere descargar el checkpoint base oficial de Meta (formato fairseq2) para funcionar. La arquitectura subyacente es un encoder transformer con cabeza de salida CTC, entrenado sobre 321.135 enunciados (514,37 horas) de los corpus AI-Hub 013 (disartria) y AI-Hub 109 (habla tipica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer fairseq2 con cabeza CTC (modelo base Omnilingual ASR); adaptador LoRA sobre proyecciones del encoder |
| Parametros totales | 1.046.453.936 (modelo base); 70.778.880 entrenables en el adaptador (6,7637%) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 29,5 s a 16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el modelo base se usa en float32 segun el loader) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), tokenizer SentencePiece nativo; el base se obtiene como checkpoint .pt de fairseq2 |

## Arquitectura y entrenamiento

El modelo base `omniASR_CTC_1B_v2` es un encoder transformer de Meta (familia Omnilingual ASR) con cabeza de decodificacion CTC. El adaptador LoRA de rango 64 y alpha 128 se inserta en 288 proyecciones del encoder, correspondientes a `q_proj`, `k_proj`, `v_proj`, `output_proj` e `inner_proj`, sin sesgos entrenables. El fichero safetensors preserva los 576 tensores nativos del adaptador bit a bit bajo nombres PEFT, y el loader mantiene el calculo LoRA en float32 antes de sumar la actualizacion a la proyeccion base.

El entrenamiento se realizo sobre un corpus combinado de habla disartrica (AI-Hub 013) y habla tipica (AI-Hub 109): 321.135 enunciados y 514,37 horas en entrenamiento, 38.459 enunciados y 64,77 horas en validacion, mas 38.599 enunciados en test interno. Se ejecuto una epoca nominal con 5.020 actualizaciones del optimizador en una NVIDIA A100-SXM4-80GB, con AdamW fusionado, learning rate 0,0001, 350 pasos de warmup, decaimiento lineal, weight decay 0,01 y norma de gradiente maxima 1,0. El batch efectivo fue de 64 enunciados (micro-batch 8 con acumulacion de 8). La seleccion del checkpoint se hizo por menor perdida CTC de validacion (4,57254), con semilla 42.

## Capacidades

- Transcripcion de voz a texto en coreano, con especial enfasis en habla disartrica y habla tipica.
- Decodificacion CTC nativa mediante el decodificador incluido en la pipeline de `omnilingual-asr`.
- Procesamiento de audio a 16 kHz mono en segmentos de hasta 29,5 segundos.
- Uso como adaptador PEFT con opcion `FEATURE_EXTRACTION` para extraccion de caracteristicas del encoder.
- Compatibilidad con el ecosistema Hugging Face mediante `PeftModel.from_pretrained` y el loader empaquetado.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- Capacidad multilingue limitada al coreano; no se declaran otros idiomas.

## Casos de uso

- Subtitulado y transcripcion de audios de pacientes con disartria: el adaptador reduce el CER al 2,11% en el conjunto de evaluacion de disartria (AI-Hub 013), lo que lo hace util para historiales clinicos dictados o consultas grabadas.
- Accesibilidad en interfaces de voz: integracion en asistentes o sistemas de control por voz para personas con trastornos del habla, aprovechando el entrenamiento especifico sobre habla patologica.
- Transcripcion de reuniones y clases en coreano: con un CER del 5,7% en habla tipica (AI-Hub 109), es adecuado para generar actas o apuntes automaticos en entornos con audio limpio.
- Investigacion en ASR clinico: sirve como punto de partida (fine-tuning adicional) para estudiar la adaptacion LoRA a dominios patologicos con pocos recursos.
- Preprocesado de corpus de voz: extraccion de transcripciones a gran escala en pipelines de datos coreanos, dado su bajo coste de adaptador (0,3 GB) frente al modelo completo.
- Prototipado rapido en entornos con una sola GPU: el adaptador se puede cargar sobre el base en CPU o GPU consumer, facilitando experimentos de evaluacion sin infraestructura pesada.
- Sistemas de dictado medico o de rehabilitacion del habla: combinado con el habla tipica del mismo adaptador, cubre tanto pacientes como terapeutas en la misma sesion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | CER (%) | WER (%) |
|---|---:|---:|
| Coreano combinado disartria + habla tipica (AI-Hub 013 + 109) | 4,30 | 15,69 |
| Disartria coreana (AI-Hub 013) | 2,11 | 7,24 |
| Habla tipica coreana (AI-Hub 109) | 5,70 | 20,96 |
| Discurso externo coreano (AI-Hub 71627) | 16,49 | 42,53 |

En validacion durante el entrenamiento se registro CER 4,92% y WER 17,33% sobre 38.459 enunciados. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene ~1.046 M de parametros y el adaptador anade ~70,8 M entrenables. El loader de referencia usa float32, lo que implica un consumo de memoria considerable (del orden de varios GB solo en pesos).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A100-SXM4-80GB; para inferencia se puede usar cualquier GPU con suficiente VRAM para el modelo base en float32, o CPU (el repositorio incluye requirements para runtime CPU).
- GPU consumer: no se confirma compatibilidad; el modelo base de 1B en float32 puede exceder la VRAM de GPUs consumer de gama media, aunque una RTX 4090 (24 GB) podria albergarlo. No hay datos oficiales.
- Despliegue: fairseq2 + `omnilingual-asr` con el loader empaquetado (`load_omniasr.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores o modelos ASR coreanos comparables con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Especializado exclusivamente en coreano; no cubre otros idiomas.
- Entrenado sobre corpus AI-Hub, por lo que puede heredar sesgos de dominio, hablantes y condiciones de grabacion de esos datasets.
- Riesgo de alucinacion o sustituciones en audio con ruido, solapamiento de hablantes o acentos no representados; el CER del 16,49% en discurso externo (AI-Hub 71627) sugiere degradacion fuera del dominio.
- Segmentos de audio limitados a 29,5 segundos; audios mas largos requieren troceado previo.
- Requiere descargar el checkpoint base oficial de Meta (no incluido en el repositorio) y usar el loader especifico; no es un modelo autonomo.
- Metricas no verificadas (`verified: false` en el model-index); conviene revalidarlas en el dominio de produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base de Meta, que puede tener condiciones adicionales.
- El adaptador solo modifica proyecciones del encoder; la cabeza CTC permanece congelada, lo que limita la adaptacion del vocabulario de salida.

## Enlaces

- Hugging Face: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Model card en coreano: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA/blob/main/README.ko.md
- Checkpoint base oficial v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Configuracion de entrenamiento: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA/blob/main/metadata/training_config.yaml
- Manifiesto de exportacion: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA/blob/main/metadata/export_manifest.json
- Metricas de evaluacion: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA/blob/main/metadata/evaluation_metrics.json
