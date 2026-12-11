# Thunai-edge/parakeet-tamil-kili

## Resumen

parakeet-tamil-kili es un modelo de reconocimiento automatico del habla (ASR) especializado en tamil, con soporte para code-switching tamil-ingles (tanglish). El modelo original fue desarrollado por Shriraj Hegde (shrirajh) partiendo de NVIDIA parakeet-tdt-0.6b-v3, y esta ficha describe la copia espejo publicada por Thunai-edge, una reproduccion byte a byte de los artefactos ONNX int8 necesarios para inferencia en CPU dentro de la aplicacion de escritorio Thunai Edge.

El repositorio no contiene pesos reentrenados ni conversiones nuevas: es un mirror estatico de un subconjunto de ficheros del repositorio original, fijado al commit 9601f5f6d330745ba308f77eb7021d65ae4a9ca9. Su utilidad es servir como punto de descarga estable y redundante para la app, que recurre al repositorio original como fallback si este no esta disponible.

Arquitectonicamente hereda el diseno de parakeet-tdt-0.6b-v3, un modelo FastConformer con decodificacion TDT (Token-and-Duration Transducer) de aproximadamente 600 millones de parametros, adaptado al tamil y a habla mezclada tamil-ingles. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir-al-igual sobre los pesos y obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador TDT (Token-and-Duration Transducer), heredada de NVIDIA parakeet-tdt-0.6b-v3 |
| Parametros totales | aproximadamente 600 M (heredados del modelo base parakeet-tdt-0.6b-v3; no se detalla el recuento exacto del fine-tuning) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder int8 incluido en este mirror); fp32 disponible en el repositorio original |
| Idiomas soportados | tamil (ta), ingles (en); orientado a code-switching tamil-ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder_int8.onnx + encoder_int8.onnx.data, pred.onnx, joint.onnx, frontend.npz, meta.json); safetensors y checkpoint NeMo solo en el repositorio original |

## Arquitectura y entrenamiento

El modelo sigue la familia Parakeet de NVIDIA: un encoder FastConformer (variante de Conformer con atencion por bloques y submuestreo agresivo) acoplado a un decodificador Transducer TDT, que predice conjuntamente tokens y duraciones. Esta combinacion reduce el coste de decodificacion frente a un transducer clasico y es adecuada para streaming y para inferencia en CPU con cuantizacion int8.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, posible RLHF o fine-tuning supervisado sobre parakeet-tdt-0.6b-v3) no estan incluidos en este repositorio: la model card remite integramente a la documentacion del autor original y al write-up publico. Este mirror no ha reentrenado, recuantizado, convertido ni editado ningun fichero; los seis artefactos ONNX son identicos byte a byte a los del commit referenciado y se acompanan de un fichero SHA256SUMS con sus checksums.

## Capacidades

- Reconocimiento automatico del habla en tamil, incluyendo habla coloquial y code-switching tamil-ingles (tanglish).
- Transcripcion con normalizacion de texto propia del modelo (frontend.npz y meta.json incluidos para el preprocesado).
- Inferencia en CPU gracias al encoder cuantizado a int8, pensada para aplicaciones de escritorio.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones, lo que permite alineamientos temporales implicitos.
- No incluye capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- El modelo de lenguaje opcional para rescoring no esta en este mirror; solo esta en el repositorio original.

## Casos de uso

- Dictado por voz en escritorio: la aplicacion Thunai Edge descarga estos artefactos ONNX para transcribir dictado en tamil en local, sin enviar audio a la nube, usando el encoder int8 en CPU.
- Subtitulado de reuniones en tamil: el modelo transcribe audio de reuniones con mezcla de tamil e ingles tecnico, un escenario frecuente en equipos de desarrollo en India.
- Asistentes de voz offline: integracion en asistentes embebidos o de escritorio que necesitan ASR en tamil sin conexion, aprovechando el bajo coste del encoder int8.
- Transcripcion de contenido audiovisual: generacion de subtitulos para videos, podcasts o clases en tanglish, con la ventaja de manejar cambios de idioma dentro de la misma frase.
- Accesibilidad: conversion de voz a texto para usuarios tamilparlantes en herramientas ofimaticas o navegadores, desplegando el modelo en el propio dispositivo.
- Investigacion en ASR multilingue: punto de partida reproducible (checksums fijados) para experimentos de code-switching tamil-ingles y comparacion con el checkpoint fp32 del repositorio original.
- Redundancia de despliegue: uso como espejo de descarga en pipelines de distribucion de software, con fallback automatico al repositorio original si este mirror no responde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este mirror no incluye metricas (WER, CER ni latencias) y remite a la documentacion del autor original para cualquier dato de rendimiento.

## Requisitos de hardware

- VRAM: no aplica para la ruta incluida; el mirror esta pensado para inferencia en CPU con ONNX Runtime. El encoder int8 ocupa aproximadamente 882 MB en disco (3,5 MB de grafo + 879 MB de datos), el predictor 54 MB y el joint 26 MB.
- GPU recomendadas: no especificadas; al ser artefactos ONNX int8, pueden ejecutarse en CPU o en GPU via ONNX Runtime con el proveedor correspondiente (CUDA, DirectML), aunque no hay datos publicados de rendimiento en GPU.
- GPU de consumo: no hay requisitos declarados; el modelo base de 600 M de parametros es manejable en GPUs de consumo en fp32, pero este mirror no documenta esa ruta.
- Despliegue: ONNX Runtime es la via natural; tambien podria cargarse en otros runtimes compatibles con ONNX. No se incluyen pesos GGUF, por lo que llama.cpp u Ollama no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tamil-kili (este mirror, int8 ONNX) | ~600 M | no disponible | ta, en | CC BY-SA 4.0 | Hugging Face (mirror de Thunai-edge) |
| shrirajh/parakeet-tamil-kili (original) | ~600 M | no disponible | ta, en | CC BY-SA 4.0 | Hugging Face; incluye fp32, NeMo, safetensors y LM opcional |
| nvidia/parakeet-tdt-0.6b-v3 | ~600 M | no disponible | multilingue (segun model card de NVIDIA) | CC BY 4.0 | Hugging Face (NVIDIA) |
| Whisper large-v3 (referencia de la categoria) | ~1,55 B | 30 s de audio por ventana | multilingue | MIT | Hugging Face, OpenAI |

La comparacion se limita a datos estructurales; no hay resultados de WER publicados en la informacion disponible para este mirror, por lo que no es posible comparar calidad de transcripcion con Whisper ni con otros ASR.

## Limitaciones y advertencias

- Es un mirror, no un modelo nuevo: cualquier correccion, mejora o dato de entrenamiento debe consultarse en el repositorio original de shrirajh.
- Solo contiene la ruta int8 ONNX para CPU; no incluye el encoder fp32, el checkpoint NeMo, los safetensors ni el modelo de lenguaje opcional.
- La licencia CC BY-SA 4.0 exige atribucion y compartir-al-igual: los pesos y obras derivadas deben distribuirse bajo la misma licencia. Las transcripciones generadas no estan cubiertas por la licencia, segun la model card original.
- El modelo se limita a tamil e ingles; el rendimiento fuera de ese par de idiomas no esta documentado.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso, acentos no vistos o vocabulario tecnico fuera del dominio de entrenamiento: no hay metricas publicadas que permitan acotar ese riesgo.
- Los sesgos del modelo dependen de los datos de entrenamiento del autor original, no documentados en este mirror.
- Repositorio con cero descargas y cero likes en el momento de la consulta; su mantenimiento depende de Thunai Edge y podria quedar desactualizado respecto al original.
- La fecha de creacion indicada (2026-12-11) debe tratarse con cautela como metadato del repositorio.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/Thunai-edge/parakeet-tamil-kili
- Repositorio original: https://huggingface.co/shrirajh/parakeet-tamil-kili
- Commit referenciado: https://huggingface.co/shrirajh/parakeet-tamil-kili/tree/9601f5f6d330745ba308f77eb7021d65ae4a9ca9
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Write-up del autor original: https://shrirajh.github.io/parakeet-tamil-kili/
- Codigo del autor original (Apache-2.0): https://github.com/shrirajh/parakeet-tamil-kili
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
