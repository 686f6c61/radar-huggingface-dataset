# proofbird/gector-bert-en

## Resumen

`gector-bert-en` es un modelo de corrección gramatical del inglés desarrollado por Proofbird, construido sobre `google-bert/bert-base-cased` y exportado a ONNX en precisión fp32 para ejecutarse en CPU. Implementa la formulación GECToR (sequence tagging para GEC): en lugar de reescribir la frase, predice por cada token una etiqueta de edición (mantener, borrar, reemplazar, insertar, cambiar mayúsculas, cambiar forma verbal) y aplica las ediciones de forma iterativa hasta cinco pasadas.

El modelo está pensado para inferencia on-device dentro de la aplicación de escritura Proofbird, y se publica para que cualquiera pueda auditar qué se ejecuta en su máquina. La versión documentada es la 2.5.0 (run `2026-12-14-1206`), con una receta de entrenamiento de noviembre de 2026 que añade un corpus de habla junto a Wikipedia y pares de entrenamiento dirigidos, mayoritariamente con un error por frase.

Su relevancia práctica es que ofrece corrección gramatical local, sin GPU ni clave de API, con un único archivo y ONNX Runtime, y devuelve sugerencias con posiciones de carácter sobre el texto del usuario, lo que facilita integrarlo en editores como subrayado y corrección inline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (sequence tagging estilo GECToR) |
| Parametros totales | no disponible (el modelo base es bert-base-cased, ~110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el enfoque GECToR: un tagger de secuencias que, para cada token de entrada, predice una etiqueta de edición entre un conjunto cerrado de operaciones (keep, delete, replace, append, cambio de mayúsculas, cambio de forma verbal). Las ediciones se aplican y la frase resultante se vuelve a etiquetar, hasta un máximo de cinco iteraciones. El tagger solo propone ediciones locales y nunca parafrasea.

Como base utiliza `google-bert/bert-base-cased`, afinada para la tarea de corrección gramatical. Los datos de entrenamiento incluyen `wikimedia/wikipedia` y, según la model card de la versión 2.5.0, un segundo corpus de habla junto a Wikipedia y pares de entrenamiento dirigidos, con predominio de un error por frase. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La exportación a ONNX en fp32 está orientada a ejecución en CPU.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con el sujeto alejado del verbo (`The results shows` → `show`).
- Corrección de formas verbales: participio tras `have`, participio usado por pasado simple, verbo tras auxiliar, `to` o `did`, `of` por `have`, y forma `-ing` tras preposición.
- Corrección de sustantivos y determinantes: `a`/`an`, plurales tras número, plurales irregulares, plural tras palabra singular, plural en sustantivos no contables, `much`/`many` y `few`/`little`, comparativos duplicados.
- Desambiguación de palabras homófonas o visualmente similares: `their`/`there`/`they're`, `your`/`you're`, `its`/`it's`, `then`/`than`, `to`/`too`, `were`/`where`, `no`/`know`, `weather`/`whether`.
- Corrección de erratas de una letra que forman otra palabra (`thing` → `think`, `form` → `from`).
- Restitución de apóstrofos en contracciones (`dont` → `don't`, `Im` → `I'm`, `cant` → `can't`).
- Corrección de pronombres en pares (`Tom and me` → `Tom and I`).
- Mayúsculas en días, meses e idiomas, y al inicio de frase.
- Eliminación de palabras duplicadas, incluso al inicio de frase.
- Errores de registro en preguntas e imperativos (`Does the machines work?` → `Do`).
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para integración en interfaces de edición.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un tagger especializado en GEC.

## Casos de uso

- Corrección inline en editores de texto y procesadores: el modelo devuelve `start`, `length`, `original` y `replacement` sobre el texto del usuario, lo que permite subrayar el error y ofrecer la corrección sin reescribir el documento.
- Asistentes de escritura on-device: al ejecutarse en ONNX Runtime sobre CPU, puede integrarse en aplicaciones de escritorio o móvil sin GPU ni conexión a red, manteniendo el texto del usuario en local.
- Revisión de textos académicos o profesionales en inglés: corrige concordancia, formas verbales y determinantes en frases largas, y detecta errores aislados en frases extensas con una tasa similar a la de frases cortas.
- Preprocesado de corpus para NLP: limpieza gramatical de texto generado por usuarios antes de alimentar pipelines de análisis, clasificación o búsqueda.
- Herramientas de feedback para estudiantes de inglés: generación de sugerencias localizadas por token que explican qué cambiar y por qué, sin parafrasear la producción del alumno.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detección y corrección automática de errores frecuentes (`their`/`there`, contracciones sin apóstrofo, plurales irregulares) antes de publicar.
- Integración en pipelines de CI/CD de documentación: corrección automática de README, changelogs y documentación en inglés sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX en fp32 específicamente para ejecutarse en CPU; no requiere GPU.
- VRAM estimada: no aplica en el modo previsto (CPU); no se dispone de cifras de memoria para ejecución en GPU.
- GPU recomendadas: no disponibles; el diseño on-device no las requiere.
- Cabe en consumer GPU: sí, por tamaño del modelo base (~110 M de parámetros), aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del repositorio), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-en` | no disponible (~110 M, base BERT) | no disponible | GECToR sequence tagging, ONNX CPU | Apache 2.0 | Hugging Face |
| GECToR original (grammarly) | no disponible | no disponible | GECToR sequence tagging | no disponible | Repositorio de investigación |
| Modelos GEC basados en seq2seq (p. ej. T5) | no disponible | no disponible | Reescritura generativa | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo corrige inglés; no soporta otros idiomas.
- No parafrasea ni reescribe: solo propone ediciones locales, por lo que no corrige problemas de estilo, estructura o coherencia global.
- Deja la ortografía británica/americana al corrector ortográfico (`colour`/`color`, `organise`/`organize` no se tocan).
- El proceso iterativo está limitado a cinco pasadas de etiquetado; errores que requieran más ediciones encadenadas podrían no resolverse.
- Riesgo de falsos positivos en construcciones válidas, mitigado parcialmente por "guards" (por ejemplo, sustantivos colectivos que admiten verbo plural en inglés británico), pero no eliminado.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento comparativo no está verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos completos antes de producción.
- Al ser un modelo on-device pensado para una aplicación concreta, la versión activa se gestiona por tags (`v2.5.0`); fijar la revisión es recomendable para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Tag v2.5.0: https://huggingface.co/proofbird/gector-bert-en/tree/v2.5.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
