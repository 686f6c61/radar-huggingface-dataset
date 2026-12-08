# proofbird/gector-bert-it

## Resumen

`gector-bert-it` es un modelo de corrección gramatical del italiano desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `dbmdz/bert-base-italian-xxl-cased` y exportado a ONNX en fp32. En lugar de reescribir el texto, predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o forma verbal) y aplica las ediciones de forma iterativa hasta cinco veces, lo que limita la corrección a cambios locales y evita paráfrasis.

El modelo forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina. La versión actual es la 2.3.0 (run `2026-12-04-0500`), con receta de entrenamiento de noviembre de 2026 que incorpora un segundo corpus oral además de Wikipedia y pares de entrenamiento dirigidos, con mayoritariamente un error por frase.

Es relevante para desarrolladores que necesitan corrección gramatical italiana de baja latencia, sin GPU ni claves de API, integrable en editores, correctores o asistentes de escritura que priorizan la privacidad y el procesamiento local. El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado GECToR y cabeza de detección de errores |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT italiano (`dbmdz/bert-base-italian-xxl-cased`, licencia MIT) sobre el que se montan dos cabezas, una de etiquetado con 1 921 etiquetas de edición y otra de detección de errores. La inferencia aplica las ediciones predichas y vuelve a etiquetar la frase hasta cinco iteraciones, de modo que solo se proponen cambios locales y nunca se parafrasea. La exportación es a ONNX en fp32 para ejecución en CPU.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia italiana (`wikimedia/wikipedia`, `20231101.it`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v8, sesiones anteriores a mayo de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se ajustaron cuando el "error" generado también era italiano correcto; además se añadieron 210 000 frases de plantilla y se reinyectaron frases reales con el error colocado exactamente donde el modelo necesita aprender el patrón. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Corrección de concordancia de género y número en artículos, adjetivos y participios, incluso a través de una cláusula.
- Concordancia sujeto-verbo en presente y pasado (`Gli infermieri controlla` → `controllano`, `La legge vietano` → `vieta`).
- Corrección de la persona de `essere` y `avere` (`Noi è stanchi` → `siamo`).
- Preposiciones articuladas (`di il` → `del`) y elisión (`lo amico` → `l'amico`, `una analisi` → `un'analisi`).
- Acentuación (`perche` → `perché`, `perchè` → `perché`, `e` → `è` cuando la frase lo requiere).
- Selección de `il`/`lo` e `i`/`gli` (`il studente` → `lo studente`).
- Plurales de palabras terminadas en `-co/-go/-ca/-ga`, palabras duplicadas y mayúscula inicial de frase.
- Errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un etiquetador de tokens especializado.

## Casos de uso

- Corrección en editores y procesadores de texto: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Asistentes de escritura con privacidad: al correr on-device, el texto del usuario nunca sale de la máquina, adecuado para entornos con requisitos de confidencialidad.
- Corrección de correos y mensajes en italiano: cubre concordancia, acentos y elisiones frecuentes en registro cotidiano, con latencia baja al no requerir GPU.
- Preprocesado de corpus italianos: limpieza de errores de concordancia y acentuación en textos generados o transcritos antes de indexarlos o analizarlos.
- Integración en pipelines de CI para documentación en italiano: validación automática de concordancias y acentos en ficheros Markdown o docs antes de publicar.
- Aplicaciones móviles y de escritorio: el tamaño de 1,4 GB y la exportación ONNX fp32 permiten empaquetar el modelo en apps que no pueden depender de la nube.
- Enseñanza de italiano como lengua extranjera: las sugerencias con posición y reemplazo permiten mostrar al estudiante exactamente qué cambiar y por qué.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no requiere GPU.
- El repositorio ocupa 1,4 GB (pesos en fp32), por lo que la memoria RAM necesaria para cargar el modelo es del orden de esa cifra.
- Cabe en cualquier equipo de consumo con suficiente RAM; no se especifican requisitos mínimos de GPU porque no las usa.
- Despliegue mediante ONNX Runtime; el quickstart usa las dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`.
- No se documentan latencia ni throughput concretos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| gector-bert-it | no disponible | no disponible | Apache 2.0 | ONNX, CPU |
| Alternativas GECToR para italiano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo corrige italiano; no admite otros idiomas.
- Al ser un etiquetador de ediciones locales, no reescribe ni parafrasea: no corrige problemas de estilo, estructura de frase ni coherencia discursiva.
- Entrenado únicamente con datos sintéticos generados por reglas, lo que puede dejar sin cubrir errores reales no contemplados por esas reglas.
- Riesgo de falsos positivos en construcciones que el italiano admite de ambas formas; el autor indica que las reglas se ajustaron para evitarlo, pero no se ofrecen métricas de precisión.
- No se documentan sesgos específicos ni evaluación sobre corpus reales anotados.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base `dbmdz/bert-base-italian-xxl-cased` (MIT).
- La versión debe fijarse con `revision="v2.3.0"` para reproducir el comportamiento de la app; versiones anteriores quedan disponibles bajo sus etiquetas.
- No se especifican límites de longitud de contexto ni comportamiento en textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-it
- Versión v2.3.0: https://huggingface.co/proofbird/gector-bert-it/tree/v2.3.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-it/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/dbmdz/bert-base-italian-xxl-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Proofbird: https://proofbird.app
