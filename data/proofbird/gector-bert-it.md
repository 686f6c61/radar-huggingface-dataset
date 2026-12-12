# proofbird/gector-bert-it

## Resumen

`gector-bert-it` es un modelo de corrección gramatical del italiano desarrollado por Proofbird, pensado para ejecutarse en local sobre CPU mediante ONNX. Se basa en la arquitectura GECToR, un etiquetador de secuencias que, en lugar de reescribir el texto, predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o modificar la forma verbal) y aplica esas ediciones de forma iterativa hasta cinco pasadas. El encoder subyacente es `dbmdz/bert-base-italian-xxl-cased`, sobre el que se montan una cabeza de etiquetado con 1 921 etiquetas de edición y una cabeza de detección de errores.

El modelo forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. La versión actual es la 2.3.1 (run `2026-12-04-0500`), con receta de noviembre de 2026 que incorpora un segundo corpus de habla junto a Wikipedia y pares de entrenamiento dirigidos, con mayoritariamente un error por frase.

Su relevancia radica en el despliegue on-device: sin clave de API ni GPU, un único fichero `quickstart.py` descarga el modelo y lo ejecuta con ONNX Runtime. El repositorio ocupa 1,4 GB y los pesos se distribuyen en fp32, lo que condiciona los requisitos de memoria pero simplifica la integración en aplicaciones de escritorio y extensiones de navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR (etiquetador de secuencias) sobre encoder BERT |
| Parámetros totales | no disponible (encoder base `bert-base-italian-xxl-cased`; el número exacto no se indica en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (exportación ONNX indicada); no se detallan otras variantes |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); el encoder base es MIT |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema GECToR: un encoder BERT (`dbmdz/bert-base-italian-xxl-cased`, con casing) al que se añaden una cabeza de etiquetado con 1 921 etiquetas de edición y una cabeza de detección de errores. El modelo no genera texto libre: para cada token predice una etiqueta (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas o cambiar la forma verbal); las ediciones se aplican y la frase se reetiqueta hasta cinco veces. El tagger solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia italiana (`wikimedia/wikipedia`, `20231101.it`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v8, sesiones anteriores a mayo de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, con mayoritariamente un error por frase independientemente de su longitud, y en torno al 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se modificó cuando el "error" generado también era italiano correcto (por ejemplo, `di applicazione` y `d'applicazione`); los acentos solo se eliminan de las 2 245 palabras de uso cotidiano contadas en las tres fuentes, nunca de nombres propios, y `la` solo pasa a `il` ante un sustantivo o adjetivo conocido. Los datos se verificaron para evitar contradicciones (las mismas palabras no pueden ser error en una frase y correctas en la siguiente) y se añadieron 210 000 frases de plantilla para reforzar patrones concretos.

## Capacidades

- Corrección de concordancia de género y número en artículos, adjetivos y participios, incluso a través de una subordinada.
- Concordancia sujeto-verbo en presente y pasado (`Gli infermieri controlla` → `controllano`, `La legge vietano` → `vieta`).
- Corrección de la persona de `essere` y `avere` (`Noi è stanchi` → `siamo`).
- Preposiciones articuladas (`di il` → `del`) y elisión (`lo amico` → `l'amico`, `una analisi` → `un'analisi`).
- Acentuación (`perche` → `perché`, `perchè` → `perché`, `e` → `è` cuando la frase lo requiere).
- Selección de `il`/`lo` e `i`/`gli` (`il studente` → `lo studente`).
- Plurales de palabras terminadas en `-co/-go/-ca/-ga`, palabras duplicadas y mayúscula inicial de frase.
- Errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Detección de un único error en frases largas con una fiabilidad similar a la de frases cortas.
- Salida con sugerencias posicionales: cada sugerencia incluye `start`, `length`, `original` y `replacement` sobre el texto del usuario, lo que permite subrayar y ofrecer la corrección.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un corrector gramatical especializado.

## Casos de uso

- Corrección en tiempo real en un editor de texto o procesador de textos: el modelo devuelve sugerencias con posición de carácter sobre el texto del usuario, lo que permite subrayar el error y ofrecer la corrección sin reescribir la frase completa.
- Extensión de navegador para revisión de escritos en italiano: al ejecutarse en ONNX Runtime sobre CPU y sin clave de API, puede empaquetarse en el cliente y funcionar en local, preservando la privacidad del texto.
- Aplicación de escritorio de asistencia a la escritura: la licencia Apache 2.0 y el formato ONNX facilitan la integración en aplicaciones nativas que no dispongan de GPU.
- Revisión de correos y mensajes profesionales en italiano: corrige concordancia, acentos y preposiciones articuladas, los errores más frecuentes en registro cotidiano y en primera y segunda persona, para los que el corpus de Europarl aporta cobertura.
- Preprocesado de corpus italianos: al ser un etiquetador que solo aplica ediciones locales y no parafrasea, puede usarse para normalizar texto antes de tareas posteriores (búsqueda, análisis) sin alterar el contenido semántico.
- Herramienta de evaluación de aprendices de italiano: las sugerencias posicionales (`start`, `length`, `original`, `replacement`) permiten registrar qué tipo de error comete el usuario y generar estadísticas de aprendizaje.
- Corrección de textos largos con errores aislados: el modelo detecta un único error en una frase larga con una fiabilidad comparable a la de una frase corta, lo que lo hace adecuado para párrafos extensos de registro enciclopédico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; el modelo se ejecuta en CPU con ONNX Runtime en fp32.
- Tamaño del repositorio: 1,4 GB, lo que da una idea del orden de memoria necesaria para cargar los pesos en fp32.
- GPU recomendadas: no se especifican; el diseño es on-device sobre CPU, sin GPU.
- ¿Cabe en GPU de consumo? No se indica; el caso de uso declarado es CPU, por lo que no se detalla compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia estructural, el modelo se apoya en `dbmdz/bert-base-italian-xxl-cased` (MIT) y sigue el esquema GECToR, pero no se ofrecen métricas frente a otros correctores gramaticales del italiano.

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| `proofbird/gector-bert-it` | no disponible | no disponible | Apache 2.0 | ONNX en CPU |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo corrige italiano; no soporta otros idiomas.
- El entrenamiento es exclusivamente sintético: los errores se generan con reglas escritas a mano, por lo que los patrones de error reales no cubiertos por esas reglas pueden pasar desapercibidos.
- Solo propone ediciones locales y nunca parafrasea; no corrige problemas de estilo, estructura oracional ni coherencia discursiva.
- El proceso iterativo se limita a cinco pasadas de reetiquetado, lo que puede dejar sin corregir errores que requieran más iteraciones.
- Riesgo de falsos positivos en construcciones que admiten varias formas correctas; el autor declara haber filtrado estos casos en las reglas, pero el riesgo persiste en usos no contemplados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa pública de su precisión frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `dbmdz/bert-base-italian-xxl-cased` es MIT, lo que conviene verificar en la distribución final.
- El repositorio ocupa 1,4 GB en fp32; en entornos con memoria muy limitada puede ser necesario aplicar cuantización, que no se documenta en la información disponible.
- La versión debe fijarse con `revision="v2.3.1"` para reproducir exactamente los ficheros que descarga la aplicación Proofbird; versiones anteriores permanecen disponibles bajo sus etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-it
- Versión fijada v2.3.1: https://huggingface.co/proofbird/gector-bert-it/tree/v2.3.1
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/dbmdz/bert-base-italian-xxl-cased
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Cuaderno de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-it/blob/main/quickstart.ipynb
