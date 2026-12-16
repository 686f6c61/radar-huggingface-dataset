# rahulsharmavishwakarma/vesper-quill-0.8b-GGUF

## Resumen

Vesper Quill 0.8B GGUF es la distribucion cuantizada en formato GGUF del modelo Vesper Quill 0.8B, desarrollado por rahulsharmavishwakarma. Su proposito es concreto y acotado: anadir puntuacion y mayusculas (truecasing) a texto dictado procedente de sistemas de reconocimiento automatico del habla (ASR) en 21 idiomas, ademas de Hinglish y Tanglish, sin anadir contenido nuevo al texto original. Con 752 millones de parametros, esta disenado para ejecutarse en hardware modesto como postprocesador de transcripciones.

El modelo se construye sobre Qwen3.5-0.8B (licencia Apache-2.0) y se distribuye con licencia Apache-2.0. La relevancia practica radica en que los sistemas ASR suelen producir texto sin puntuacion ni capitalizacion correcta; Vesper Quill resuelve esa capa de postprocesado con un modelo pequeno que cabe en un portatil o incluso en un movil, con archivos desde 502 MB (Q4_0) hasta 1,5 GB (BF16).

La version GGUF incluye cinco cuantizaciones con resultados de calidad medidos (Punct F1 entre 78,1 y 78,8 sobre un subconjunto fijo de 3.138 prompts de test) y se integra en llama.cpp, LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_0, BF16 |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, pa, or, ur, de, es, fr, it, ja, nl, pl, pt, ru (21 idiomas, mas Hinglish y Tanglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (conversion con llama.cpp b12852, commit bb5aacd) |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la informacion disponible; el modelo se construye sobre Qwen3.5-0.8B, un transformer de 0,8B de parametros con licencia Apache-2.0. La tarea especifica es la post-edicion de transcripciones ASR: insertar puntuacion y corregir mayusculas sin anadir contenido, lo que implica un ajuste fino orientado a una tarea de reescritura controlada.

Los datos de entrenamiento se publican en el dataset Vesper Quill data (enlace disponible mas abajo). Las cuantizaciones Q6_K y de 4 bits emplean una importance matrix derivada de las conversaciones de entrenamiento en los 23 idiomas cubiertos. La model card indica que la plantilla de chat embebida mantiene siempre el modo de razonamiento desactivado (etiquetas think desactivadas). No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Postprocesado de transcripciones ASR: anade puntuacion y mayusculas sin anadir contenido.
- Truecasing: correccion de capitalizacion en texto dictado.
- Multilingue: 21 idiomas (ingles, hindi, bengali, tamil, telugu, kannada, malayo, marathi, guyaratí, punyabí, oriya, urdu, aleman, espanol, frances, italiano, japones, neerlandes, polaco, portugues, ruso) mas Hinglish y Tanglish.
- Generacion de texto en formato conversacional (pipeline text-generation, compatible con endpoints).
- Integracion con llama.cpp, LM Studio y Ollama mediante el formato GGUF.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso; el modelo esta especializado en una unica tarea de edicion de texto.

## Casos de uso

- Postprocesado de dictado en aplicaciones de notas de voz: el modelo recibe la transcripcion cruda del ASR como mensaje de usuario y devuelve el texto puntuado y con mayusculas, con archivos de 502-812 MB que pueden ejecutarse en el propio dispositivo.
- Subtitulado y transcripcion de reuniones: mejora la legibilidad de transcripciones automaticas en 21 idiomas antes de almacenarlas o mostrarlas al usuario final.
- Asistentes de voz para mercados indic: el soporte de hindi, bengali, tamil, telugu, kannada, malayo, marathi, guyaratí, punyabí, oriya y urdu, ademas de Hinglish y Tanglish, lo hace adecuado para productos de dictado en esos idiomas.
- Pipelines de atencion al cliente con transcripcion de llamadas: normaliza el texto generado por ASR antes de pasarlo a un sistema de analisis o busqueda, mejorando la calidad de los indices.
- Accesibilidad: conversion de dictado a texto legible para usuarios con discapacidad motriz, con despliegue local sin conexion gracias a las cuantizaciones Q4.
- Generacion de actas y documentos a partir de audio: el modelo limpia la transcripcion bruta manteniendo el contenido literal, lo que reduce el riesgo de que un modelo generativo grande reescriba o invente informacion.
- Prototipado rapido con llama-server: el comando `llama-server -hf rahulsharmavishwakarma/vesper-quill-0.8b-GGUF:Q8_0 --jinja --temp 0` permite levantar un endpoint de postprocesado con temperatura 0 para salidas deterministas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subconjunto fijo de 3.138 prompts de test held-out, ejecutados con llama.cpp en un Apple M5 Pro. El modelo original en bf16 obtiene 78,9 de Punct F1 y 0,80 % de fallos.

| Archivo | Tamano | Punct F1 | Fail % | Notas |
|---|---:|---:|---:|---|
| vesper-quill-0.8b-Q8_0.gguf | 812 MB | 78,7 | 0,89 | Recomendado: iguala al original |
| vesper-quill-0.8b-Q6_K.gguf | 630 MB | 78,7 | 0,89 | Iguala al original |
| vesper-quill-0.8b-Q4_K_M.gguf | 535 MB | 78,8 | 0,92 | Mejor archivo pequeno |
| vesper-quill-0.8b-Q4_0.gguf | 502 MB | 78,1 | 1,05 | El mas pequeno; ligeramente inferior |
| vesper-quill-0.8b-BF16.gguf | 1,5 GB | 78,8 | 0,86 | Precision completa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea de puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,5 GB (Q4_0) y 1,5 GB (BF16) solo para los pesos, mas la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien en CPU y en Apple Silicon (los benchmarks se ejecutaron en un Apple M5 Pro).
- Opciones de despliegue: llama.cpp (llama-server con `--jinja --temp 0`), LM Studio y Ollama; el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles; la model card solo indica que los benchmarks se ejecutaron en un Apple M5 Pro sin cifras de velocidad.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (postprocesado de puntuacion y truecasing para ASR) con datos verificables. Como referencia estructural, el modelo base Qwen3.5-0.8B comparte arquitectura y licencia Apache-2.0, pero no esta especializado en esta tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vesper Quill 0.8B GGUF | 752 M | no disponible | Puntuacion y truecasing ASR, 21 idiomas | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Alternativas de postprocesado ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea muy acotada: el modelo esta entrenado para anadir puntuacion y mayusculas sin anadir contenido; no debe usarse como asistente general ni para reescritura creativa.
- Riesgo de modificacion del contenido: aunque el objetivo es no anadir contenido, no hay garantia formal de que no altere palabras en casos ambiguos; en produccion conviene validar con metricas de fidelidad.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al ser un modelo pequeno de reescritura, el riesgo principal es la alteracion de texto, no la generacion de contenido nuevo.
- Cobertura linguistica: 21 idiomas mas Hinglish y Tanglish; no se garantiza el rendimiento en otros idiomas o variantes dialectales.
- Longitud de contexto: no disponible; las transcripciones muy largas pueden requerir troceado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y manteniendo el aviso de licencia; el modelo base Qwen3.5-0.8B tambien es Apache-2.0.
- Dependencia del prompt de sistema: la model card indica que debe enviarse la transcripcion como mensaje de usuario con los prompts de sistema Minimal o Balanced de la model card principal; el comportamiento puede degradarse con otros prompts.
- El modo de razonamiento (etiquetas think) esta siempre desactivado en la plantilla de chat embebida; no es configurable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/rahulsharmavishwakarma/vesper-quill-data
- Codigo y resultados completos: https://github.com/rahulsharmavishwakarma/quill
