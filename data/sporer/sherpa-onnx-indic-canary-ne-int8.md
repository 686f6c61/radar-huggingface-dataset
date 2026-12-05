# Sporer/sherpa-onnx-indic-canary-ne-int8

## Resumen

sherpa-onnx Indic Canary (Nepali, int8) es una conversión a ONNX con cuantización int8 del modelo ASR bodhan-ai/indic-transcribe-core (IndicCanary), un sistema de reconocimiento automático del habla de tipo encoder-decoder desarrollado por Bodhan AI en colaboración con AI4Bharat. El modelo original está pensado para lenguas índicas y esta variante concreta se ha configurado para nepalí (ne), con salida en escritura devanagari. La conversión la publica el usuario Sporer y su objetivo es permitir la inferencia del modelo dentro del ecosistema sherpa-onnx, sin depender de PyTorch ni de NeMo en tiempo de ejecución.

El interés practico de esta ficha es doble. Por un lado, reduce el peso del modelo de 4,89 GB (fp32 en PyTorch) a unos 1,54 GB en ONNX int8, con una perdida de calidad muy contenida: 20,3 % de WER frente a 19,9 % del modelo base en el subconjunto de evaluacion de FLEURS ne_np. Por otro, expone una limitacion relevante de la herramienta: sherpa-onnx 1.13.8 solo acepta los codigos de idioma `en/es/de/fr` para Canary, de modo que el autor ha renombrado el token de nepalí a `en` en `tokens.txt` para forzar la seleccion correcta.

No se ha realizado reentrenamiento ni ajuste fino: es una exportacion y cuantizacion pura del modelo base. La licencia es la Indic Open Model License v1.0, que permite uso comercial y autoalojamiento, pero exige mantener la misma licencia en derivados y obtener aprobacion escrita de Bodhan AI para ofrecerlo como servicio de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo NeMo Canary (transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (utterance-level ASR; el decoder es autorregresivo) |
| Tipos de cuantizacion | int8 mixta: capas de salida FFN weight-only int8, otras MatMul int8 dinamica; decoder int8 dinamico |
| Idiomas soportados | nepalí (ne), salida en devanagari |
| Licencia | Indic Open Model License v1.0 (Bodhan AI) |
| Formato de pesos | ONNX (encoder.int8.onnx + encoder.int8.onnx.data externo, decoder.int8.onnx) |

## Arquitectura y entrenamiento

El modelo base IndicCanary es un sistema ASR encoder-decoder de la familia NeMo Canary, orientado a lenguas índicas y desarrollado por Bodhan AI con AI4Bharat. Esta variante no introduce cambios arquitectonicos: se limita a exportar el encoder y el decoder a formato ONNX y a aplicar una cuantizacion int8 mixta. En concreto, las capas de salida de las FFN se cuantizan solo en pesos (weight-only int8), el resto de multiplicaciones matriciales usan int8 dinamica, y el decoder completo emplea int8 dinamica. No se realizo reentrenamiento ni ajuste fino sobre el modelo original.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El decoder es autorregresivo, lo que implica que las utterances largas se procesan de forma relativamente mas lenta que las cortas, tal y como senala el autor en la evaluacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) para nepalí, con transcripcion en escritura devanagari.
- Transcripcion de utterances individuales (modelo offline, no streaming).
- Salida de texto con puntuacion y normalizacion dependiente del preprocesado aplicado por el usuario.
- Integracion con sherpa-onnx mediante `OfflineRecognizer.from_nemo_canary`.
- Ejecucion en CPU con hilos configurables (`num_threads`), sin requerir GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un modelo de voz a texto.
- Capacidad multilingue limitada a nepalí en esta configuracion; el modelo base podria cubrir mas lenguas índicas, pero esta variante esta ajustada a `ne`.

## Casos de uso

- Transcripcion de reuniones y entrevistas en nepalí: el modelo convierte audio grabado en texto devanagari, adecuado para actas, subtitulado o archivo documental en organizaciones que trabajan con comunidades nepalesas.
- Subtitulado de contenido audiovisual: dado su tamano contenido (1,54 GB) y su ejecucion en CPU, puede desplegarse en servidores modestos para generar subtitulos de videos en nepalí de forma por lotes.
- Atencion al cliente en nepalí: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, con la ventaja de que el modelo cabe en infraestructura sin GPU.
- Investigacion linguistica y corpus: generacion de transcripciones para construir corpus de habla nepalí, con la advertencia de que conviene revisar manualmente los resultados por el WER del 20 %.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos de habla nepalí.
- Procesamiento en el borde (edge): al ser ONNX int8 y funcionar en CPU, puede integrarse en dispositivos o contenedores ligeros para transcripcion local sin enviar audio a la nube.
- Pipelines de datos: preprocesado de audio para entrenar otros modelos o para indexacion y busqueda sobre contenido hablado en nepalí.

## Benchmarks y rendimiento

Evaluacion sobre FLEURS `ne_np` (primeras 120 utterances, subconjunto puntuado n=93, referencias con digitos excluidas, normalizacion NFKC + minusculas + puntuacion eliminada, sherpa-onnx 1.13.8, CPU, 4 hilos). Score = 100 × (1 − WER).

| Modelo | Score | WER | CER | RTF (mediana) | Tamano |
|---|---:|---:|---:|---:|---:|
| Este modelo (int8) | 79,7 | 20,3 % | 6,0 % | 1,14 | 1,54 GB |
| Modelo base (fp32, PyTorch) | 80,1 | 19,9 % | 5,8 % | 2,99 | 4,89 GB |
| IndicConformer 600M CTC ne (int8) | 76,1 | 23,9 % | 6,6 % | 0,42 | 676 MB |

La cuantizacion supone una perdida de aproximadamente 0,4 puntos de score frente al modelo fp32 (IC 95 % pareado [−0,99, +0,18] pp). El RTF se midio en una CPU compartida de 4 hilos y depende de la maquina; el decoder autorregresivo penaliza las utterances largas.

## Requisitos de hardware

- VRAM: no aplica en la configuracion evaluada (ejecucion en CPU). Memoria pico en uso aproximada de 1,9 GB.
- GPU recomendadas: no especificadas; el modelo esta pensado para CPU. Cualquier GPU compatible con ONNX Runtime podria usarse, pero no hay datos de rendimiento en GPU.
- Consumer GPU: irrelevante para el caso de uso principal; el modelo cabe en cualquier equipo con ~2 GB de RAM libre.
- Opciones de despliegue: sherpa-onnx (version 1.13.8 probada), mediante `OfflineRecognizer.from_nemo_canary`. No se documentan otras opciones.
- Latencia y throughput: RTF mediano de 1,14 en CPU de 4 hilos (mas lento que tiempo real en esa configuracion). La carga del modelo tarda unos 20 s.
- Nota: `encoder.int8.onnx.data` (1167,7 MB) debe permanecer junto a `encoder.int8.onnx`; no puede separarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS ne_np) | RTF | Tamano | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (Indic Canary ne int8) | no disponible | no disponible | 20,3 % | 1,14 | 1,54 GB | Indic Open Model License v1.0 |
| IndicConformer 600M CTC ne (int8) | 600 M (nominal) | no disponible | 23,9 % | 0,42 | 676 MB | no disponible |
| Modelo base IndicCanary (fp32) | no disponible | no disponible | 19,9 % | 2,99 | 4,89 GB | Indic Open Model License v1.0 |

El modelo ofrece mejor WER que IndicConformer 600M CTC pero es mas lento (RTF 1,14 frente a 0,42) y mas pesado (1,54 GB frente a 676 MB). Frente a su modelo base fp32, la perdida de calidad es minima a cambio de un tercio del tamano y una mejora notable de velocidad en CPU.

## Limitaciones y advertencias

- El WER del 20,3 % implica que aproximadamente una de cada cinco palabras se transcribe mal; no es adecuado para produccion sin revision humana en contextos criticos.
- Limitado a nepalí; no cubre otras lenguas índicas ni el cambio de idioma dentro de una misma utterance.
- El decoder es autorregresivo, por lo que las utterances largas se procesan mas lentamente y el RTF puede superar 1 en CPUs modestas.
- La configuracion de idioma es fragil: en sherpa-onnx ≤ 1.13.8 el token de nepalí se ha renombrado a `en` en `tokens.txt`. Pasar `src_lang="ne"` haria que el modelo transcriba en ingles de forma silenciosa. No debe "corregirse" hasta que sherpa-onnx incluya el arreglo upstream.
- Licencia restrictiva para terceros: el uso comercial y el autoalojamiento estan permitidos, pero los derivados deben mantener la misma licencia y la atribucion, y el acceso via API o hosting de terceros requiere aprobacion escrita previa de Bodhan AI.
- No hay datos publicados sobre sesgos del modelo base ni sobre su comportamiento con acentos, ruido o audio de baja calidad.
- Riesgo de alucinacion en pasajes con ruido o silencios, comun en modelos ASR autorregresivos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-indic-canary-ne-int8
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-core
- Repositorio sherpa-onnx: no disponible en la informacion proporcionada
- Paper o blog de IndicCanary / Bodhan AI: no disponible en la informacion proporcionada
