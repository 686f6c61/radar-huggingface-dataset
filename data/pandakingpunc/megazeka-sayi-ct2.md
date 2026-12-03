# pandakingpunc/megazeka-sayi-ct2

## Resumen
Megazeka-Sayı v3.0 CTranslate2 (int8) es una version optimizada del modelo `pandakingpunc/megazeka-sayi-byt5-tr-itn`, desarrollado por el usuario pandakingpunc. No es un modelo generativo de proposito general, sino un modelo especializado de normalizacion inversa de texto (ITN, inverse text normalization) para turco: convierte numeros escritos con palabras en cifras, preservando el resto de la frase. Por ejemplo, transforma "toplam bin iki yuz elli lira" en "toplam 1.250 TL" y "saat on dort otuzda" en "saat 14.30'da", sin tocar palabras que no son numeros como "yemegi yedi" u "ona soyledim".

El modelo se construye sobre `google/byt5-base` (arquitectura ByT5, encoder-decoder byte a byte), al que se le aplico un adaptador LoRA de la version v3.0 y se fusiono con PEFT `merge_and_unload`. Posteriormente se convirtio a CTranslate2 en precision int8, lo que permite ejecucion en CPU sin PyTorch y reduce el peso a 583 MB. Su relevancia actual radica en su uso como postprocesador de salidas ASR en turco, donde los transcriptores suelen devolver numeros en palabras y se necesita un formato legible y estructurado.

La version CTranslate2 mantiene una equivalencia casi total con el modelo PyTorch original: en una evaluacion de 581 frases, 576 (99,1 %) coinciden de forma exacta con la salida protegida del modelo original. Esta disenado para integrarse en la aplicacion de escritorio Megazeka-Asistan, aunque puede usarse de forma independiente mediante la libreria ctranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder transformer byte a byte) |
| Parametros totales | no disponible (derivado de google/byt5-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (modelo); Apache-2.0 (base google/byt5-base) |
| Formato de pesos | CTranslate2 (int8), 583 MB |

## Arquitectura y entrenamiento
El modelo se basa en ByT5, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de subpalabras, eliminando la necesidad de un tokenizador especifico. Sobre `google/byt5-base` se entreno un adaptador LoRA (version v3.0) para la tarea de normalizacion inversa de numeros en turco. Ese adaptador se fusiono con el modelo base mediante `merge_and_unload` de PEFT y el resultado se convirtio a CTranslate2 con pesos int8.

La innovacion principal no esta en la arquitectura sino en el pipeline de despliegue: la conversion a CTranslate2 int8 permite inferencia sin PyTorch y en CPU, con un rendimiento de 165 ms por frase en modo por lotes y aproximadamente 780 ms por frase individual. Ademas, el modelo se acompana de un filtro de proteccion que restringe los cambios unicamente a palabras numericas, evitando alteraciones en el resto del texto. El script de conversion esta disponible en el repositorio del autor (`araclar/sayi_ct2.py`).

## Capacidades
- Normalizacion inversa de texto (ITN) en turco: conversion de numeros escritos con palabras a cifras.
- Preservacion de palabras no numericas mediante filtro de proteccion (por ejemplo, "yemegi yedi" no se modifica).
- Manejo de expresiones monetarias, horarias y porcentajes ("yuzde on iki bucuk indirim").
- Procesamiento byte a byte (ByT5), sin tokenizador adicional.
- Inferencia en CPU sin PyTorch gracias a CTranslate2 int8.
- Integracion con pipelines ASR como postprocesador de transcripciones.
- No soporta tool calling, agentes, vision ni audio de forma nativa.
- No es un modelo multilingue: solo turco.

## Casos de uso
- Postprocesado de transcripciones ASR en turco: tras un sistema de reconocimiento de voz, el modelo convierte cifras dictadas en palabras a formato numerico legible, mejorando la calidad del texto final.
- Generacion de subtitulos y actas: en pipelines de subtitulado automatico, normaliza horas, importes y cantidades para que los subtitulos sean consistentes y legibles.
- Procesamiento de documentos financieros: conversion de importes dictados o transcritos ("bin iki yuz elli lira") a formato contable ("1.250 TL") en flujos de digitalizacion.
- Asistentes de voz en turco: integracion en asistentes conversacionales para interpretar y formatear cantidades, horarios y porcentajes pronunciados por el usuario.
- Normalizacion en sistemas de atencion al cliente: limpieza de transcripciones de llamadas para su analisis posterior, garantizando que las cifras queden en formato estructurado.
- Preprocesado para motores de busqueda o analitica: conversion de numeros en palabras a cifras para facilitar consultas y agregaciones sobre texto transcrito.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con int8 y sin PyTorch, es adecuado para servidores modestos o aplicaciones de escritorio como Megazeka-Asistan.

## Benchmarks y rendimiento
La model card proporciona datos de equivalencia con el modelo PyTorch original, no benchmarks estandar de NLP:

| Metrica | Resultado |
|---|---|
| Equivalencia exacta con PyTorch (581 frases) | 576/581 (99,1 %) |
| Frases donde CT2 es mas preciso | 3 de las 5 discrepancias |
| Frases donde PyTorch es mas preciso | 1 de las 5 discrepancias |
| Frases incompletas | 1 de las 5 discrepancias |
| Latencia por lotes (CPU int8) | 165 ms/frase |
| Latencia individual (CPU int8) | ~780 ms/frase |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en modo CPU; el modelo pesa 583 MB en int8 y puede ejecutarse en RAM.
- GPU recomendadas: no especificadas; el modelo esta optimizado para CPU con CTranslate2.
- Cabe en GPU consumer: si, dado su tamano reducido (583 MB), aunque el autor lo orienta a CPU.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator`) con `device="cpu"` y `compute_type="int8"`.
- Latencia y throughput: 165 ms por frase en modo por lotes y aproximadamente 780 ms por frase individual en CPU int8.
- No requiere PyTorch para la inferencia.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables de ITN en turco en la documentacion proporcionada. Como referencia, el modelo base `google/byt5-base` es un modelo generico byte a byte de mayor tamano y sin especializacion en ITN, pero no se dispone de datos comparativos de rendimiento en esta tarea.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Megazeka-Sayı CT2 | no disponible (derivado de byt5-base) | no disponible | MIT | ITN turco |
| google/byt5-base | no disponible | no disponible | Apache-2.0 | Generico byte a byte |
| Megazeka-Sayı PyTorch | no disponible | no disponible | MIT | ITN turco |

## Limitaciones y advertencias
- Modelo especializado exclusivamente en turco; no soporta otros idiomas.
- No es un modelo de proposito general: no sirve para generacion de texto libre, codigo, matematicas ni razonamiento.
- Depende de un filtro de proteccion externo para evitar modificaciones indebidas; su uso sin el filtro puede degradar la calidad.
- Riesgo de errores en frases ambiguas donde una palabra numerica tambien puede tener otro significado.
- La equivalencia con el modelo PyTorch no es total (99,1 %), por lo que pueden aparecer discrepancias en casos limite.
- Licencia MIT para el modelo, pero el modelo base `google/byt5-base` es Apache-2.0; conviene revisar ambas condiciones para uso comercial.
- No se han publicado benchmarks estandar ni evaluaciones independientes.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/pandakingpunc/megazeka-sayi-ct2
- Modelo base PyTorch: https://huggingface.co/pandakingpunc/megazeka-sayi-byt5-tr-itn
- Repositorio Megazeka-Asistan: https://github.com/pandakingpunc/megazeka-asistan
- Script de conversion CT2: https://github.com/pandakingpunc/megazeka-asistan/blob/main/araclar/sayi_ct2.py
- Informe de equivalencia: https://github.com/pandakingpunc/megazeka-asistan/blob/main/reports/sayi-ct2-esdegerlik.md
- Codigo de filtro e inferencia: https://github.com/pandakingpunc/megazeka-asistan/tree/main/megazeka_asistan/sayi
