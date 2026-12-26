# ruaccent/accentuator-v2

## Resumen

RUAccent v2 es un conjunto de pesos ONNX para la acentuacion automatica del ruso, desarrollado por el proyecto ruaccent (Den4ikAI). Resuelve dos tareas relacionadas: colocar el acento lexico en palabras ordinarias (incluida la letra «ё») y desambiguar homografos, es decir, palabras con la misma grafia pero distinto acento segun el contexto (por ejemplo, «замок» como cerradura o como castillo). El codigo de inferencia vive en el paquete `ruaccent` (`ruaccent.v2`) y solo requiere `numpy`, `onnxruntime` y `razdel`, sin PyTorch ni `transformers`.

El repositorio distribuye cinco modelos en formato ONNX fp32: tres modelos de homografos (small de 6 capas y 27,7 M de parametros, medium de 12 capas destilado y large de 22 capas, el modelo profesor) y dos modelos de acento y «ё» a nivel de caracter (small y big). Se ofrecen cuatro niveles de carga (`small`, `medium`, `cascade` y `large`) con un compromiso explicito entre latencia, memoria y precision: desde 3,7 ms por frase en un hilo con `small` hasta 41,6 ms con `large`, medidos sobre prosa de libro en un AMD Ryzen 7 5800X.

Su relevancia actual radica en que la acentuacion correcta es un paso previo critico para sintesis de voz (TTS) en ruso y para textos pedagogicos, y v2 mejora de forma sustancial a los modelos anteriores de la misma familia (RUAccent 1.6 `turbo3.1`) y a Silero 1.5 tanto en precision de homografos como en velocidad, manteniendo una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales tipo transformer en formato ONNX (modelos de caracter para acento/«ё» y modelos de desambiguacion de homografos por contexto); numero de capas variable por tier (6, 12 y 22) |
| Parametros totales | 27,7 M en el modelo de homografos `small` (6 capas); el resto de tiers no publica el conteo exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados son ONNX fp32) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32); diccionario opcional en `accents.json.gz` |
| Tamano del repositorio | 0,9 GB |
| Tamano de descarga por tier | `small` ~145 MB; `medium` ~170 MB; `cascade` ~770 MB; `large` ~630 MB |
| Memoria RAM (RSS) | `small` ~0,30 GB; `medium` ~0,34 GB; `cascade` ~1,40 GB; `large` ~1,20 GB |
| Latencia media por frase (1 / 4 hilos) | `small` 3,7 / 1,8 ms; `medium` 6,4 / 3,1 ms; `cascade` 13,6 / 6,8 ms; `large` 41,6 / 16,7 ms |
| Libreria | `ruaccent` (inferencia en `ruaccent.v2`) |
| Dependencias | `numpy`, `onnxruntime`, `razdel` |

## Arquitectura y entrenamiento

El sistema combina dos componentes. En primer lugar, un modelo de acento y «ё» a nivel de caracter (`stress_small` y `stress_big`) que asigna el acento a palabras ordinarias. En segundo lugar, un modelo de desambiguacion de homografos que tiene en cuenta el contexto para elegir la lectura correcta entre las posibles: `homograph_small` (6 capas, 27,7 M de parametros), `homograph_medium` (12 capas, obtenido por destilacion) y `homograph_large` (22 capas, modelo profesor). La modalidad `cascade` ejecuta primero `small` y deriva a `large` las predicciones con probabilidad inferior a 0,9 (`τ=0.9`), lo que permite acercarse a la precision de `large` con un coste intermedio.

Todos los pesos se distribuyen en ONNX fp32 y la inferencia no depende de PyTorch ni de `transformers`. Se ofrece ademas un diccionario opcional de lectura unica (`accents.json.gz`, 3,37 M de formas, ~20 MB) que solo se descarga cuando se activa `use_dictionary=True`. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos figuran como no disponibles. Si se publican calibracion (ECE en 15 bins) y evaluaciones sobre conjuntos privados y sobre el benchmark abierto `inkoziev/HomographResolutionEval`.

## Capacidades

- Acentuacion automatica de palabras ordinarias en ruso, incluida la colocacion de la letra «ё» (precision de «ё» de hasta 99,7 % en `large`).
- Desambiguacion contextual de homografos con precision de hasta 95,0 % en `large` y 93,2 % en `small`.
- Procesamiento por lotes de frases completas mediante `process_all`, con salida en texto acentuado (por ejemplo, `'На вор+отах вис+ел зам+ок.'`).
- Ejecucion exclusivamente en CPU con ONNX Runtime, sin GPU ni frameworks pesados; latencias de milisegundos por frase.
- Cuatro modos de calidad/latencia seleccionables (`small`, `medium`, `cascade`, `large`).
- Diccionario opcional de lectura unica para reforzar la cobertura de formas conocidas.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni conversacion multi-turno.
- Soporte multilingue limitado al ruso.
- Confianza calibrada por prediccion (ECE de 0,24 % a 1,23 % segun componente), util para umbrales de derivacion en modo cascada.

## Casos de uso

- Sintesis de voz (TTS) en ruso: la acentuacion correcta es un paso previo critico para la prosodia; RUAccent v2 `small` ofrece 3,7 ms por frase y 93,2 % de precision en homografos, adecuado para pipelines en tiempo real.
- Produccion de audiolibros: la evaluacion ciega sobre cuatro libros da un 95,9 % de frases sin errores con `large`; el modo `cascade` ofrece un equilibrio razonable de calidad y coste computacional.
- Herramientas de aprendizaje de ruso: generacion de textos acentuados para estudiantes, con la variante `large` para maximizar la exactitud en homografos y el tratamiento de «ё».
- Normalizacion de texto previa a pipelines de voz en asistentes o locuciones: integracion en el paquete `ruaccent` sin dependencias de PyTorch, lo que simplifica el despliegue en entornos ligeros.
- Procesamiento editorial o lexicografico: acentuacion de corpus, diccionarios y materiales didacticos con el diccionario opcional de 3,37 M de formas para cubrir formas conocidas.
- Sistemas de lectura asistida y accesibilidad: conversion de texto ruso a version acentuada en tiempo de ejecucion con coste de memoria inferior a 0,35 GB en `small`/`medium`.
- Evaluacion y derivacion por umbrales: el modo `cascade` con `τ=0.9` permite derivar a `large` solo los casos inciertos, util para controlar el coste en servidores CPU compartidos.

## Benchmarks y rendimiento

Homografos (51.308 ocurrencias de 1.903 homografos) y benchmark abierto `inkoziev/HomographResolutionEval`:

| Modelo | Precision | «ё» real | «ё» sint. | Macro-F1 | Koziev HRE |
|---|---:|---:|---:|---:|---:|
| v2 `large` | 95,0 ± 0,2 | 94,0 ± 1,6 | 96,2 ± 0,8 | 92,8 | 95,1 ± 1,1 |
| v2 `cascade` (τ=0,9) | 94,8 ± 0,2 | 93,2 ± 1,7 | 95,9 ± 0,8 | 92,6 | no disponible |
| v2 `medium` | 94,0 ± 0,2 | 93,2 ± 1,7 | 94,5 ± 0,9 | 91,1 | 94,1 ± 1,2 |
| v2 `small` | 93,2 ± 0,2 | 91,6 ± 1,9 | 93,2 ± 1,0 | 90,0 | 92,9 ± 1,3 |
| RUAccent 1.6 `turbo3.1` | 91,1 ± 0,2 | 72,1 ± 3,1 | 66,1 ± 1,9 | 84,7 | 90,0 ± 1,5 |
| Silero 1.5 | 86,6 ± 0,3 | 85,1 ± 2,5 | 80,1 ± 1,6 | 81,8 | ~82,0 ± 1,9 |

Palabras ordinarias y OOV real (21.250 formas retenidas por lema y 1.823 formas fuera de vocabulario extraidas de audio):

| Modelo | Acento | «ё» | OOV real |
|---|---:|---:|---:|
| v2 `cascade` | 97,9 ± 0,2 | no disponible | 93,9 ± 1,1 |
| v2 `large` | 97,8 ± 0,2 | 99,7 | 93,3 ± 1,2 |
| v2 `small` / `medium` | 97,1 ± 0,2 | 99,6 | 91,4 ± 1,3 |
| Silero 1.5 | 96,7 ± 0,2 | 98,2 | 77,1 ± 1,9 |
| RUAccent 1.6 | 95,9 ± 0,3 | no disponible | 87,7 ± 1,5 |

Evaluacion ciega en audiolibros (cuatro libros, 665 ocurrencias de homografos, 417 frases):

| Modelo | Precision en homografos | Frases sin errores |
|---|---:|---:|
| v2 `large` | 97,1 ± 1,3 % | 95,9 ± 1,9 % |
| v2 `small` | 96,2 ± 1,5 % | 94,2 ± 2,3 % |
| v2 `medium` | 95,5 ± 1,6 % | 93,0 ± 2,5 % |
| RUAccent 1.6 `turbo3.1` | 94,0 ± 1,8 % | 90,6 ± 2,8 % |
| Silero 1.5 | 89,9 ± 2,3 % | 84,2 ± 3,5 % |

Calibracion (ECE en 15 bins): homografos 0,94 % (`small`), 0,78 % (`medium`), 1,23 % (`large`); palabras ordinarias 0,41 % (`small`) y 0,24 % (`large`). Los conjuntos de test son privados y no se publican.

## Requisitos de hardware

- VRAM: no aplica; los pesos son ONNX fp32 y se ejecutan en CPU. La memoria necesaria es RAM del sistema.
- RAM (RSS): ~0,30 GB con `small`, ~0,34 GB con `medium`, ~1,20 GB con `large` y ~1,40 GB con `cascade`.
- GPU recomendadas: no se requiere GPU; el modelo esta disenado para CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: no aplica (inferencia en CPU); cabe en cualquier equipo con 1,5 GB de RAM libre en el peor caso.
- Opciones de despliegue: paquete `ruaccent` con `onnxruntime` y `razdel`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de pesos GGUF).
- Latencia media por frase (1 / 4 hilos, AMD Ryzen 7 5800X, onnxruntime 1.22.0, fp32): `small` 3,7 / 1,8 ms; `medium` 6,4 / 3,1 ms; `cascade` 13,6 / 6,8 ms; `large` 41,6 / 16,7 ms. Como referencia en la misma maquina, Silero 1.5 obtiene 2,7 / 2,4 ms y RUAccent 1.6 `turbo3.1` es unas 20 veces mas lento que `v2 small`.
- Throughput: no disponible como cifra explicita, aunque puede estimarse a partir de la latencia media por frase.

## Comparativa con modelos similares

| Modelo | Precision en homografos | Acento en palabras ordinarias | OOV real | Licencia | Velocidad (1 hilo) |
|---|---:|---:|---:|---|---:|
| RUAccent v2 `small` | 93,2 % | 97,1 % | 91,4 % | MIT | 3,7 ms |
| RUAccent v2 `large` | 95,0 % | 97,8 % | 93,3 % | MIT | 41,6 ms |
| RUAccent 1.6 `turbo3.1` | 91,1 % | 95,9 % | 87,7 % | no disponible | ~20× mas lento que v2 `small` |
| Silero 1.5 | 86,6 % | 96,7 % | 77,1 % | no disponible | 2,7 ms |

RUAccent v2 supera a RUAccent 1.6 y a Silero 1.5 en precision de homografos, tratamiento de «ё» y OOV real; Silero 1.5 es algo mas rapido que `v2 small` pero con precision notablemente inferior. La licencia MIT de RUAccent v2 es una ventaja frente a alternativas cuya licencia no consta en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidad multilingue.
- No es un modelo generativo ni de chat: no dispone de tool calling, agentes, razonamiento multi-paso ni vision.
- Los conjuntos de test de los benchmarks son privados y no se publican, lo que dificulta la reproduccion independiente.
- Precision no perfecta: incluso `large` queda en 95,0 % en homografos; los errores residuales son relevantes en aplicaciones sensibles.
- El diccionario de lectura unica es opcional y su cobertura no evita el tratamiento de formas OOV (93,9 % de acierto en `cascade`).
- No se detallan datos de entrenamiento, sesgos ni posibles sesgos de dominio; la evaluacion se centra en prosa de libro y audiolibros.
- La licencia es MIT, permisiva para uso comercial, pero la informacion no detalla condiciones adicionales de atribucion o redistribucion.
- El repositorio ocupa 0,9 GB, aunque cada tier individual es mas ligero; es necesario seleccionar el tier adecuado para controlar memoria y latencia.
- La libreria recomendada es `ruaccent` (`ruaccent.v2`); no se documenta integracion directa con servidores de inferencia estandar como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruaccent/accentuator-v2
- Demo online: https://huggingface.co/spaces/ruaccent/ruaccent-demo
- Codigo y documentacion: https://github.com/Den4ikAI/ruaccent
- Pesos legados 1.x: https://huggingface.co/ruaccent/accentuator
- Benchmark abierto de homografos: `inkoziev/HomographResolutionEval`
- Informe tecnico: pendiente (no disponible)
