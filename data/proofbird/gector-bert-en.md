# proofbird/gector-bert-en

## Resumen

`gector-bert-en` es un modelo de corrección gramatical del inglés desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un tagger secuencial de estilo GECToR construido sobre el encoder `google-bert/bert-base-cased` y exportado a ONNX en fp32 para ejecutarse en CPU, sin necesidad de GPU ni de clave de API. El modelo no reescribe ni parafrasea texto: predice etiquetas de edición token a token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o forma verbal) y las aplica de forma iterativa hasta cinco pasadas.

Su relevancia actual reside en el enfoque "on-device": el modelo se publica para que cualquiera pueda auditar qué se ejecuta en su máquina, con una licencia Apache-2.0 permisiva y un tamaño de repositorio de 0,9 GB. Está entrenado exclusivamente con datos sintéticos (Wikipedia, Europarl y Tatoeba corrompidos con reglas de error escritas a mano), sin corpus de aprendices ni datos de usuario. La versión 2.0.0 corresponde a la receta de entrenamiento de noviembre de 2026, con un segundo corpus oral junto a Wikipedia y pares de entrenamiento dirigidos.

El modelo está especializado en errores locales del inglés: concordancia sujeto-verbo, tiempos y participios, `a`/`an`, plurales irregulares, confundibles (`their`/`there`/`they're`), palabras duplicadas y mayúsculas iniciales. No cubre inserción de palabras ausentes ni corrección ortográfica, que delega en un corrector separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con cabeza de etiquetado de ediciones (990 etiquetas) y cabeza de detección de errores, estilo GECToR |
| Parametros totales | no disponible (base `bert-base-cased`, ~110 M en el encoder; total exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | fp32 (exportación ONNX publicada); no se documentan otras |
| Idiomas soportados | inglés (variantes americana y británica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT-base-cased con una cabeza de clasificación de etiquetas de edición (990 etiquetas que cubren mantener, borrar, reemplazar por palabra, añadir palabra, cambiar mayúsculas y cambiar forma verbal) más una cabeza auxiliar de detección de errores. La inferencia es iterativa: se etiqueta la frase, se aplican las ediciones y se vuelve a etiquetar hasta cinco veces. El tagger solo propone ediciones locales; nunca parafrasea.

El entrenamiento usa exclusivamente datos sintéticos: 3 250 000 frases en total, compuestas por 1 500 000 de Wikipedia en inglés (`wikimedia/wikipedia`, `20231101.en`), 1 500 000 del corpus Europarl v10 (sesiones anteriores a junio de 2011, con registro oral, preguntas y primera y segunda persona) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, mayoritariamente un error por frase independientemente de su longitud, y cerca del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las reglas solo reemplazan o duplican palabras: ninguna elimina una palabra, por lo que el modelo no aprende a insertar. Se añadieron frases reales con el patrón necesario y el error colocado exactamente ahí, 8 139 frases de plantilla para formas raras (`mice`, `knives`, `wolves`, `they're`) y 150 000 frases de plantilla adicionales para preguntas, imperativos, primera y segunda persona, sustantivos colectivos y de masa y errores en cláusulas posteriores. No se usaron corpus de aprendices, datos no comerciales ni texto de usuario.

El entrenamiento consistió en una época (125 863 pasos, batch 64, tasa de aprendizaje máxima 1,5e-5) sobre una NVIDIA L4. Los pesos publicados son el paso final, con run id `2026-11-22-2313`.

## Capacidades

- Corrección de concordancia sujeto-verbo (`The results shows` → `show`).
- Corrección de tiempos y formas de participio (`have went` → `have gone`).
- Uso correcto de `a`/`an`.
- Plurales irregulares (`The mouses ran away` → `mice`, `Two knifes` → `knives`).
- Confundibles (`their`/`there`/`they're`, `your`/`you're`, `its`/`it's`, `then`/`than`, `to`/`too`).
- Detección de palabras duplicadas.
- Capitalización al inicio de frase.
- Errores de registro cotidiano en preguntas, imperativos y primera y segunda persona (`Does the machines work` → `Do`, `Opens the window` → `Open`).
- Detección de un único error en frases largas con una tasa similar a la de frases cortas.
- Compatibilidad con inglés americano y británico: deja la ortografía al corrector ortográfico (`colour`/`color`, `organise`/`organize`, `theatre`/`theater`) y, con las salvaguardas, un sustantivo colectivo mantiene verbo plural como permite el inglés británico (`The team are playing`, `The government have announced`).
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para subrayar y ofrecer la corrección.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el editor: el modelo se ejecuta en CPU vía ONNX Runtime sin GPU ni API key, por lo que puede corregir mientras el usuario escribe en cualquier aplicación, con la privacidad de que el texto no sale del dispositivo.
- Corrección de correos y documentación en inglés: detecta concordancia, tiempos verbales y confundibles en frases largas con la misma tasa que en cortas, adecuado para revisar textos profesionales antes de enviarlos.
- Preprocesado de datos para pipelines de NLP: limpiar corpus en inglés de errores locales de concordancia y plurales antes de alimentar un modelo downstream, usando la salida de sugerencias para filtrar o aplicar cambios.
- Herramienta de aprendizaje de inglés para hablantes no nativos: al devolver la posición exacta del error y el reemplazo, permite mostrar al estudiante qué falló y por qué, sin reescribir su texto.
- Integración en extensiones de navegador o apps de escritorio: el formato ONNX fp32 y el tamaño de repositorio de 0,9 GB permiten empaquetar el modelo en una aplicación de escritorio con inferencia local.
- Moderación de estilo en plataformas de contenido: normalizar mayúsculas iniciales, palabras duplicadas y errores de registro en preguntas e imperativos en textos generados por usuarios antes de publicarlos.
- Revisión de subtítulos y transcripciones: el corpus Europarl y Tatoeba aporta registro oral, preguntas y primera y segunda persona, útil para corregir transcripciones de habla con errores de concordancia y confundibles.

## Benchmarks y rendimiento

La model card menciona una tabla de medición con un "Gold set" de 420 frases escritas a mano (266 con un error), pero el contenido citado se corta y no se proporcionan los resultados numéricos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está exportado a ONNX fp32 y diseñado para ejecutarse sin GPU mediante ONNX Runtime.
- VRAM estimada: no aplica en el caso CPU; en GPU, un encoder BERT-base fp32 requiere del orden de 1-2 GB de VRAM, aunque no se documenta oficialmente.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una NVIDIA L4, pero la inferencia publicada es CPU-first.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,9 GB y no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (documentado en `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-en` | ~110 M (encoder BERT-base) | no disponible | GECToR + ONNX, on-device, solo ediciones locales | Apache-2.0 | Hugging Face |
| GECToR original (grammarly) | ~110 M (BERT-base) | ~512 tokens | GECToR, tagger de ediciones | MIT (repo) | GitHub |
| Modelos GEC basados en seq2seq (p. ej. T5/BART) | 200 M - 1 B+ | 512-1024 tokens | Reescritura generativa | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con GECToR original u otros correctores.

## Limitaciones y advertencias

- Solo corrige errores locales: no inserta palabras ausentes, porque las reglas de corrupción nunca eliminan palabras y el modelo no aprende esa operación.
- No corrige ortografía: delega explícitamente en un corrector ortográfico separado y deja intactas variantes como `colour`/`color`.
- No parafrasea ni reescribe: solo aplica ediciones puntuales; no mejora estilo, fluidez ni estructura de la frase.
- Entrenado solo con datos sintéticos: los errores que no siguen sus reglas de corrupción pueden no detectarse; la distribución de errores reales de aprendices no está representada (sin corpus de aprendices).
- Solo inglés: no soporta otros idiomas.
- Longitud de contexto no confirmada en la model card; hereda la de BERT-base, lo que limita el procesamiento de documentos largos sin segmentación.
- Riesgo de falsos positivos en construcciones válidas del inglés británico si las salvaguardas no cubren el caso; la model card menciona "guards" pero no detalla su alcance completo.
- Licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías de exactitud para producción; conviene validar con un conjunto propio antes de desplegar.
- No dispone de mecanismos de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Aplicación Proofbird: https://proofbird.app
- Versión etiquetada v2.0.0: https://huggingface.co/proofbird/gector-bert-en/tree/v2.0.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
