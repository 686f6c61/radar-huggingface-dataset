# proofbird/gector-bert-es

## Resumen

`gector-bert-es` es un modelo de corrección gramatical del español desarrollado por Proofbird, pensado para ejecutarse en el propio dispositivo del usuario (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BETO (`dccuchile/bert-base-spanish-wwm-cased`) y exportado a ONNX en fp32. No reescribe ni parafrasea el texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o cambiar forma verbal) y aplica las ediciones de forma iterativa hasta cinco veces.

El modelo es el motor gramatical de la aplicación Proofbird, un asistente de escritura, y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina. La versión 2.1.0 (run `2026-12-07-2005`) emplea exclusivamente datos sintéticos: 3 250 000 frases procedentes de Wikipedia en español, Europarl v10 y Tatoeba, corrompidas con reglas de error escritas a mano, en su mayoría un error por frase.

Su relevancia radica en el despliegue local sin GPU ni clave de API, con un único archivo ONNX y la librería ONNX Runtime, lo que lo hace adecuado para asistentes de escritura con requisitos de privacidad. El repo ocupa 1,8 GB, aunque el modelo base BETO es de tamaño base (aproximadamente 110 millones de parámetros).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BETO) con cabeza de etiquetado de ediciones (582 etiquetas) y cabeza de detección de errores, estilo GECToR |
| Parámetros totales | no disponible (el modelo base BETO es de tamaño base; el autor no declara el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder transformer (BETO, basado en BERT con wordpiece completo y cased) sobre el que se sitúan dos cabezas, una de etiquetado de ediciones con 582 etiquetas y otra de detección de errores. En inferencia, el texto se etiqueta, se aplican las ediciones y se vuelve a etiquetar la frase resultante hasta cinco iteraciones. Las ediciones son locales (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar forma verbal), de modo que el modelo nunca parafrasea.

El entrenamiento es enteramente sintético, con 3 250 000 frases: 1 500 000 de Wikipedia en español (`20231101.es`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones anteriores a mayo de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y cerca del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó contra texto limpio y se leyó sobre frases reales. Las listas de palabras de las reglas se cuentan sobre el propio texto de entrenamiento: 22 473 sustantivos con su género, 26 457 palabras escritas con acento y 2 042 verbos en tiempos pasados junto al presente. Una palabra se trata como adjetivo o verbo solo cuando el texto lo evidencia; un verbo se rompe solo contra un sujeto visible, con la misma frecuencia de plural a singular que al contrario; el género de un artículo se cambia solo ante un sustantivo de un único género (`la mar`, `el agua` se mantienen); un acento se elimina solo de una palabra que el texto escribe con él, de modo que un nombre conserva su grafía; y solo se duplican palabras corrientes en minúscula (`Castro Castro` es un nombre).

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado (`Las nuevas normas garantiza` → `garantizan`, `Los niños comió` → `comieron`).
- Corrección de la persona del verbo tras su pronombre (`Nosotros es amigos` → `somos`).
- Concordancia de género y número en artículos, adjetivos y participios, incluso a través de una oración (`La casa es blanco` → `blanca`, `Las medidas necesario` → `necesarias`).
- Género del artículo (`un mesa` → `una mesa`; `el agua` se mantiene).
- Contracciones (`de el` → `del`, `a el` → `al`) y preposiciones duplicadas (`Vamos a al cine` → `al`).
- Acentos escritos (`cancion` → `canción`, `tambien` → `también`) y acentos diacríticos (`el`/`él`, `tu`/`tú`, `se`/`sé`, `esta`/`está`, interrogativos como `¿Como` → `¿Cómo`).
- Signos de apertura de interrogación y exclamación (`Cómo estás?` → `¿Cómo estás?`).
- Detección de palabras duplicadas y mayúscula al inicio de frase.
- Corrección de errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Detección de un único error en frases largas con una frecuencia similar a la de frases cortas.
- Salida con sugerencias posicionales: posición de carácter (`start`, `length`), texto original y reemplazo, apta para subrayar y ofrecer la corrección.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un etiquetador de tokens especializado.

## Casos de uso

- Asistente de escritura on-device: el modelo se ejecuta en CPU con ONNX Runtime sin GPU ni clave de API, de modo que el texto del usuario no sale de su máquina; encaja en editores y procesadores de texto que priorizan la privacidad.
- Corrección en tiempo real en aplicaciones web o de escritorio: la salida con posiciones de carácter (`start`, `length`) permite subrayar el error y ofrecer el reemplazo directamente en la interfaz.
- Revisión de textos académicos o periodísticos en español: corrige concordancias, acentos diacríticos y signos de apertura, errores frecuentes en textos largos, sin reescribir el estilo del autor.
- Preprocesado de corpus: limpieza de concordancias y acentos en textos generados por usuarios o en transcripciones antes de alimentar otros sistemas, al ser un modelo ligero y determinista en sus ediciones.
- Integración en pipelines de CI/CD de documentación: verificación automática de concordancias y acentos en ficheros Markdown o reStructuredText en español antes de publicar.
- Aplicaciones educativas de aprendizaje de español: detección y explicación de errores de concordancia y acentuación con sugerencias concretas y localizadas, útil para ejercicios interactivos.
- Filtrado de calidad en plataformas de contenido: marcado de errores gramaticales frecuentes en comentarios y publicaciones para revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo se ejecuta en CPU con ONNX Runtime (fp32).
- GPU recomendadas: no se documentan; el diseño es on-device sobre CPU, por lo que no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo si se desea acelerar con ONNX Runtime, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (documentado); el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un etiquetador ONNX de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| proofbird/gector-bert-es | GECToR sobre BETO, ONNX | no disponible (base BETO) | no disponible | es | CC BY 4.0 | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | Encoder BERT base | ~110 M | 512 tokens (BERT estándar) | es | CC BY 4.0 | Hugging Face |
| Otros correctores GECToR para español | GECToR sobre encoder | no disponible | no disponible | es | variable | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: los errores se generan con reglas escritas a mano, por lo que el modelo puede no cubrir errores reales fuera de esas categorías.
- No reescribe ni parafrasea: solo aplica ediciones locales; no corrige problemas de estilo, estructura oracional ni coherencia global.
- Deja intactas las grafías que la norma admite de ambas formas (`solo`/`sólo`, `este`/`éste`, `periodo`/`período`, `guion`, `video`, `futbol`), lo que puede percibirse como falta de corrección en algunos contextos.
- Riesgo de alucinación de ediciones: al aplicar ediciones iterativas hasta cinco veces, una etiqueta incorrecta puede propagarse; no se documentan métricas de precisión o recall.
- Limitación de idioma: solo español; no se documenta soporte multilingüe.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia.
- El repo ocupa 1,8 GB, lo que puede ser excesivo para despliegues con restricciones de almacenamiento, aunque el modelo en sí sea de tamaño base.
- No se documentan sesgos específicos; al entrenarse con Wikipedia, Europarl y Tatoeba, puede heredar sesgos de registro y de esos corpus.
- No apto para tareas de generación, razonamiento, código o agentes; su uso está acotado a la corrección gramatical por etiquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-es
- Versión fijada v2.1.0: https://huggingface.co/proofbird/gector-bert-es/tree/v2.1.0
- Cuaderno de inicio rápido: https://huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.ipynb
- Script `quickstart.py`: https://huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.py
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Aplicación Proofbird: https://proofbird.app
