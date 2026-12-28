# touati-kamel/whisper-algerian-darja-medium

## Resumen
`touati-kamel/whisper-algerian-darja-medium` es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-medium` y adaptado al arabe argelino (darja / الدارجة الجزائرية) mediante adaptadores LoRA entrenados con cuantizacion de 4 bits (QLoRA). Lo publica el usuario `touati-kamel` en Hugging Face bajo licencia MIT, con la libreria PEFT y el pipeline `automatic-speech-recognition`.

El modelo parte de la arquitectura Whisper medium (encoder-decoder transformer de 24 capas, 769 M de parametros base y 833 M totales segun la model card) y anade 69,21 M de parametros entrenables en forma de adaptadores LoRA, lo que representa el 8,31 % del total. El entrenamiento se organiza en un curriculum secuencial de tres fases sobre el conjunto OddAdmix Algerian speech collection: podcast conversacional Kahwa, historias Loubna y narraciones culturales Rawi, ademas de otros conjuntos como UBC-NLP/Casablanca y oddadmix/yodas-v3-ar-labeled-split.

Su relevancia radica en cubrir un nicho poco servido: el reconocimiento de voz en darja argelina, un dialecto con escasa representacion en los modelos ASR multilingues genericos. El autor declara WER del 0,34 %, 0,68 % y 0,95 % en los tres subconjuntos de evaluacion, cifras que deben tomarse con cautela porque no estan verificadas (`verified: false`) y no se aclara si se miden en porcentaje o en fraccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (encoder-decoder transformer, 24 capas) con adaptadores LoRA/QLoRA (PEFT) |
| Parametros totales | 833 M en el modelo base; 69,21 M entrenables en los adaptadores LoRA (8,31 %) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper medium, 30 s, segun la arquitectura base) |
| Tipos de cuantizacion | Base cuantizada en 4 bits NF4 para el entrenamiento QLoRA; no se detallan formatos de cuantizacion de inferencia |
| Idiomas soportados | Arabe, concretamente arabe argelino (darja); etiqueta `language: ar` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); tamano del repositorio 88,1 GB |

## Arquitectura y entrenamiento
El modelo se construye sobre `openai/whisper-medium`, un transformer encoder-decoder con 24 capas y 769 M de parametros base (833 M totales). En lugar de un ajuste completo, se emplean adaptadores LoRA sobre la base cuantizada en 4 bits NF4 (QLoRA), con 69,21 M de parametros entrenables, lo que permite almacenar los adaptadores de forma compacta y conservar las representaciones acusticas generales de Whisper.

El entrenamiento sigue un curriculum secuencial de tres fases con un total de 31.661 pasos de optimizacion acumulados y programacion de learning rate con cosine annealing. La fase 1 cubre Kahnwa Podcast (2 epocas, 9.886 pasos, LR 1e-4); la fase 2, Loubna Stories (2 epocas, 20.650 pasos, LR 5e-5); y la fase 3, Rawi Storytelling (1 epoca, 1.125 pasos, LR 2e-5). El autor menciona streaming sin disco desde el CDN de Hugging Face y preservacion automatica del mejor adaptador por fase. Los datos proceden de los conjuntos `oddadmix/arabic-audio-collection-algerian-kahwa-postcast`, `oddadmix/arabic-audio-collection-algerian-loubna-stories`, `oddadmix/arabic-audio-collection-algerian-rawi`, `UBC-NLP/Casablanca` y `oddadmix/yodas-v3-ar-labeled-split`. No se documenta el numero total de horas de audio ni si hubo etapas de RLHF o DPO.

## Capacidades
- Transcripcion de voz a texto en arabe argelino (darja) para audio conversacional, narrativo y cultural.
- Reconocimiento de vocabulario y morfologia dialectal argelina, habla coloquial rapida y expresiones con mezcla de codigos (arabe-frances), segun la model card.
- Modelado contextual acustico y linguistico de 24 capas (hereda la arquitectura Whisper medium).
- Inferencia mediante adaptadores PEFT sobre la base cuantizada, con carga ligera de adaptadores.
- Soporte multilingue: limitado al arabe (etiqueta `ar`), con especializacion en darja argelina; no se declaran otros idiomas.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes, vision ni audio generativo.

## Casos de uso
- Transcripcion de podcasts argelinos: el modelo se especializo en el subconjunto Kahwa Podcast, por lo que es adecuado para convertir episodios conversacionales en texto con un WER declarado del 0,68 %.
- Subtitulado de narraciones y contenido cultural: el ajuste sobre Loubna Stories y Rawi facilita generar subtitulos para videos narrativos o cuentos en darja.
- Archivo y busqueda de contenido audiovisual en darja: permite indexar y hacer buscable material historico o cultural en dialecto argelino.
- Atencion al cliente en dialecto local: transcripcion de llamadas o mensajes de voz de usuarios argelinos para su posterior analisis o derivacion a agentes.
- Investigacion linguistica sobre darja: generacion de transcripciones etiquetadas para estudios de morfologia, lexico o variacion dialectal.
- Sistemas de accesibilidad: conversion de audio a texto en aplicaciones para personas con dificultades auditivas en contextos de habla argelina.
- Integracion en pipelines de datos ASR: al ser adaptadores PEFT, pueden cargarse sobre una base cuantizada en entornos con recursos limitados, aunque el tamano del repositorio (88,1 GB) exige considerar el almacenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Dataset de evaluacion | Metrica | Valor declarado |
|---|---|---|
| OddAdmix Algerian Loubna Stories | WER | 0,34 % |
| OddAdmix Algerian Kahwa Podcast | WER | 0,68 % |
| OddAdmix Algerian Rawi Stories | WER | 0,95 % |

Comparativa declarada Whisper Small frente a Whisper Medium en la model card:

| Benchmark | Whisper Small (244 M) WER | Whisper Medium (769 M) WER | Mejora relativa |
|---|---|---|---|
| OddAdmix Kahwa Podcast | 34,85 % | 0,68 % | +98,0 % |
| OddAdmix Loubna Stories | 14,87 % | 0,34 % | +97,7 % |
| OddAdmix Rawi Stories | 27,54 % | 0,95 % | +96,5 % |

Nota: las cifras de WER se presentan como porcentajes en la model card, pero el model-index las registra con valores decimales (0,34, 0,68, 0,95), lo que sugiere una posible confusion entre fraccion y porcentaje. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia, Whisper medium en precision fp16 requiere aproximadamente 2-3 GB de VRAM; con base cuantizada en 4 bits NF4 el consumo base es inferior, aunque los adaptadores y la activacion pueden anadirse. El autor no publica cifras medidas.
- GPU recomendadas: no disponible. Por el tamano de la base (833 M) cabria esperar ejecucion en GPU consumer recientes, pero no hay datos confirmados en la informacion.
- Cabe en GPU consumer: no confirmado; el modelo base Whisper medium suele caber en GPUs consumer modernas (por ejemplo, RTX 30/40 series) en fp16, pero no se proporcionan mediciones para esta variante.
- Opciones de despliegue: Hugging Face `transformers` con `peft` (libreria declarada), pipeline `automatic-speech-recognition`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 88,1 GB, lo que condiciona el despliegue en disco o en cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `touati-kamel/whisper-algerian-darja-medium` | 833 M base + 69,21 M LoRA | Ventana Whisper (30 s, no detallado) | WER 0,34-0,95 % en subconjuntos OddAdmix (no verificado) | MIT | Hugging Face |
| `openai/whisper-medium` | 769 M / 833 M | Ventana Whisper 30 s | No disponible en la informacion | MIT (modelo base) | Hugging Face |
| Whisper Small (referencia citada) | 244 M | Ventana Whisper 30 s | WER 14,87-34,85 % en subconjuntos OddAdmix segun la model card | MIT | Hugging Face |

No se dispone en la informacion de otros modelos ASR especializados en darja argelina para una comparacion mas amplia.

## Limitaciones y advertencias
- Las metricas de WER declaradas no estan verificadas (`verified: false`) y la model card mezcla porcentaje y fraccion (0,34 frente a 0,34 %), por lo que los valores deben validarse de forma independiente.
- La especializacion es muy estrecha: solo arabe argelino (darja) y dominios concretos (podcast, historias, narraciones); el rendimiento fuera de esos dominios o en otros dialectos arabes no esta documentado.
- No se documenta el numero de horas de entrenamiento ni la composicion detallada del dataset, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinacion en ASR con audio ruidoso, con acentos no vistos, musica o habla solapada; no se han publicado pruebas al respecto.
- La licencia MIT permite uso comercial, pero las condiciones de los datasets de entrenamiento y de la base Whisper deben verificarse antes de un despliegue productivo.
- El repositorio ocupa 88,1 GB, lo que puede complicar la descarga, el cache y el despliegue en entornos limitados.
- No se documentan formatos de cuantizacion de inferencia (GGUF, ONNX, etc.) ni soporte en motores de despliegue distintos de `transformers` + `peft`.
- El registro del model-index indica `verified: false` en todas las metricas y no hay informes de evaluacion en conjuntos externos independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/touati-kamel/whisper-algerian-darja-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de Whisper: https://github.com/openai/whisper
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Dataset Kahwa Podcast: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset Loubna Stories: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset Rawi: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
- Dataset Casablanca: https://huggingface.co/datasets/UBC-NLP/Casablanca
- Dataset yodas-v3-ar-labeled-split: https://huggingface.co/datasets/oddadmix/yodas-v3-ar-labeled-split
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/k_touati-estin/whisper-algerian-darja/runs/bypsqt51
- Arquitectura Whisper (imagen de la documentacion de Transformers): https://raw.githubusercontent.com/huggingface/transformers/main/docs/source/en/imgs/whisper_architecture.png
- Licencia MIT: https://opensource.org/licenses/MIT
