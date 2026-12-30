# soulman-inc/capdemon-w2v-es-onnx

## Resumen

`capdemon-w2v-es-onnx` es una conversion a formato ONNX de `jonatasgrosman/wav2vec2-large-xlsr-53-spanish`, un modelo de reconocimiento automatico del habla (ASR) en castellano basado en Wav2Vec2 con decodificacion CTC. Lo publica el usuario de Hugging Face `soulman-inc` y se usa internamente en CapDemon (SOULMAN, inc.) para alineamiento forzado CTC de audio en espanol. El repositorio contiene un unico fichero `w2v_es.onnx` con longitud de entrada dinamica y el vocabulario `vocab_es.json`.

La relevancia practica es de despliegue, no de investigacion: se trata del mismo modelo original sin reentrenamiento, pero convertido a ONNX y con los pesos almacenados en float16 para reducir el peso de descarga a la mitad (0,6 GB de repositorio). El modelo base procede de `facebook/wav2vec2-large-xlsr-53` (Apache-2.0) y fue afinado sobre Mozilla Common Voice 6 en espanol (CC0).

Al ser un modelo de la familia Wav2Vec2-large, la arquitectura es un transformer convolucional con atencion, de aproximadamente 300 millones de parametros, orientado a transcripcion de voz en espanol a 16 kHz mono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-large (transformer con extractor convolucional y atencion) con cabeza CTC |
| Parametros totales | no disponible en la model card (heredados del modelo base Wav2Vec2-large, orden de 300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio de longitud dinamica a 16 kHz mono (campo receptivo dependiente de la duracion del audio) |
| Tipos de cuantizacion | pesos almacenados en float16 en ONNX (se convierten a float32 en ejecucion); no se declaran otras cuantizaciones |
| Idiomas soportados | espanol (`es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`w2v_es.onnx`) y vocabulario BPE/CTC en JSON (`vocab_es.json`) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2-large: un extractor de caracteristicas convolucional seguido de un encoder transformer que procesa secuencias de audio a 16 kHz, con una cabeza de clasificacion CTC. El preentrenamiento original proviene de `facebook/wav2vec2-large-xlsr-53`, un modelo multilingue preentrenado de forma auto-supervisada sobre audio de 53 lenguas. Despues se realizo un ajuste fino supervisado en espanol sobre Mozilla Common Voice 6 (dataset CC0), dando lugar a `jonatasgrosman/wav2vec2-large-xlsr-53-spanish`.

La contribucion de este repositorio es exclusivamente de empaquetado: conversion del grafo a ONNX con longitud de entrada dinamica (`input_values` float32, salida `logits`) y almacenamiento de pesos en float16 para reducir el tamano de descarga. No hubo reentrenamiento ni cambios en el vocabulario del tokenizer. No se documentan detalles sobre datos de entrenamiento adicionales, tecnicas de RLHF/DPO (no aplican en ASR) ni optimizaciones especificas de decodificacion.

## Capacidades

- Reconocimiento automatico del habla en espanol mediante decodificacion CTC.
- Alineamiento forzado CTC (forced alignment) de transcripciones sobre audio en espanol, que es el caso de uso declarado en la model card.
- Entrada de audio de longitud dinamica (no requiere segmentacion previa fija).
- Inferencia en runtime ONNX, lo que permite despliegue sin dependencia de PyTorch.
- No se documentan capacidades de traduccion, vision, audio multilingue ni tool calling.
- No se documentan modos de razonamiento ni agentes.

## Casos de uso

- Alineamiento forzado de transcripciones en espanol: dado un audio y su transcripcion, usar los logits CTC para obtener marcas temporales por palabra o caracter; es el uso declarado por el autor en CapDemon.
- Subtitulado y transcripcion offline: ejecutar el modelo en un runtime ONNX (por ejemplo `onnxruntime`) en entornos sin GPU o con recursos limitados, ya que el fichero de 0,6 GB en float16 cabe en memoria estandar de CPU.
- Generacion de etiquetas temporales para datasets de voz: alinear audios de Common Voice o corpus propios para construir datasets de ASR con timestamps, aprovechando el vocabulario original intacto.
- Transcripcion en aplicaciones de escritorio o movil: al ser ONNX con entrada dinamica, se puede integrar en clientes que no quieren cargar PyTorch y necesitan un binario unico de modelo.
- Preprocesado de pipelines de voz: transcripcion rapida en un paso previo a sistemas de analisis de llamadas o de reuniones en espanol, delegando la post-produccion a otros modelos.
- Evaluacion comparativa de rastreadores ONNX: servir como referencia para medir latencia y calidad de un modelo grande de ASR espanol compilado a ONNX frente a su version PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; con el modelo en float16 el fichero pesa en torno a 0,6 GB y en ejecucion se convierte a float32, por lo que conviene reservar al menos 2-3 GB de memoria para el modelo y las activaciones.
- GPU recomendadas: no se declaran; al ser un Wav2Vec2-large, cabria en GPUs consumer como RTX 3090/4090 y en GPUs de datacenter como A100 o H100, pero el autor no aporta mediciones.
- Cabe en GPU consumer: si, presumiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no esta confirmado en la model card.
- Opciones de despliegue: runtime ONNX (`onnxruntime`, `onnxruntime-gpu`), integracion via `transformers.js` u otros cargadores ONNX. No se declaran soportes especificos para vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `soulman-inc/capdemon-w2v-es-onnx` | no disponible (hereda Wav2Vec2-large) | audio de longitud dinamica | es | Apache 2.0 | ONNX (float16 almacenado) |
| `jonatasgrosman/wav2vec2-large-xlsr-53-spanish` | no disponible en la informacion (Wav2Vec2-large) | audio de longitud dinamica | es | Apache 2.0 | PyTorch / safetensors (no confirmado) |
| `facebook/wav2vec2-large-xlsr-53` | no disponible en la informacion (Wav2Vec2-large) | audio de longitud dinamica | 53 lenguas en preentrenamiento | Apache 2.0 | PyTorch |

La diferencia clave de `capdemon-w2v-es-onnx` frente a su modelo base es el formato (ONNX y float16) y el caracter monoingles (espanol), heredado del ajuste fino. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no fue reentrenado; cualquier limitacion del modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-spanish` se traslada sin cambios.
- Solo soporta espanol (`es`); no hay soporte multilingue declarado en esta ficha.
- El ajuste fino se hizo sobre Common Voice 6, un corpus con dominios limitados (lectura de frases); el rendimiento en audio espontaneo, ruidoso o con acentos no representados puede degradarse.
- No se publican benchmarks ni evaluaciones de error (WER) en este repositorio; cualquier decision de produccion deberia validarse con datos propios.
- Los pesos se almacenan en float16 y se convierten a float32 al ejecutar: no es una cuantizacion agresiva, pero el requisito de memoria en ejecucion corresponde al modelo en float32.
- No se documenta el procedimiento exacto de preprocesado (normalizacion zero-mean unit-variance a 16 kHz mono se menciona en la model card; conviene replicarlo estrictamente).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset Common Voice 6 (CC0) y del modelo base por si el pipeline productivo las invoca.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/soulman-inc/capdemon-w2v-es-onnx
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-spanish
- Preentrenamiento: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset: https://commonvoice.mozilla.org/
