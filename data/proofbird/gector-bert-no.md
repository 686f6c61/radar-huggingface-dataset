# proofbird/gector-bert-no

## Resumen

`gector-bert-no` es un modelo de corrección gramatical para noruego bokmål desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sin necesidad de GPU ni conexión a servicios externos. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway y exportado a ONNX en fp32 para inferencia en CPU. El modelo forma parte del asistente de escritura Proofbird y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

A diferencia de los modelos generativos de reescritura, este modelo no parafrasea: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diacríticos) y aplica las ediciones en hasta cinco pasadas de reetiquetado. El resultado son sugerencias locales y acotadas con posición de carácter, longitud, texto original y reemplazo, lo que facilita integrarlas como subrayados y correcciones puntuales en un editor.

La versión actual es la 2.0.0 (run `2026-12-03-0714`), con pesos de aproximadamente 1,4 GB en el repositorio y licencia CC BY 4.0. Cubre exclusivamente bokmål; el nynorsk es otro estándar escrito y queda fuera del alcance del modelo. Está entrenado únicamente con datos sintéticos generados mediante reglas de error escritas a mano sobre texto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT base) con cabeza de etiquetado de 506 etiquetas de edición y cabeza de detección de errores, estilo GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación fp32 a ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | noruego bokmål (nb, no); nynorsk no cubierto |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo parte del encoder `NbAiLab/nb-bert-base` (NB-BERT, National Library of Norway, CC BY 4.0) y le añade dos cabezas: una de etiquetado con 506 etiquetas de edición y otra de detección de errores. Sigue el paradigma GECToR: no genera texto nuevo, sino que predice una edición por token (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la terminación de una palabra o restaurar diacríticos) y aplica las ediciones de forma iterativa, reetiquetando la frase hasta cinco veces. El tagger solo propone ediciones locales y nunca parafrasea.

El entrenamiento usa exclusivamente datos sintéticos procedentes de dos fuentes: 3 000 000 de frases de Wikipedia en bokmål (`wikimedia/wikipedia`, `20231101.no`) y 9 157 frases de Tatoeba de noruego cotidiano. Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real para descartar "errores" que también son noruego correcto (por ejemplo, `får` sin su marca es `far`, otra palabra, por lo que ese par nunca se enseña), y los datos se comprobaron para evitar contradicciones entre frases. Las listas de palabras usadas por las reglas (género de 14 719 sustantivos, 18 671 compuestos, palabras con æ/ø/å y formas sin marca que son palabras reales) se contaron sobre ambas fuentes y se revisaron antes de su uso.

## Capacidades

- Corrección de género en artículos y adjetivos: `en hus` → `et hus`, `et bil` → `en bil`, concordancia del adjetivo tras `en`/`et`, tras palabra definida y ante sustantivo (`et stor hus` → `stort`, `De gammel husene` → `gamle`, `Min nytt bil` → `nye`).
- Concordancia del adjetivo tras `er`/`var`/`blir` en género y número: `Bilen var rødt` → `rød`, `Barna var rolig` → `rolige`, `Huset er gammel` → `gammelt`.
- Corrección de presente e infinitivo: `Jeg lære norsk` → `lærer`, `Jeg vil gjerne lærer` → `lære`, `Jeg skal reiser` → `reise`.
- Distinción `og`/`å` ante infinitivo: `Hun prøver og lese` → `å lese`, `flink til og tegne` → `å` (no tras `med`, ver limitaciones).
- Unión de compuestos escritos separados: `bok hylle` → `bokhylle`, `jern bane stasjon` → `jernbanestasjon`.
- Desambiguación de un conjunto cerrado de palabras confundibles: `hvert`/`vært` (`Jeg har hvert der` → `vært`), `vær`/`hver` (`vær dag` → `hver dag`), `ligger`/`legger` en contextos claros (`Hun ligger boken på bordet` → `legger`).
- Restauración de diacríticos æ, ø y å: `Vi skal kjore` → `kjøre`, `pa` → `på`.
- Detección de palabras duplicadas y mayúscula al inicio de frase.
- Procesa frases sin punto final igual que con él.
- Salida estructurada por sugerencia con posición de carácter (`start`, `length`), `original` y `replacement`, apta para subrayado e inserción directa en editores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un corrector local de ediciones, no un modelo generativo.

## Casos de uso

- Asistente de escritura integrado en el navegador o en un editor de texto: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Corrección de correos y documentos en herramientas ofimáticas: al ser on-device y ligero, puede ejecutarse en segundo plano mientras el usuario escribe, corrigiendo concordancia de género y número y errores de infinitivo/presente típicos de aprendices y hablantes nativos.
- Revisión de textos de estudiantes de noruego bokmål: las reglas cubiertas (adjetivo tras `er`/`var`, `og`/`å`, compuestos separados, diacríticos ausentes) coinciden con los errores más frecuentes de aprendices, y la salida estructurada permite generar informes de errores por categoría.
- Pretratamiento de corpus antes de tareas de NLP: normalizar diacríticos, unir compuestos y corregir concordancia en textos de Wikipedia o Tatoeba antes de alimentar pipelines de etiquetado, búsqueda o traducción.
- Control de calidad en CMS y plataformas de publicación: integrado como paso previo a la publicación, detecta duplicados de palabras, mayúsculas iniciales y errores de concordancia sin reescribir el contenido del autor.
- Aplicaciones de accesibilidad y entornos sin conectividad: al no requerir GPU ni API key, funciona en portátiles modestos y en despliegues de escritorio donde no se permite enviar texto a la nube.
- Filtrado y anotación de datasets: la cabeza de detección de errores y las etiquetas de edición permiten marcar tokens erróneos en corpus sintéticos o reales para construir conjuntos de entrenamiento de correctores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX fp32 y está diseñado para ejecutarse sin GPU; el repositorio ocupa 1,4 GB, por lo que se recomienda al menos 2 GB de RAM libre para cargar los pesos.
- VRAM estimada para GPU: no disponible; no se documenta un camino de inferencia en GPU.
- GPU recomendadas: no aplica para el flujo previsto; cualquier GPU capaz de ejecutar ONNX Runtime serviría, pero no se especifica.
- Cabe en GPU de consumo: sí, en la práctica cualquier GPU de consumo podría ejecutar el grafo ONNX, aunque el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (flujo documentado en `quickstart.py`), integración en aplicaciones de escritorio y navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-no | no disponible (base NB-BERT) | no disponible | Corrección gramatical bokmål on-device | CC BY 4.0 | Hugging Face, ONNX |
| NbAiLab/nb-bert-base | no disponible | no disponible | Encoder de propósito general para noruego | CC BY 4.0 | Hugging Face |
| Correctores GECToR para inglés (p. ej. variantes sobre BERT/RoBERTa) | no disponible | no disponible | Corrección gramatical inglesa | variable según variante | Hugging Face, repositorios GECToR |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa anterior es cualitativa y se limita a la categoría y licencia.

## Limitaciones y advertencias

- Solo cubre noruego bokmål; el nynorsk no está soportado y no debe esperarse corrección en ese estándar.
- Entrenamiento exclusivamente sintético: los errores que el modelo aprende son los que generan las reglas escritas a mano, por lo que errores reales fuera de ese conjunto pueden pasar desapercibidos.
- No reescribe ni parafrasea: solo propone ediciones locales; no corrige problemas de estilo, estructura oracional ni coherencia global.
- Omisión conocida: no corrige `og` por `å` tras `med` (recogido en la model card como *Known misses*).
- Riesgo de falsos positivos en contextos ambiguos: la desambiguación de pares como `ligger`/`legger` solo se aplica en marcos claros, y las reglas de compuestos y diacríticos dependen de listas cerradas.
- Sesgos: al entrenarse sobre Wikipedia y Tatoeba, el registro y la variedad lingüística están sesgados hacia texto enciclopédico y frases cotidianas; el vocabulario técnico o dialectal puede quedar fuera.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- En producción conviene fijar la revisión `v2.0.0` (`revision="v2.0.0"`) para evitar cambios de comportamiento entre runs, y validar las sugerencias antes de aplicarlas automáticamente, dado que el modelo puede proponer ediciones incorrectas en frases ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-no
- Versión fijada v2.0.0: https://huggingface.co/proofbird/gector-bert-no/tree/v2.0.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.ipynb
- Script quickstart.py: https://huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.py
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia (20231101.no): https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Aplicación Proofbird: https://proofbird.app
