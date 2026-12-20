# proofbird/gector-bert-nl

## Resumen

`gector-bert-nl` es un modelo de corrección gramatical del neerlandés desarrollado por Proofbird, diseñado para ejecutarse en el dispositivo del usuario (on-device) sobre CPU. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `GroNLP/bert-base-dutch-cased` (BERTje), exportado a ONNX en precisión fp32. El modelo no reescribe texto: predice etiquetas de edición locales (mantener, eliminar, reemplazar, añadir, cambiar mayúsculas, terminaciones verbales, tildes) que se aplican iterativamente hasta cinco veces.

Su relevancia radica en que es el motor gramatical de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica bajo licencia Apache 2.0 para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. La versión actual es la 2.2.0 (run `2026-12-19-1910`), con el repositorio ocupando 1,3 GB y 145 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de etiquetado de secuencias estilo GECToR (201 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR (Grammar Error Correction: Tag, Not Rewrite, arXiv:1912.09582). Sobre el encoder BERTje (`GroNLP/bert-base-dutch-cased`, Apache 2.0) se colocan dos cabezas: una de etiquetado con 201 etiquetas de edición y otra de detección de errores. En inferencia, para cada token se predice una etiqueta de edición (mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la terminación o forma verbal, restaurar tilde o diéresis); las ediciones se aplican y la frase se vuelve a etiquetar hasta cinco iteraciones. El tagger solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 2.159.747 frases procedentes de tres fuentes: 1.000.000 frases de Wikipedia en neerlandés (`wikimedia/wikipedia`, `20231101.nl`), 1.000.000 frases de los procedimientos del Parlamento Europeo (Europarl v7, sesiones de 1996 a mayo de 2011) y una tercera fuente cuyo detalle no aparece completo en la información disponible. La model card no documenta explícitamente el uso de RLHF o DPO.

## Capacidades

- Corrección de terminaciones d/t en presente (`Ik vindt` → `vind`, `Zij vind` → `vindt`, `Wordt jij` → `Word jij`) y en participio pasado (`verstuurt` → `verstuurd`), así como del sufijo de pretérito (`praate` → `praatte`, `werkde` → `werkte`).
- Concordancia sujeto-verbo en persona y número, en presente y pasado, incluso con un sustantivo entre sujeto y verbo (`De prijs van de huizen stijgen` → `stijgt`, `Er is veel mensen` → `Er zijn`).
- Elección del verbo auxiliar en verbos de movimiento (`Hij heeft gisteren naar Parijs gegaan` → `is`).
- Concordancia de género en artículos y demostrativos (`de`/`het`, `deze`/`dit`/`die`/`dat`), posesivos (`ons`/`onze`), `elk`/`elke`, `welk`/`welke`, `ander`/`andere` y terminación del adjetivo, incluido el comparativo (`een lief hond` → `lieve`, `een groter auto` → `grotere`).
- Corrección de pronombres: `hun` como sujeto (`Hun wonen` → `Ze wonen`), `hun`/`hen` tras preposición (`voor hun` → `voor hen`), `mij`/`mijn`, `jou`/`jouw`, `u`/`uw`.
- Desambiguación de palabras confundibles: `als`/`dan`, `na`/`naar`, `nog`/`noch`, `leggen`/`liggen`, `alle`/`allen`.
- Ortografía: compuestos y palabras separables escritas separadas (`tand arts` → `tandarts`, `op gebeld` → `opgebeld`), diéresis y tildes (`ideeen` → `ideeën`, `cafe` → `café`), apóstrofo en plural (`fotos` → `foto's`), mayúsculas en meses y topónimos (`in Mei` → `mei`, `amsterdam` → `Amsterdam`), palabras duplicadas (`De de auto` → `De auto`) y mayúscula al inicio de frase.
- Funciona sobre texto sin punto final.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado e interfaz de corrección.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un etiquetador de secuencias puro.

## Casos de uso

- Asistente de escritura integrado en el navegador o en un editor: el modelo se ejecuta con ONNX Runtime sobre CPU sin GPU ni clave de API, y devuelve sugerencias con posiciones de carácter que la interfaz puede subrayar y ofrecer como corrección.
- Corrección en tiempo real en formularios y campos de texto web: al ser un modelo on-device de bajo coste, puede invocarse en cada pausa de escritura sin enviar el texto a un servidor, lo que preserva la privacidad del usuario.
- Revisión de textos administrativos y académicos en neerlandés: corrige concordancia sujeto-verbo, género de artículos, adjetivos y pronombres, errores frecuentes en textos formales.
- Preprocesamiento de corpus para entrenamiento o análisis: normalizar errores ortográficos y gramaticales en textos recogidos de foros, redes o transcripciones antes de alimentar otros modelos.
- Herramienta de apoyo a la enseñanza de neerlandés como segunda lengua: las sugerencias con posición y reemplazo permiten mostrar al estudiante exactamente qué cambió y por qué.
- Integración en pipelines de control de calidad editorial: como paso previo a la publicación, detectar y corregir errores locales de d/t, diéresis, compuestos y mayúsculas sin reescribir el contenido.
- Corrección de subtítulos y transcripciones: al no parafrasear y solo proponer ediciones locales, es adecuado para textos donde se quiere preservar el estilo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo se distribuye en ONNX fp32 y está pensado para ejecutarse en CPU. El repositorio ocupa 1,3 GB.
- GPU recomendadas: no se requieren; el modelo está diseñado para CPU. No se documentan GPU recomendadas.
- Cabe en consumer GPU: sí, al ser un modelo BERT base en fp32; no obstante, el caso de uso declarado es CPU on-device.
- Opciones de despliegue: ONNX Runtime (documentado en el quickstart), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-nl` | no disponible (base BERTje) | no disponible | Corrección gramatical neerlandés (GECToR, ONNX) | Apache 2.0 | Hugging Face |
| `GroNLP/bert-base-dutch-cased` (BERTje) | no disponible | no disponible | Encoder base neerlandés | Apache 2.0 | Hugging Face |
| GECToR original (inglés) | no disponible | no disponible | Corrección gramatical inglés | no disponible | arXiv:1912.09582 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre neerlandés; no hay soporte multilingüe.
- Al ser un tagger de ediciones locales, no reescribe ni parafrasea: errores que requieran reestructuración de la frase quedan fuera de su alcance.
- Aplica ediciones hasta cinco iteraciones; errores que necesiten más pasos podrían no corregirse.
- El entrenamiento es exclusivamente sintético, lo que puede introducir sesgos respecto a errores reales de usuarios.
- En casos donde el neerlandés acepta ambas formas (`hun`/`hen` como objeto indirecto, repeticiones legítimas como `Hij trad op op 5 mei`), el modelo deja el texto sin cambios, pero no se documentan tasas de falsos positivos.
- No se documentan sesgos conocidos ni tasas de alucinación (al no generar texto libre, el riesgo de alucinación es bajo por diseño, aunque no se cuantifica).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- La model card indica que la versión 2.2.0 es la que descarga la app Proofbird; se recomienda fijar la revisión con `revision="v2.2.0"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-nl
- Versión etiquetada v2.2.0: https://huggingface.co/proofbird/gector-bert-nl/tree/v2.2.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTje: https://huggingface.co/GroNLP/bert-base-dutch-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper GECToR: https://arxiv.org/abs/1912.09582
