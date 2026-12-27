# Younicorn/opus-mt-en-ur-CT2

## Resumen

`Younicorn/opus-mt-en-ur-CT2` es una conversión a CTranslate2 del modelo de traducción automática Helsinki-NLP/opus-mt-en-ur, orientada a la direccion ingles-urdu. El autor, Younicorn, publica dos variantes de pesos (float16 e int8_float16) que comparten una misma arquitectura de Transformer encoder-decoder y difieren en el nivel de cuantizacion y en el tamano de descarga.

El modelo resuelve la tarea concreta de traduccion EN→UR con una huella de memoria reducida (409 MB en carga ligera) y throughput elevado en GPU, lo que lo hace adecuado para despliegues en servidores modestos, entornos edge con GPU consumer o pipelines de traduccion de alto volumen. Su relevancia actual radica en ofrecer el clasico OPUS-MT en formato listo para inferencia eficiente con CTranslate2, incluyendo cuantizacion a 8 bits.

La ficha se elabora a partir de la informacion disponible en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (esta ultima para CPU Intel) |
| Idiomas soportados | ingles (en), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (folders `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de OPUS-MT: un Transformer seq2seq con encoder y decoder dedicados a la traduccion automatica supervisada. Helsinki-NLP entrena estos modelos sobre corpus paralelos recopilados mayoritariamente en el marco del proyecto OPUS, con un tokenizador de subpalabras y decodificacion autoregresiva.

La model card indica explicitamente dos variantes de precision almacenadas y elige el tipo de computo en tiempo de carga; `float16/` ocupa 158 MB y se puede cargar en float16/bfloat16 o en tipos int8, mientras que `int8_float16/` ocupa 82 MB y se carga solo en tipos int8. No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO; la model card no menciona innovaciones tecnicas adicionales mas alla de la cuantizacion para CTranslate2.

## Capacidades

- Traduccion de texto direccional ingles → urdu (en → ur).
- Inferencia optimizada con CTranslate2 en GPU CUDA y CPU.
- Cuantizacion a 8 bits para reducir el peso en disco y el uso de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta soporte multilingue adicional fuera de los pares en/ur; el modelo base esta especializado en el par de idiomas.

## Casos de uso

- Traduccion por lotes de documentos: el modelo procesa grandes volumenes de texto EN→UR con 135-172 frases/s en GPU, adecuado para pipelines de traduccion offline de manuales, articulos o catalogos.
- Servicio de traduccion en tiempo real: con 409 MB de memoria y latencia baja, se puede desplegar en una API HTTP detras de CTranslate2 para traducir contenido web o mensajes en streaming.
- Integracion en pipelines de contenido editorial: conversion de articulos en ingles a urdu antes de su publicacion, aprovechando la precision float16 y el control de calidad con la metrica chrF reportada (28.4-28.5).
- Traduccion en entornos con GPU consumer: la huella de 409 MB permite desplegar el modelo en una RTX 4070 Ti (o inferiores) junto con otros servicios sin agotar la VRAM.
- Servidores CPU-only: la variante `float16/` admite carga en tipos int16/float32 para CPU, lo que permite ejecutar traducciones en infraestructura sin GPU.
- Sistemas de subtitulado o transcripcion EN→UR: la velocidad de 135-172 frases/s facilita la traduccion cuasi-simultanea de transcripciones o subtitulos.
- Experimentacion academica en NMT de bajo coste: el repositorio de 0.2 GB facilita replicar la conversion y evaluar cuantizaciones con chrF sobre fleurs-en-ur.

## Benchmarks y rendimiento

Los datos publicados en la model card para la tarea fleurs-en-ur (chrF) y velocidad en una RTX 4070 Ti (12 GB) con CUDA son:

| Variante | Tamano | Dispositivo | chrF (fleurs-en-ur) | Velocidad (GPU) | Memoria ligera |
|---|---|---|---|---|---|
| `float16/` | 158 MB | CUDA, CPU | 28.40 | 172.4 frases/s | 409 MB |
| `int8_float16/` | 82 MB | CUDA, CPU | 28.50 | 135.5 frases/s | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: entorno a 409 MB en carga ligera segun la model card (el propio proceso activo); el reparto por dispositivo no se detalla.
- GPU probada: NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA.
- Cabe en GPU consumer: si, cualquier GPU con al menos unos 1-2 GB libres; la model card confirma ejecucion en RTX 4070 Ti, y por tamano es compatible con GPUs consumer inferiores.
- Despliegue en CPU: soportado a traves de CTranslate2 (tipos int8, int8_float32, float32, int16; int16 solo en CPU Intel).
- Opciones de despliegue: CTranslate2 (liberia principal); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 172.4 frases/s (float16) y 135.5 frases/s (int8_float16) en GPU; no se publican cifras de latencia por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fleurs-en-ur (chrF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-ur-CT2` | no disponible | no disponible | 28.40 / 28.50 | Apache 2.0 | Hugging Face (CT2) |
| `Helsinki-NLP/opus-mt-en-ur` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (transformers) |
| Otros modelos OPUS-MT en→ur | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa tecnica detallada con modelos de otros proveedores (NLLB, M2M-100, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Limitado a la direccion en → ur; no se documenta ur → en ni pares adicionales.
- No se publican cifras de sesgos, alucinacion ni seguridad; el modelo hereda los sesgos del corpus OPUS y del modelo base Helsinki-NLP.
- La cuantizacion int8 puede degradar ligeramente la calidad respecto a float32 en casos fuera de la evaluacion fleurs-en-ur; la model card solo reporta chrF en ese corpus.
- No se documenta la longitud de contexto soportada; frases anormalmente largas pueden truncarse o degradarse.
- El uso comercial esta permitido bajo Apache 2.0, siempre que se mantengan los avisos de licencia y copyright.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion; conviene validar con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ur-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
