# proofbird/gector-bert-en

## Resumen
`gector-bert-en` es un modelo de corrección gramatical en inglés desarrollado por Proofbird, un asistente de escritura. Se trata de un etiquetador de secuencias al estilo GECToR que predice ediciones token a token (mantener, eliminar, reemplazar, añadir, cambiar mayúsculas o forma verbal) y no reescribe ni parafrasea el texto. Está construido sobre `google-bert/bert-base-cased` y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace adecuado para escenarios on-device.

La versión publicada es la 2.5.1 (run `2026-12-14-1206`, tag `v2.5.1`), que corresponde a una receta de entrenamiento de noviembre de 2026 con un segundo corpus de habla junto a Wikipedia, pares de entrenamiento dirigidos y mayoritariamente un error por frase. El modelo se entrena sobre `wikimedia/wikipedia` y está pensado para integrarse en el asistente Proofbird, pero se publica para inspección de quien lo ejecute localmente.

Su relevancia radica en ofrecer corrección gramatical de bajo coste computacional, sin GPU y con sugerencias anotadas con posición de carácter en el texto del usuario, lo que facilita construir interfaces de subrayado y corrección interactiva. El repositorio ocupa 1,7 GB y cuenta con 858 descargas y 1 like en el momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR-style sequence tagger sobre BERT base (transformer encoder), exportado a ONNX fp32 |
| Parámetros totales | no disponible (modelo base: `google-bert/bert-base-cased`, ~110M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el export publicado es fp32; el tag indica `base_model:quantized:google-bert/bert-base-cased`) |
| Idiomas soportados | inglés (variantes americana y británica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento
El modelo sigue el enfoque GECToR: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas o cambiar la forma verbal). Las ediciones se aplican y la frase se vuelve a etiquetar hasta un máximo de cinco iteraciones. Se trata de un modelo de clasificación por token (`token-classification`) construido sobre BERT base cased y exportado a ONNX en fp32 para ejecución en CPU.

La receta de entrenamiento de noviembre de 2026 incorpora un segundo corpus de habla junto a Wikipedia, pares de entrenamiento dirigidos y una distribución mayoritariamente de un error por frase. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está diseñado para dejar el spelling al corrector ortográfico y con guards específicos que permiten mantener formas británicas en sustantivos colectivos (`The team are playing`, `The government have announced`).

## Capacidades
- Concordancia sujeto-verbo, incluso con el sujeto alejado del verbo (`The results shows` → `show`; `CIA activities against detainees was legally declared` → `were`).
- Formas verbales: participio tras `have` (`have went` → `have gone`), participio escrito en lugar de pasado simple (`I seen him` → `saw`), verbo tras auxiliar, `to` o `did` (`She can goes` → `go`), `of` por `have` (`should of told` → `should have`) y forma `-ing` tras preposición (`without say` → `saying`).
- Sustantivos y determinantes: `a`/`an`, plurales tras número (`two touchdown` → `touchdowns`), plurales irregulares (`mouses` → `mice`, `knifes` → `knives`), plurales indebidos (`a books` → `a book`, `Every students` → `student`), plurales sobre sustantivos no contables (`informations` → `information`), `much`/`many` y `few`/`little`, y comparativos duplicados (`more better` → `better`).
- Palabras homófonas o visualmente parecidas: `their`/`there`/`they're`, `your`/`you're`/`you`, `its`/`it's`/`it`, `then`/`than`, `to`/`too`, `were`/`where`, `weather`/`whether`, slips de una letra (`I thing` → `I think`, `form Italy` → `from`).
- Contracciones sin apóstrofo (`I dont` → `don't`, `Im` → `I'm`, `I cant` → `can't`).
- Pronombres en pares (`Tom and me went` → `Tom and I`, `between you and I` → `me`).
- Mayúsculas en días, meses e idiomas (`on monday` → `Monday`, `born in april` → `April`, `english` → `English`) y al inicio de frase.
- Eliminación de palabras duplicadas, incluso al inicio de frase (`The the cat` → `The cat`).
- Errores de registro en preguntas e imperativos (`Does the machines work?` → `Do`, `Opens the window` → `Open`).
- Funciona en texto sin punto final y detecta un error único en frases largas con frecuencia similar a frases cortas.
- No soporta tool calling ni agentes; es un etiquetador ligero de corrección local.

## Casos de uso
- Asistente de escritura on-device: integrar el modelo en una app de escritorio o navegador para subrayar errores y ofrecer reemplazos con posición de carácter (`start`, `length`) sin enviar texto a la nube.
- Corrección en editores y formularios web: aplicar corrección gramatical ligera en clientes con CPU, sin GPU ni API key, usando ONNX Runtime.
- Revisión de textos en inglés en pipelines de publicación: corregir concordancia, formas verbales y determinantes antes de pasar el texto a un corrector ortográfico o a un revisor humano.
- Procesamiento de contenido generado por usuarios: filtrar errores frecuentes (homófonos, contracciones, plurales) en comentarios o reseñas en inglés.
- Generación de sugerencias explicables: usar las sugerencias con `original` y `replacement` para construir interfaces de diff o para registrar métricas de calidad textual.
- Detección de errores en textos de estudiantes: marcar errores típicos de aprendizaje de inglés (formas verbales, plurales, pronombres) para feedback educativo.
- Preprocesado antes de modelos grandes: limpiar errores locales en prompts o corpus antes de alimentar modelos de lenguaje, reduciendo ruido sin reescribir contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Modelo base BERT base (~110M parámetros) exportado a ONNX fp32; el repositorio ocupa 1,7 GB.
- Inferencia en CPU: ONNX Runtime ejecuta el modelo sin GPU; no se especifican cifras de latencia ni throughput.
- GPU recomendadas: no disponible; al estar pensado para CPU, no requiere GPU dedicada.
- Cabe en GPU consumer y en CPU convencional; no se indican modelos concretos.
- Opciones de despliegue: ONNX Runtime (según el quickstart); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-en` | no disponible (~110M base) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, ONNX |
| Otros GECToR sobre BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- No reescribe ni parafrasea: solo propone ediciones locales token a token; puede no captar errores que requieran reformulación global.
- No corrige ortografía (`colour`/`color`, `organise`/`organize`, `theatre`/`theater` se dejan intactas), dejando esa tarea al spell checker.
- Está entrenado principalmente con un error por frase; puede tener menor cobertura en textos con múltiples errores simultáneos.
- Solo inglés; no cubre otros idiomas.
- No se han publicado benchmarks que permitan estimar precisión, recall o tasas de falsos positivos.
- Riesgo de alucinación no aplica como en modelos generativos, pero sí existe riesgo de ediciones incorrectas en contextos ambiguos; se recomienda validación humana.
- Licencia apache-2.0 permitida para uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base `google-bert/bert-base-cased`.
- En producción conviene fijar la revisión (`revision="v2.5.1"`) para evitar cambios inesperados de pesos o guards.

## Enlaces
- Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Tag de versión: https://huggingface.co/proofbird/gector-bert-en/tree/v2.5.1
- Web de Proofbird: https://proofbird.app
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
