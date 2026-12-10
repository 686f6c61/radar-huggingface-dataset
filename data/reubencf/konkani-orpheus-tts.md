# Reubencf/konkani-orpheus-tts

## Resumen

Konkani Orpheus TTS es un adaptador LoRA de rango 64 entrenado sobre el modelo base unsloth/orpheus-3b-0.1-ft para sintetizar voz en konkani goano escrito en alfabeto romano (Romi). Lo desarrolla el usuario Reubencf y resuelve un problema concreto: la practica ausencia de sistemas de sintesis de voz para una lengua indoaria con unos pocos millones de hablantes y escasa representacion en corpus de audio publicos. El repositorio contiene unicamente los pesos del adaptador (0,4 GB en safetensors), no los pesos del modelo base, que deben cargarse por separado.

Tecnicamente es un fine-tuning con PEFT sobre una arquitectura TTS basada en un transformer de 3B parametros (familia Orpheus), entrenado durante una epoca sobre 18.300 clips de voz sintetica con transcripciones corregidas por maquina y 4.575 pasos de optimizador. El resultado es un sistema de voz unica, orientado a inferencia directa y no a clonacion de hablante.

Su relevancia es doble: por un lado cubre una lengua de bajos recursos con un pipeline reproducible y dataset publico; por otro, ilustra las limitaciones del enfoque, ya que el entrenamiento usa audio sintetico, no hubo seleccion de checkpoint por perdida de validacion y la calidad de expresividad y pronunciacion queda pendiente de revision por escucha humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TTS (familia Orpheus), adaptador LoRA de rango 64 sobre unsloth/orpheus-3b-0.1-ft |
| Parametros totales | 3B en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos PEFT en safetensors, la cuantizacion depende del runtime del modelo base |
| Idiomas soportados | konkani (codigo kok, variante goana en alfabeto romi); la model card declara gom y en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos del modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/orpheus-3b-0.1-ft, un checkpoint de la familia Orpheus orientado a text-to-speech con un backbone transformer de 3B parametros. El entrenamiento se realizo con Unsloth y PEFT, con rango LoRA 64, durante una epoca completa: 18.300 clips y 4.575 pasos de optimizador. Los ejemplos de validacion y test se mantuvieron fuera del entrenamiento.

Los datos provienen del dataset Reubencf/goan-konkani-fola-tts, fijado al commit 72e1c29c1f47040d5b192b5c97c75f646aa45f80. Se trata de voz sintetica de un unico hablante con transcripciones corregidas por maquina. El modelo conserva las etiquetas de eventos vocales presentes en el entrenamiento y requiere el token de condicionamiento interno `fola: ` antepuesto a la transcripcion etiquetada en Romi para la inferencia directa; las aplicaciones del autor lo insertan automaticamente. No se uso seleccion de checkpoint basada en perdida de validacion ni se documento RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en konkani goano escrito en alfabeto romi.
- Voz unica sintetica, sin soporte de clonacion ni de multiples hablantes.
- Conservacion de etiquetas de eventos vocales aprendidas durante el entrenamiento.
- Condicionamiento mediante el token interno `fola: `, obligatorio en inferencia directa.
- Integracion en aplicaciones mediante la demo publica de STT y TTS del autor.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Audiolibros y contenido editorial en konkani: el modelo permite narrar textos en Romi con una voz consistente, adecuado porque mantiene una unica identidad vocal a lo largo de pasajes largos.
- Accesibilidad para hablantes de konkani: conversion de textos administrativos o educativos a audio para personas con dificultades de lectura, aprovechando que el modelo acepta transcripciones en alfabeto romano sin transliteracion previa.
- Locucion para medios locales y podcasts: generacion de segmentos de voz para radios comunitarias goanas, con la salvedad de que la expresividad debe revisarse por escucha.
- Preservacion linguistica: produccion de material sonoro de apoyo para aprendizaje del konkani en escuelas y cursos, ya que el dataset y el adaptador son publicos y reproducibles.
- Prototipado de asistentes de voz regionales: integracion del adaptador en pipelines TTS junto con un STT, como en la demo del autor, para construir interfaces conversacionales en konkani.
- Investigacion en TTS de bajos recursos: punto de partida para experimentos con datos sinteticos, ajuste de rango LoRA o comparacion con otros adaptadores sobre Orpheus.
- Senalizacion y avisos automatizados: generacion de anuncios de voz para transporte o servicios publicos en zonas de habla konkani, con supervision humana de la pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de entrenamiento y ejemplos de generacion y transcripcion, pero no incluye cifras comparativas de calidad (MOS, WER, similitud de hablante) ni resultados frente a otros sistemas.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base de 3B parametros, por lo que la VRAM depende de este y de su cuantizacion.
- En FP16, un modelo de 3B necesita del orden de 6-7 GB solo para pesos, mas memoria para activaciones y cache; una GPU consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) es un minimo razonable.
- Para mayor comodidad y concurrencia, se recomienda A100, H100 o L40S; no hay datos publicados de latencia ni throughput para este adaptador.
- Despliegue: al ser un adaptador PEFT, debe servirse con el runtime compatible con Orpheus (por ejemplo, vLLM o TGI con soporte de adaptadores, o llama.cpp/Ollama si existe conversion GGUF del modelo base). No se documentan recetas de despliegue en la model card.
- No se dispone de estimaciones de latencia ni de tokens de audio por segundo para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Konkani Orpheus TTS (este) | 3B (base) + LoRA r64 | no disponible | konkani (romi) | no disponible | Hugging Face, adaptador PEFT |
| unsloth/orpheus-3b-0.1-ft (base) | 3B | no disponible | principalmente ingles | no disponible | Hugging Face |
| Otros TTS multilingues de gran escala (p. ej. XTTS, MMS) | variable | no disponible | decenas de idiomas, konkani no garantizado | variable segun modelo | Hugging Face / repositorios |

La comparacion cuantitativa no esta disponible: no hay benchmarks publicados para este adaptador ni datos de calidad frente a alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz sintetica de un unico hablante: la naturalidad y la variabilidad prosodica estan acotadas por esa fuente.
- Las transcripciones fueron corregidas por maquina, lo que puede introducir errores sistematicos de pronunciacion.
- No hubo seleccion de checkpoint por perdida de validacion, por lo que el checkpoint publicado no es necesariamente el optimo.
- La expresividad y la pronunciacion requieren revision por escucha humana antes de cualquier uso en produccion.
- El token de condicionamiento `fola: ` debe mantenerse en la inferencia directa; omitirlo degrada o invalida la salida.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; ademas, los terminos del proveedor de los datos sinteticos y la procedencia del audio quedan documentados en la dataset card y deben respetarse.
- Riesgo de alucinacion acustica y de artefactos en textos fuera del dominio de entrenamiento o con numeros, siglas y prestamos del ingles.
- Cobertura limitada al konkani goano en alfabeto romi; no se documenta soporte fiable para devanagari ni para otras variedades de konkani.
- El repositorio solo contiene el adaptador: sin el modelo base no es funcional, y la calidad final depende de la version de dicho base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reubencf/konkani-orpheus-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/Reubencf/goan-konkani-fola-tts
- Demo de STT y TTS en konkani: https://huggingface.co/spaces/Reubencf/konkani-speech-stt-tts
- Modelo base: https://huggingface.co/unsloth/orpheus-3b-0.1-ft
