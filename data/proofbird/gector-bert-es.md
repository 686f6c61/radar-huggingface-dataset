# proofbird/gector-bert-es

## Resumen

`gector-bert-es` es un modelo de corrección gramatical del español desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BETO (`dccuchile/bert-base-spanish-wwm-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace apto para inferencia en el dispositivo del usuario sin GPU ni claves de API.

El modelo no reescribe ni parafrasea el texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o cambiar forma verbal) y aplica las ediciones de forma iterativa hasta cinco pasadas. Esta filosofía de edición local lo hace predecible e inspeccionable, algo relevante cuando la corrección se ejecuta en la máquina del usuario y se quiere ofrecer al usuario la sugerencia concreta con posición y reemplazo.

La versión actual es la 2.1.1 (run `2026-12-07-2005`), con un recetario de entrenamiento que combina Wikipedia, Europarl y Tatoeba para cubrir tanto registro enciclopédico como habla cotidiana, preguntas e imperativos. El modelo se publica con licencia CC BY 4.0 y su interés actual reside en que ofrece corrección gramatical en español de forma local, con un único archivo ONNX y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado GECToR (582 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (encoder base BETO `bert-base`, ~110 M en el encoder; el total con cabezas no se detalla) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (depende del tokenizador BETO; no se especifica en la model card) |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | español (`es`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue la receta GECToR: un encoder BERT (BETO, `bert-base-spanish-wwm-cased`) al que se le añaden dos cabezas, una de etiquetado de ediciones con 582 etiquetas y otra de detección de errores. La corrección es iterativa: se predice una etiqueta por token, se aplican las ediciones, se vuelve a etiquetar la frase resultante y se repite hasta cinco veces. Las etiquetas cubren mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas y cambiar forma verbal; el modelo nunca parafrasea ni reordena más allá de esas operaciones locales.

El entrenamiento es puramente sintético, con 3 250 000 frases repartidas en tres fuentes: 1 500 000 de Wikipedia en español (`wikimedia/wikipedia`, `20231101.es`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones anteriores a mayo de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y aproximadamente el 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las listas de palabras de las reglas se cuentan sobre el propio corpus de entrenamiento: 22 473 sustantivos con género, 26 457 palabras con acento y 2 042 verbos en pasados junto al presente. Las reglas se validaron contra el texto limpio y se leyeron sobre frases reales antes de aplicarse.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado (`Las nuevas normas garantiza` → `garantizan`, `Los niños comió` → `comieron`).
- Corrección de la persona del verbo tras su pronombre (`Nosotros es amigos` → `somos`).
- Concordancia de género y número en artículos, adjetivos y participios, incluso a través de una oración (`La casa es blanco` → `blanca`).
- Género del artículo (`un mesa` → `una mesa`), respetando casos como `el agua`.
- Contracciones (`de el` → `del`, `a el` → `al`) y preposiciones duplicadas (`Vamos a al cine` → `al`).
- Acentuación gráfica (`cancion` → `canción`) y acentos diacríticos (`el`/`él`, `tu`/`tú`, `se`/`sé`, `esta`/`está`, interrogativos como `¿Como` → `¿Cómo`).
- Apertura de signos de interrogación y exclamación (`Cómo estás?` → `¿Cómo estás?`).
- Detección de palabras duplicadas y mayúscula al inicio de frase.
- Corrección de errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Salida con sugerencias posicionadas: cada corrección incluye `start`, `length`, `original` y `replacement` sobre el texto del usuario.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un etiquetador de corrección gramatical.

## Casos de uso

- Asistentes de escritura en el navegador o en el escritorio: el modelo ONNX en fp32 corre en CPU y permite subrayar errores y ofrecer reemplazos sin enviar el texto a un servidor, algo crítico para privacidad en correos, notas o documentos personales.
- Corrección en editores de texto y correctores integrados: la salida con posiciones (`start`, `length`) permite pintar subrayados y aplicar la sugerencia directamente en el buffer del editor.
- Procesamiento por lotes de corpus en español: al ser un modelo pequeño y determinista, se puede usar para normalizar concordancias y acentos en grandes volúmenes de texto antes de indexar o publicar.
- Preprocesado para pipelines de NLP: limpiar errores de concordancia y acentuación en reseñas, formularios o transcripciones antes de pasarlas a un clasificador o a un sistema de búsqueda.
- Aplicaciones educativas de aprendizaje de español: mostrar al estudiante qué palabra cambiar y por cuál, con la posición exacta, en lugar de reescribir la frase entera.
- Herramientas de accesibilidad y escritura asistida: corregir texto dictado o escrito con prisa en móviles y equipos sin GPU, donde no es viable ejecutar un modelo generativo grande.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y corregir automáticamente errores gramaticales frecuentes en comentarios y publicaciones antes de moderarlas o mostrarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX fp32 y está pensado para ejecutarse con ONNX Runtime en CPU, sin GPU.
- VRAM estimada: no requiere VRAM si se ejecuta en CPU; en GPU, el encoder BETO base en fp32 ocupa del orden de 0,4-0,5 GB, aunque no se documenta soporte GPU específico.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podría ejecutarlo, pero no es el escenario documentado.
- Cabe en cualquier equipo de consumo: el tamaño del repositorio es de 1,8 GB, pero el archivo ONNX individual es mucho menor; el requisito real es CPU y memoria RAM suficiente para ONNX Runtime y el tokenizador.
- Opciones de despliegue: ONNX Runtime (documentado en `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de cinco pasadas de etiquetado sobre un encoder base sugiere latencias de milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-es` | GECToR sobre BETO, ONNX | no disponible (~110 M en encoder) | no disponible | CC BY 4.0 | Hugging Face, ONNX |
| BETO (`dccuchile/bert-base-spanish-wwm-cased`) | Encoder BERT base | ~110 M | 512 tokens (BERT estándar) | CC BY 4.0 | Hugging Face |
| Correctores generativos multilingües (p. ej. modelos tipo seq2seq) | Seq2seq | variable, a menudo >1 B | variable | variable | Hugging Face / APIs |

La comparación directa con correctores generativos no está disponible en la información proporcionada; el modelo se distingue por su enfoque de edición local, su tamaño reducido y su ejecución en CPU, frente a alternativas generativas que reescriben frases completas y suelen requerir GPU.

## Limitaciones y advertencias

- Modelo especializado solo en español; no cubre otros idiomas.
- Entrenamiento exclusivamente sintético: los errores que corrige son los que generan sus reglas; errores reales fuera de ese catálogo pueden no detectarse.
- No parafrasea ni reordena: no corrige problemas de estilo, estructura oracional ni errores que requieran reescritura.
- Deja intactas las grafías que la norma admite de ambas formas (`solo`/`sólo`, `este`/`éste`, `periodo`/`período`, `guion`, `video`, `futbol`), lo que puede percibirse como corrección incompleta.
- Riesgo de falsos positivos en nombres propios y palabras poco frecuentes, aunque las reglas intentan protegerlos (solo se duplican palabras corrientes en minúscula, solo se quita acento a palabras que el corpus escribe con él).
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del corpus de validación.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en un producto.
- No dispone de benchmarks publicados, por lo que la comparación de calidad con otros correctores debe hacerse con evaluación propia.
- Las etiquetas de edición y el número de pasadas (cinco) son fijos; textos muy largos pueden requerir troceado por la longitud de contexto del tokenizador BETO, no especificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-es
- Aplicación Proofbird: https://proofbird.app
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Wikipedia en español: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Repositorio del modelo (etiqueta v2.1.1): https://huggingface.co/proofbird/gector-bert-es/tree/v2.1.1
