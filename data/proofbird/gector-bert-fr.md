# proofbird/gector-bert-fr

## Resumen

`gector-bert-fr` es un modelo de corrección gramatical del francés basado en la arquitectura GECToR (sequence tagging) y construido sobre el encoder `Geotrend/bert-base-fr-cased`. Lo publica el proyecto Proofbird, una herramienta de asistencia a la escritura, y se distribuye en formato ONNX (fp32) para ejecutarse en CPU sin GPU ni clave de API. Su propósito es corregir errores locales de gramática y ortografía del francés mediante etiquetas de edición token a token, sin reescribir ni parafrasear el texto.

La versión actual es la 2.2.0 (run `2026-12-15-0742`, etiqueta `v2.2.0`), que corresponde a una receta de entrenamiento de noviembre de 2026 con un segundo corpus hablado junto a Wikipedia y pares de entrenamiento dirigidos, en su mayoría con un error por frase. El modelo está pensado para integración on-device en editores y asistentes de escritura, y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina.

Es relevante porque ofrece una alternativa ligera y auditable a los correctores basados en modelos generativos: no alucina contenido nuevo, propone ediciones concretas con posición de carácter y reemplazo, y funciona en CPU con un único archivo ONNX más el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GECToR (sequence tagger sobre encoder BERT base, token-classification) |
| Parametros totales | no disponible (base: BERT-base, del orden de 110 M, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportación ONNX indicada en la model card); no se detallan otras |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 2,1 GB; incluye `quickstart.py` y tokenizador) |

## Arquitectura y entrenamiento

El modelo sigue el esquema GECToR: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas, cambiar terminación, restaurar acento) y las ediciones se aplican de forma iterativa, reetiquetando la frase hasta un máximo de cinco pasos. El tagger solo propone ediciones locales; nunca parafrasea. El backbone es `Geotrend/bert-base-fr-cased`, un BERT base en francés con distinción de mayúsculas.

El entrenamiento se apoya en el dataset `wikimedia/wikipedia` y, según la model card, en un segundo corpus hablado incorporado en la receta de noviembre de 2026, además de pares de entrenamiento dirigidos con mayoritariamente un error por frase. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (en un tagger de este tipo no serían el mecanismo habitual). La innovación técnica destacable es la exportación a ONNX fp32 para inferencia en CPU y la exposición de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, lo que facilita la integración en interfaces de edición.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con sujeto nominal alejado del verbo y en tiempos pasados.
- Corrección de la persona verbal tras pronombre (`Je peut` → `peux`, `Nous est arrivés` → `sommes`), incluidos imparfait, futur y conditionnel.
- Distinción entre `-er`, `-é` y `-ez`, y corrección del conditionnel tras `si`.
- Concordancia de género y número en adjetivos y participios, incluidos femeninos irregulares.
- Corrección de determinantes y palabras funcionales: artículos, posesivos, `ce`/`cet`/`cette`, `tout`/`tous`, `aucun`/`aucune`, `quel`/`quelle`, `leur`/`leurs`, preposiciones contractas y número del sustantivo.
- Elisión (`le arbre` → `l'arbre`, `Si il` → `S'il`) y acentos faltantes o incorrectos.
- Corrección de homófonos (`a`/`à`, `ou`/`où`, `et`/`est`, `on`/`ont`, `sa`/`ça`, `ce`/`se`, `c'est`/`s'est`, `peu`/`peut`, `mes`/`mais`, `quand`/`quant`) y de una lista de palabras de sonido similar (`pris`/`prix`, `foi`/`fois`, `tant`/`temps`).
- Salida estructurada de sugerencias con posición de carácter, texto original y reemplazo, apta para subrayado y aplicación selectiva en un editor.
- No dispone de tool calling, function calling, modo agente ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Corrección ortográfica y gramatical en editores de texto y procesadores de documentos: el modelo devuelve sugerencias con `start`, `length`, `original` y `replacement`, de modo que la interfaz puede subrayar el error y ofrecer el reemplazo sin reescribir el resto de la frase.
- Asistentes de escritura on-device: al ejecutarse en CPU con ONNX Runtime, puede integrarse en aplicaciones de escritorio o móviles donde no hay GPU ni conexión a un servicio en la nube, manteniendo el texto del usuario en local.
- Revisión de textos administrativos y periodísticos en francés: cubre concordancias, elisiones, acentos y homófonos frecuentes en documentos formales, con ediciones locales y trazables que un revisor humano puede aceptar o rechazar.
- Corrección de publicaciones y comentarios en plataformas: al ser un tagger que no parafrasea, es adecuado para sugerir arreglos puntuales en textos breves generados por usuarios sin alterar su estilo.
- Herramientas de aprendizaje de francés: las sugerencias explican implícitamente el error (por ejemplo, `sont` → `est` o `content` → `contente`), lo que permite mostrar al estudiante la corrección concreta y su posición en la frase.
- Preprocesado de corpus franceses: puede aplicarse por lotes para normalizar acentos, elisiones y homófonos antes de tareas posteriores de análisis o indexación, siempre que solo se requieran correcciones locales.
- Integración en pipelines de control de calidad editorial: combinado con reglas propias, sirve como primera pasada automática sobre borradores, dejando las sugerencias para validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y la model card indica explícitamente que se ejecuta en CPU sin GPU ni clave de API.
- VRAM estimada: no aplica para ejecución en CPU; no se proporciona estimación de VRAM para GPU en la información disponible.
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Cabe en consumer GPU: no disponible (no se documenta despliegue en GPU).
- Opciones de despliegue: ONNX Runtime (dependencias indicadas: `onnxruntime`, `tokenizers`, `huggingface_hub`); se incluye `quickstart.py` para descarga y ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-fr` | no disponible (base BERT-base) | no disponible | GECToR sequence tagging, ONNX CPU | Apache 2.0 | Hugging Face, 421 descargas, 2 likes |
| `Geotrend/bert-base-fr-cased` | no disponible | no disponible | BERT base en francés (modelo base) | no disponible | Hugging Face |
| Correctores generativos tipo LLM para francés | no disponible | no disponible | reescritura generativa | variable | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks ni de especificaciones detalladas de alternativas comparables de la misma categoría (correctores GECToR para francés), por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo corrige ediciones locales: no reescribe ni parafrasea, por lo que no resuelve problemas de estilo, coherencia global o reformulación de frases.
- Aplica ediciones de forma iterativa hasta cinco pasos; errores encadenados o frases muy degradadas pueden quedar sin corregir o requerir varias pasadas.
- Solo soporta francés (`fr`); no hay capacidades multilingües documentadas.
- La longitud de contexto no está especificada en la información disponible; conviene validar el comportamiento con frases largas antes de usarlo en producción.
- Riesgo de sugerencias incorrectas en casos ambiguos (homófonos, concordancias con sujetos complejos); las sugerencias deben presentarse como propuestas revisables, no como correcciones automáticas obligatorias.
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento con Wikipedia y un corpus hablado puede no representar todos los registros ni variantes del francés.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- El repositorio ocupa 2,1 GB, lo que puede ser relevante para despliegues con espacio limitado.
- La model card menciona una aplicación web "coming soon"; no hay demo pública operativa confirmada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-fr
- Etiqueta de versión v2.2.0: https://huggingface.co/proofbird/gector-bert-fr/tree/v2.2.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.ipynb
- Archivo `quickstart.py`: https://huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.py
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/Geotrend/bert-base-fr-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
