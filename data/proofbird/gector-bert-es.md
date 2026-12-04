# proofbird/gector-bert-es

## Resumen

`gector-bert-es` es un modelo de corrección gramatical del español desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se basa en la arquitectura GECToR, un etiquetador de secuencias que, en lugar de reescribir el texto, predice para cada token una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o cambiar forma verbal). Las ediciones se aplican y la frase se reetiqueta hasta cinco veces. El modelo se distribuye en formato ONNX (fp32) y se apoya en el encoder BETO (`dccuchile/bert-base-spanish-wwm-cased`), sobre el que se añaden una cabeza de etiquetado de 698 etiquetas de edición y una cabeza de detección de errores.

La relevancia del proyecto reside en su enfoque de privacidad y despliegue: es el modelo de gramática de la aplicación Proofbird, publicado para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina. No requiere GPU ni clave de API, y devuelve sugerencias con posiciones de carácter sobre el texto original, lo que facilita integrarlo en editores con subrayado y sustitución. Su entrenamiento es exclusivamente sintético, a partir de corrupción controlada de corpus limpios con reglas de error escritas a mano.

La versión 2.0.0 (la misma que 1.4.2, renumerada) corresponde a la receta de entrenamiento de noviembre de 2026, que incorpora un segundo corpus oral junto a Wikipedia, pares de entrenamiento dirigidos y, en su mayoría, un solo error por frase. El modelo está pensado para español y se publica bajo licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR sobre encoder BERT (BETO, `bert-base-spanish-wwm-cased`) con cabeza de etiquetado de ediciones y cabeza de detección de errores |
| Parámetros totales | no disponible (el encoder base es BERT-base; el total con cabezas no se especifica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | exportación fp32 en ONNX (no se documentan otras) |
| Idiomas soportados | español (`es`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32); repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema GECToR: un encoder transformer (BETO, BERT-base en español con whole word masking y casing) produce representaciones por token, y sobre ellas se sitúan una cabeza de etiquetado con 698 etiquetas de edición y una cabeza de detección de errores. En inferencia, el tagger predice una edición por token (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas o cambiar forma verbal); las ediciones se aplican y la frase se vuelve a etiquetar hasta cinco iteraciones. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia en español (`wikimedia/wikipedia`, `20231101.es`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones anteriores a mayo de 2011, que aportan registro oral, primera y segunda persona, preguntas y frases largas) y 250 000 de Tatoeba (español cotidiano). Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó contra el texto limpio y se leyó sobre frases reales antes de aplicarse; además se añadieron frases reales con el patrón necesario repartido sobre 700 verbos y 203 000 frases de plantilla para preguntas, imperativos, primera y segunda persona y errores en cláusulas posteriores. Los acentos se tratan como una sola edición sea cual sea la palabra.

## Capacidades

- Corrección de concordancia sujeto-verbo (`Las nuevas normas garantiza` → `garantizan`).
- Corrección de la persona del verbo tras su pronombre (`Nosotros es amigos` → `somos`).
- Concordancia de género y número en artículos, adjetivos y participios, incluso a través de una cláusula (`La casa es blanco` → `blanca`).
- Corrección del género del artículo (`un mesa` → `una mesa`; `el agua` se mantiene).
- Contracciones (`de el` → `del`, `a el` → `al`) y preposiciones duplicadas (`Vamos a al cine` → `al`).
- Acentos escritos (`cancion` → `canción`) y acentos diacríticos (`el`/`él`, `tu`/`tú`, `se`/`sé`, `esta`/`está`, interrogativos como `¿Como` → `¿Cómo`).
- Signos de apertura de interrogación y exclamación (`Cómo estás?` → `¿Cómo estás?`).
- Detección de palabras duplicadas y capitalización al inicio de frase.
- Corrección de errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para integración en editores.
- No soporta tool calling, agentes, visión, audio ni modo thinking; es un tagger de corrección, no un modelo generativo conversacional.

## Casos de uso

- Asistente de escritura en el navegador: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar y ofrecer la corrección directamente en un editor web sin enviar el texto a un servidor.
- Corrección en aplicaciones de escritorio y móviles: al ser un único archivo ONNX fp32 sin dependencia de GPU, puede empaquetarse en aplicaciones locales de procesamiento de textos o notas para revisar la gramática mientras se escribe.
- Pretratamiento de corpus en pipelines de NLP: corregir concordancias, acentos y contracciones antes de alimentar un modelo posterior (clasificación, búsqueda, traducción) mejora la calidad del texto de entrada con ediciones locales y conservadoras.
- Revisión de textos académicos y periodísticos: detecta errores de concordancia y acentuación frecuentes en español sin reescribir el estilo ni parafrasear, lo que encaja con flujos donde se exige preservar la voz del autor.
- Herramientas de aprendizaje de español: al devolver el original y el reemplazo por separado, permite mostrar al estudiante qué cambió y por qué, útil en ejercicios de gramática y en correctores didácticos.
- Filtrado de calidad en plataformas de contenido generado por usuarios: aplicar el tagger sobre comentarios o formularios para señalar errores evidentes antes de su publicación, con bajo coste computacional al correr en CPU.
- Integración en editores de código y documentación: revisar comentarios, cadenas de texto y documentación en español dentro de pipelines de CI/CD, ya que el modelo es determinista y no requiere servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 y está diseñado para ejecutarse en CPU sin GPU; el repo ocupa 1,3 GB.
- VRAM estimada: no aplica para el flujo previsto en CPU; para ejecución en GPU no se documenta una estimación de VRAM.
- GPU recomendadas: no disponibles; el proyecto no las requiere.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con memoria suficiente para el encoder BERT-base en fp32, aunque el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (flujo oficial con `quickstart.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| `proofbird/gector-bert-es` | GECToR + BETO, ONNX | no disponible (encoder BERT-base) | no disponible | CC BY 4.0 | Corrección gramatical del español on-device, ediciones locales |
| Modelos GECToR para otras lenguas | GECToR + encoder | variable | no disponible | variable | Misma familia, distinto idioma |
| Correctores generativos basados en LLM | Transformer decoder | miles de millones | amplio | variable | Reescriben y parafrasean, mayor coste y riesgo de cambios de estilo |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas; la comparación anterior es cualitativa y basada en la arquitectura y el enfoque descritos en la model card.

## Limitaciones y advertencias

- Modelo especializado en español: no cubre otros idiomas.
- Solo propone ediciones locales; no reescribe ni parafrasea, por lo que no corrige problemas de estilo, coherencia o estructura discursiva.
- Entrenamiento exclusivamente sintético: los errores aprendidos provienen de reglas escritas a mano, lo que puede dejar fuera patrones de error reales no contemplados.
- Deja intactas las grafías que la norma admite de ambas formas (`solo`/`sólo`, `este`/`éste`, `periodo`/`período`, `guion`, `video`, `futbol`), lo que puede percibirse como falta de corrección en contextos que exigen una variante concreta.
- Riesgo de falsos positivos en textos con registro o variantes no representadas en el corpus de entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución antes de integrarlo en un producto.
- No se documentan la longitud de contexto ni el rendimiento en benchmarks, lo que limita la evaluación previa a un despliegue en producción.
- El repo incluye la versión 2.0.0 con tag `v2.0.0`; se recomienda fijar la revisión con `revision="v2.0.0"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-es
- Tag de la versión 2.0.0: https://huggingface.co/proofbird/gector-bert-es/tree/v2.0.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
