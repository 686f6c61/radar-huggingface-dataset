# prince4332/z-ak-s-smoke-best

## Resumen

z-ak-s-smoke-best es un modelo de reconocimiento automatico del habla (ASR) en streaming para akan (twi), desarrollado por el usuario prince4332 y publicado bajo licencia Apache 2.0. Se trata de un modelo transducer basado en la arquitectura Zipformer (variante Zipformer-M), entrenado desde cero con la receta `librispeech/ASR/zipformer` de icefall y el framework k2, y exportado a ONNX para su uso con sherpa-onnx.

El modelo cubre dos codigos de idioma, ak (akan) y tw (twi), y esta disenado para decodificacion causal en tiempo real con un chunk de 16 frames (aproximadamente 320 ms) y 128 frames de contexto izquierdo. El vocabulario utiliza BPE de 100 unidades en modo unigram y el texto de entrenamiento esta en minusculas, sin puntuacion, conservando marcas de tono y los caracteres ɛ y ɔ.

Es relevante porque los recursos ASR para lenguas de Ghana como el akan/twi son escasos, y este modelo ofrece una via de despliegue en CPU mediante sherpa-onnx. No obstante, los resultados de evaluacion publicados muestran un WER y CER del 100 % en todas las condiciones probadas, lo que indica que el modelo no produce transcripciones utiles en su estado actual y debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-M (transducer causal, receta icefall `librispeech/ASR/zipformer`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo; chunk de decodificacion de 16 frames (~320 ms) |
| Tipos de cuantizacion | fp32 e int8 (exportaciones ONNX) |
| Idiomas soportados | ak (akan), tw (twi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner separados) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer en configuracion causal (`--causal 1`), lo que permite inferencia en streaming con una ventana de contexto izquierdo de 128 frames y chunks de 16 frames. La arquitectura Zipformer es una variante de transformer con atencion eficiente y modulos de downsampling/upsampling, implementada en el ecosistema k2/icefall y compatible con el runtime sherpa-onnx.

El entrenamiento se realizo desde cero sobre tres corpus de akan: ak_health, ak_bible y ak_waxal. El texto se normalizo a minusculas sin puntuacion, manteniendo marcas de tono, ɛ y ɔ. La tokenizacion es BPE de 100 unidades (unigram). El checkpoint publicado corresponde al mejor val loss (3.0495554038878563) en la epoca 2 sin promediar; el modelo final con promediado de pesos se encuentra en el repositorio prince4332/z-ak-s-smoke. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a un modelo ASR.

## Capacidades

- Reconocimiento automatico del habla en streaming para akan y twi, con decodificacion causal y chunk de 16 frames.
- Salida de texto en minusculas sin puntuacion, preservando marcas de tono, ɛ y ɔ.
- Decodificacion greedy search mediante sherpa-onnx `OnlineRecognizer.from_transducer`.
- Exportacion ONNX en fp32 e int8 para despliegue en CPU.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla del reconocimiento del habla.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de audio en tiempo real para aplicaciones de voz en akan/twi: el modelo puede integrarse en un pipeline de streaming con sherpa-onnx usando chunks de 320 ms, adecuado para interfaces conversacionales de baja latencia en CPU.
- Subtitulado o transcripcion de contenido religioso y sanitario en akan: los corpus de entrenamiento (ak_bible, ak_health) sugieren dominio sanitario y biblico, por lo que el modelo podria emplearse en la transcripcion de material de esos ambitos, siempre que se valide su calidad real.
- Prototipado de sistemas ASR para lenguas de Ghana: sirve como base experimental para investigacion en reconocimiento del habla de bajos recursos, dado su licencia permisiva y su integracion con icefall/k2.
- Despliegue en dispositivos sin GPU: las exportaciones int8 y el runtime sherpa-onnx permiten ejecutar el modelo en CPU con 2-4 hilos, util en entornos con recursos limitados.
- Evaluacion comparativa de recetas Zipformer causales: el modelo puede usarse como referencia en experimentos sobre chunk size y contexto izquierdo en ASR de bajos recursos.
- Integracion en aplicaciones moviles o embebidas: el formato ONNX y el tamano del repositorio (0.9 GB) facilitan su empaquetado en apps que requieran ASR offline para akan/twi, aunque el rendimiento actual limita su uso productivo.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a evaluacion en streaming con sherpa-onnx, greedy search y CPU de 4 hilos:

| Modelo/fuente | Clips | WER % | CER % | RTF |
|---|---|---|---|---|
| fp32/ak_health | 1 | 100.0 | 100.0 | 0.1 |
| fp32/ak_bible | 2 | 100.0 | 100.0 | 0.0827 |
| fp32/ak_waxal | 1 | 100.0 | 100.0 | 0.0932 |
| int8/ak_health | 1 | 100.0 | 100.0 | 0.0669 |
| int8/ak_bible | 2 | 100.0 | 100.0 | 0.0738 |
| int8/ak_waxal | 1 | 100.0 | 100.0 | 0.0772 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El WER y CER del 100 % indican que el modelo no acierta ninguna palabra ni caracter en las muestras evaluadas, por lo que los resultados deben interpretarse como un fallo de calidad y no como un rendimiento util.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU via sherpa-onnx.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU consumer: no disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: sherpa-onnx (OnlineRecognizer.from_transducer), con exportaciones ONNX fp32 e int8; compatible con el ecosistema k2/icefall.
- Latencia y throughput estimados: RTF entre 0.0669 y 0.1 en CPU de 4 hilos segun la tabla publicada, lo que indica ejecucion mas rapida que tiempo real en las condiciones probadas.
- Tamano del repositorio: 0.9 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, los modelos ASR Zipformer de icefall para otras lenguas (por ejemplo, los de la receta librispeech para ingles) comparten arquitectura y runtime, pero no se han publicado datos comparativos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-ak-s-smoke-best | no disponible | 128 frames izquierdo, chunk 16 | WER/CER 100 % en evaluacion publicada | Apache 2.0 | Hugging Face (prince4332) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad insuficiente: WER y CER del 100 % en todas las pruebas publicadas, lo que indica que el modelo no transcribe correctamente en su estado actual.
- Checkpoint intermedio: corresponde a la epoca 2 sin promediar; el modelo final promediado esta en otro repositorio (prince4332/z-ak-s-smoke).
- Cobertura limitada de idiomas: solo ak y tw; no se documenta soporte para otras lenguas de Ghana ni para mezcla de codigos.
- Normalizacion restrictiva: salida sin puntuacion y en minusculas, lo que limita su uso directo en aplicaciones que requieran texto formateado.
- Riesgo de alucinacion y errores en dominio: al entrenarse con corpus pequenos (ak_health, ak_bible, ak_waxal) y con evaluacion de muy pocos clips (1-2 por fuente), la generalizacion es incierta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la calidad actual hace inviable su uso en produccion sin reentrenamiento o validacion adicional.
- Caveat de produccion: el modelo no debe desplegarse sin una evaluacion propia sobre datos representativos del dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prince4332/z-ak-s-smoke-best
- Modelo final promediado: https://huggingface.co/prince4332/z-ak-s-smoke
- Runtime sherpa-onnx: no disponible en la informacion proporcionada
- Receta icefall `librispeech/ASR/zipformer`: no disponible en la informacion proporcionada
