# proofbird/gector-bert-no

## Resumen

`gector-bert-no` es un modelo de corrección gramatical para noruego bokmål desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway, exportado a ONNX en fp32 para ejecutarse en CPU. El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco pasadas.

La relevancia del modelo reside en su enfoque de despliegue: está pensado para inferencia en dispositivo, sin GPU ni clave de API, con un único archivo de pesos ONNX que se ejecuta con ONNX Runtime. El repositorio ocupa 1,4 GB y la versión publicada es la 2.1.1 (run `2026-12-03-0714`), etiquetada como `v2.1.1` y fijable mediante `revision="v2.1.1"`.

La arquitectura es un transformer encoder BERT base con una cabeza de etiquetado de 506 etiquetas de edición y una cabeza adicional de detección de errores. El entrenamiento es exclusivamente sintético: parte de 3 000 000 de frases de Wikipedia en bokmål y 9 157 frases de Tatoeba, corrompidas con reglas de error escritas a mano en noruego. Cubre únicamente bokmål; el nynorsk es otro estándar escrito y queda fuera del alcance del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (NB-BERT base) con cabeza de etiquetado GECToR y cabeza de detección de errores |
| Parametros totales | no disponible (modelo base NbAiLab/nb-bert-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación fp32 a ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | noruego bokmål (nb, no); nynorsk no cubierto |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: en lugar de generar una reescritura completa, un encoder BERT produce representaciones por token y una cabeza de clasificación predice una de 506 etiquetas de edición. Las etiquetas cubren las operaciones de mantener, borrar, reemplazar por una palabra concreta, añadir una palabra, cambiar mayúsculas, modificar la terminación de una palabra y restaurar marcas diacríticas. Las ediciones propuestas se aplican al texto y la frase resultante se vuelve a etiquetar, hasta un máximo de cinco iteraciones. Una segunda cabeza detecta si hay error, lo que permite dejar intacto el texto correcto. El tagger solo propone ediciones locales; nunca parafrasea.

El entrenamiento es completamente sintético. Se parte de 3 000 000 de frases de Wikipedia en bokmål (`wikimedia/wikipedia`, `20231101.no`) y 9 157 frases de Tatoeba de noruego cotidiano que pasan el filtro de longitud. Estas frases se corrompen con reglas de error escritas a mano en noruego, en su mayoría una error por frase independientemente de su longitud, y aproximadamente el 10 % se deja limpio para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real antes de usarse y se descartaron aquellas cuyo "error" también es noruego correcto (por ejemplo, `får` sin su marca es `far`, otra palabra, por lo que ese par nunca se enseña; `en enkelt støvel` es correcto, así que `enkelt` nunca se convierte en error tras `en`). Los datos de entrenamiento se comprobaron para evitar contradicciones, de modo que las mismas palabras no sean error en una frase y correctas en la siguiente. Las listas de palabras que usan las reglas (género de 14 719 sustantivos, adjetivos y sus formas, 18 671 compuestos, palabras con `æ`, `ø` y `å`, y formas sin marca que son palabras reales contrastadas con el diccionario noruego) se contaron sobre ambas fuentes y se revisaron antes de su uso. Una marca solo se elimina de palabras cotidianas y nunca de un nombre, y un nombre nunca se duplica. Se reincorporaron frases reales que contienen patrones que el modelo necesita (sujeto plural con su adjetivo, verbo tras modal, compuesto, `og` antes de infinitivo) con el error colocado exactamente en ese punto.

## Capacidades

- Corrección de errores gramaticales en noruego bokmål mediante edición local de tokens, sin parafrasear.
- Corrección de género en artículos y adjetivos: `en hus` → `et hus`, `et bil` → `en bil`, `et stor hus` → `stort`, `De gammel husene` → `gamle`, `Min nytt bil` → `nye`.
- Concordancia de adjetivo tras `er`/`var`/`blir` en género y número: `Bilen var rødt` → `rød`, `Barna var rolig` → `rolige`, `Huset er gammel` → `gammelt`.
- Corrección de presente e infinitivo: `Jeg lære norsk` → `lærer`, `Jeg vil gjerne lærer` → `lære`, `Jeg skal reiser` → `reise`.
- Distinción `og`/`å`: `Hun prøver og lese` → `å lese`, `flink til og tegne` → `å` (no tras `med`).
- Unión de compuestos escritos separados: `bok hylle` → `bokhylle`, `jern bane stasjon` → `jernbanestasjon`.
- Corrección de un conjunto cerrado de palabras confundidas: `hvert`/`vært` (`Jeg har hvert der` → `vært`), `vær`/`hver` (`vær dag` → `hver dag`), `ligger`/`legger` en contextos claros (`Hun ligger boken på bordet` → `legger`).
- Restauración de `æ`, `ø` y `å` omitidas: `Vi skal kjore` → `kjøre`, `pa` → `på`.
- Eliminación de palabras duplicadas y mayúscula al inicio de frase.
- Procesa frases sin punto final igual que con él.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para subrayar y ofrecer la corrección.
- No soporta tool calling ni function calling; no es un modelo generativo ni de agentes.

## Casos de uso

- Asistente de escritura en local: el modelo se integra en un editor de texto que corre en el dispositivo del usuario; al ser ONNX fp32 sobre CPU, no requiere GPU ni conexión, y devuelve sugerencias posicionadas por carácter para subrayar errores en tiempo real.
- Corrección de textos de estudiantes de noruego: detecta errores típicos de aprendizaje (concordancia de género, uso de `og` por `å`, diacríticos omitidos) y ofrece la corrección concreta con posición exacta, útil en plataformas de aprendizaje de idiomas.
- Revisión de correos y documentos administrativos en bokmål: corrige compuestos escritos separados y confusiones léxicas frecuentes (`hvert`/`vært`, `ligger`/`legger`) antes del envío, sin reescribir el contenido del autor.
- Preprocesado de corpus en noruego: al ser un tagger que solo aplica ediciones locales, puede usarse para normalizar texto bokmål (unir compuestos, restaurar diacríticos, corregir concordancia) en pipelines de NLP sin alterar el contenido semántico.
- Extension de navegador o plugin de escritorio: el formato ONNX y la ejecución en CPU permiten empaquetar el modelo en una extensión que corrija cualquier campo de texto en el navegador, sin enviar datos a servidores externos.
- Filtrado de calidad en plataformas de contenido generado por usuarios: marcar frases con errores gramaticales en bokmål para revisión humana, usando la cabeza de detección de errores y las sugerencias como señal.
- Herramienta de línea de comandos para correctores: el script `quickstart.py` permite invocar el modelo desde terminal (`python quickstart.py "frase"`) e imprimir cada paso del proceso de edición, útil para depuración y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con ONNX Runtime en fp32.
- GPU recomendadas: no requiere GPU; el diseño es explícitamente on-device y CPU-only.
- Cabe en GPU consumer: sí, pero no es el objetivo de despliegue; el modelo está pensado para ejecutarse sin GPU.
- Opciones de despliegue: ONNX Runtime (vía `onnxruntime`), script `quickstart.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 1,4 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de corrección gramatical para noruego bokmål en la información proporcionada. El modelo se basa en `NbAiLab/nb-bert-base` del National Library of Norway (CC BY 4.0), que es un encoder BERT, no un corrector gramatical, por lo que no es una alternativa directa. No disponible para una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo cubre noruego bokmål; el nynorsk queda explícitamente fuera del alcance.
- Entrenamiento exclusivamente sintético: los errores se generan con reglas escritas a mano, por lo que los errores reales no cubiertos por esas reglas pueden no detectarse.
- El modelo solo propone ediciones locales y nunca parafrasea; no corrige errores que requieran reescritura de la estructura de la frase.
- Tiene fallos conocidos documentados por el autor, como no corregir `og` por `å` tras `med`.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede proponer ediciones incorrectas en contextos ambiguos; la cabeza de detección de errores y el 10 % de frases limpias en entrenamiento mitigan los falsos positivos.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; el modelo base NB-BERT es también CC BY 4.0.
- El modelo está pensado para inferencia en dispositivo; no se documentan límites de longitud de contexto ni de rendimiento en producción.
- La versión publicada es la 2.1.1; se recomienda fijar `revision="v2.1.1"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-no
- Versión etiquetada v2.1.1: https://huggingface.co/proofbird/gector-bert-no/tree/v2.1.1
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset Wikipedia (20231101.no): https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.ipynb
- Script quickstart.py: https://huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.py
