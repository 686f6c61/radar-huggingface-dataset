# SaarAI/Amharic-ASR-v1

## Resumen

Amharic-ASR-v1 es un modelo de reconocimiento automatico del habla (ASR) especializado en amharico, desarrollado por SaarAI. Se construye mediante fine-tuning del modelo badrex/Ethio-ASR-amharic, que a su vez deriva de facebook/w2v-bert-2.0, sobre un corpus combinado de datos amharicos que incluye WaxalNLP, Common Voice, BDU-ASR y varios conjuntos dialectales (Gonder, Wello, Gojjam y Shewa). El modelo aborda la escasez de sistemas ASR de calidad para lenguas etiopicas de bajos recursos, un problema especialmente relevante en el ambito de las telecomunicaciones y los servicios publicos en Etiopia.

Tecnicamente se trata de un modelo wav2vec2-bert de aproximadamente 606 millones de parametros, entrenado con un objetivo CTC y disenado para integrarse con un decodificador de lenguaje KenLM a traves de pyctcdecode. El modelo esta orientado exclusivamente al amharico (codigo de idioma `am`) y se distribuye bajo licencia CC-BY-4.0, con acceso restringido que requiere aceptar las condiciones en Hugging Face.

Su relevancia actual radica en la combinacion de un backbone preentrenado multilingue de ultima generacion con datos dialectales especificos del amharico y un decodificador de lenguaje, lo que permite obtener transcripciones mas precisas en un idioma con ortografia etiopica compleja y variacion dialectal significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (transformer convolucional + attention, objetivo CTC) |
| Parametros totales | 606.098.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana dependiente del muestreo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | amharico (`am`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Modelo base | badrex/Ethio-ASR-amharic, facebook/w2v-bert-2.0 |
| Tamano del repositorio | 3.1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | automatic-speech-recognition |
| Decodificador | CTC + KenLM via pyctcdecode |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura wav2vec2-bert, que combina un extractor de caracteristicas convolucional con un codificador transformer y se entrena con un objetivo de clasificacion temporal conexionista (CTC) para alineacion secuencia-a-secuencia sin necesidad de alineamientos forzados. El backbone original es facebook/w2v-bert-2.0, un modelo preentrenado multilingue sobre habla de gran escala, que fue adaptado primero al amharico en badrex/Ethio-ASR-amharic y posteriormente refinado por SaarAI.

El entrenamiento combina multiples fuentes de datos: el corpus SaarAI/waxal-amharic-combined, google/WaxalNLP, chappM/amharic-bdu-asr, Ibtihal02/amharic-commonvoice-asr y cuatro conjuntos dialectales de leyu-amharic (Gonder, Wello, Gojjam y Shewa). Tambien se referencian HuggingFaceFW/fineweb-2 y wikimedia/wikipedia, presumiblemente para la construccion del modelo de lenguaje KenLM utilizado en la decodificacion. La innovacion principal es la integracion de un decodificador KenLM con pyctcdecode, que corrige errores ortograficos del amharico (escritura etiopica) y mejora la coherencia de las transcripciones frente a una decodificacion CTC pura.

## Capacidades

- Reconocimiento automatico del habla en amharico con salida en escritura etiopica.
- Transcripcion de audio con soporte de decodificacion CTC y decodificacion con modelo de lenguaje KenLM.
- Manejo de variacion dialectal (Gonder, Wello, Gojjam, Shewa) gracias a los datos de entrenamiento.
- Integracion con la libreria transformers y el pipeline `automatic-speech-recognition`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingue limitada al amharico; no se documentan otros idiomas.
- No dispone de modo thinking, vision ni audio-vision.

## Casos de uso

- Transcripcion de llamadas en centros de atencion al cliente de operadores de telecomunicaciones en Etiopia: el modelo convierte audio de conversaciones en texto amharico para analitica, control de calidad y busqueda posterior, aprovechando el ajuste dialectal sobre datos de multiples regiones.
- Subtitulado automatico de contenido audiovisual en amharico: permite generar subtitulos para videos, noticias y material educativo, con la decodificacion KenLM reduciendo errores ortograficos en la escritura etiopica.
- Digitalizacion de archivos de audio historicos o institucionales: transcripcion de grabaciones de radio, entrevistas o sesiones parlamentarias en amharico para su indexacion y consulta.
- Asistentes de voz para servicios publicos: integracion del modelo como modulo ASR en sistemas de atencion ciudadana por voz (salud, tramites administrativos) en amharico.
- Investigacion linguistica y dialectologia: analisis comparativo de transcripciones entre dialectos (Gonder, Wello, Gojjam, Shewa) para estudiar variacion fonetica y lexica.
- Generacion de datos etiquetados para entrenamiento: uso del modelo para pre-anotar grandes volumenes de audio amharico que luego se revisan manualmente, acelerando la creacion de nuevos corpus.
- Accesibilidad: conversion de voz a texto en amharico para personas con discapacidad auditiva en entornos educativos o institucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones; en fp16 alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4). Para procesamiento por lotes de alto rendimiento, A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: transformers (pipeline de ASR), integracion con pyctcdecode para decodificacion KenLM, endpoints de Hugging Face. No se documenta soporte explicito para vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| SaarAI/Amharic-ASR-v1 | 606 M | no disponible | am | cc-by-4.0 | gated |
| badrex/Ethio-ASR-amharic | no disponible | no disponible | am | no disponible | no disponible |
| facebook/w2v-bert-2.0 | no disponible | no disponible | multilingue | no disponible | publico |
| whisper-large-v3 | 1.550 M | 30 s | multilingue (incluye am) | no disponible | publico |

El modelo se posiciona como una especializacion del backbone w2v-bert-2.0 para amharico, frente a alternativas multilingues como Whisper, que cubren amharico pero con menor ajuste dialectal especifico. No se dispone de datos comparativos de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo reconoce amharico; no es util para otras lenguas etiopicas como tigrinya u oromo.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no representados o vocabulario tecnico fuera del dominio de entrenamiento.
- Sesgos potenciales derivados de la composicion del corpus: sobrerrepresentacion de ciertos dialectos o registros (noticias, lectura) frente a habla espontanea.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de despliegues.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones de los datasets de origen (algunos pueden tener restricciones adicionales).
- Dependencia de KenLM y pyctcdecode para obtener la mejor calidad; la decodificacion CTC pura puede degradar la ortografia.
- No se documentan limites de longitud de audio ni de contexto; el rendimiento en audios muy largos no esta especificado.
- Fecha de creacion y actualizacion futuras (2026) respecto a la informacion disponible; verificar vigencia del modelo y de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/SaarAI/Amharic-ASR-v1
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-amharic
- Backbone original: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset combinado: https://huggingface.co/datasets/SaarAI/waxal-amharic-combined
- WaxalNLP: https://huggingface.co/datasets/google/WaxalNLP
- BDU-ASR: https://huggingface.co/datasets/chappM/amharic-bdu-asr
- Common Voice amharico: https://huggingface.co/datasets/Ibtihal02/amharic-commonvoice-asr
- Dialecto Gonder: https://huggingface.co/datasets/leyu-amharic/leyu-amharic-gonder-dialect
- Dialecto Wello: https://huggingface.co/datasets/leyu-amharic/leyu-amharic-wello-dialect
- Dialecto Gojjam: https://huggingface.co/datasets/leyu-amharic/leyu-amharic-gojjam-dialect
- Dialecto Shewa: https://huggingface.co/datasets/leyu-amharic/leyu-amharic-shewa-dialect
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper referenciado (arXiv 2610.26448): https://arxiv.org/abs/2610.26448
- Paper referenciado (arXiv 2603.23654): https://arxiv.org/abs/2603.23654
