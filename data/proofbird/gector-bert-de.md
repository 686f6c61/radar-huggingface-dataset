# proofbird/gector-bert-de

## Resumen

`gector-bert-de` es un modelo de corrección gramatical del alemán desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `dbmdz/bert-base-german-cased` del equipo MDZ de la Biblioteca Estatal de Baviera, exportado a ONNX en fp32 para ejecutarse en CPU. El modelo no reescribe texto: predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, modificar la forma verbal, restaurar diéresis) y aplica las ediciones de forma iterativa hasta cinco veces.

La relevancia del modelo reside en su enfoque on-device: se distribuye públicamente para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina, sin necesidad de GPU ni de clave de API. El repositorio ocupa 2,3 GB y la versión etiquetada como `v2.3.1` es la que descarga la aplicación Proofbird.

El modelo cubre errores típicos del alemán: concordancia sujeto-verbo (incluidos sujetos alejados del verbo), mayúsculas en sustantivos, diéresis ausentes, uso de `ß` tras vocal larga o diptongo, distinción `das`/`dass`, palabras duplicadas y confusables frecuentes. Está entrenado exclusivamente con datos sintéticos generados a partir de reglas de error escritas a mano sobre texto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabeza de etiquetado de 5 000 etiquetas de edición y cabeza de detección de errores; esquema GECToR |
| Parametros totales | no disponible (modelo base BERT base: ~110 M; no se especifica el total con las cabezas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens; no se confirma en la model card) |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | alemán (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); modelo base en safetensors vía `dbmdz/bert-base-german-cased` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en modo cased al que se añaden dos cabezas, una de etiquetado con 5 000 etiquetas de edición y otra de detección de errores. En lugar de generar una reescritura completa, el tagger propone ediciones locales por token que se aplican y se vuelven a etiquetar hasta cinco iteraciones. Esta arquitectura evita la paráfrasis y limita los cambios a correcciones puntuales, lo que facilita ofrecer sugerencias con posición de carácter, texto original y reemplazo.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases antes del filtro ortográfico: 1 500 000 de Wikipedia alemana (`wikimedia/wikipedia`, `20231101.de`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl, sesiones anteriores a junio de 2011, vía OPUS) y 250 000 de Tatoeba. Se excluyeron las frases con ortografía anterior a la reforma de 1996 para que el modelo aprenda una única dirección (de ortografía antigua a nueva). La corrupción se realizó con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % de las frases permanece limpio para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se ajustó cuando el "error" generado también aparecía como alemán correcto (por ejemplo, `die die`, `das das`, `sie sie`, o un participio que coincide con la tercera persona de un verbo inseparable como `wird erklärt`).

## Capacidades

- Corrección de concordancia sujeto-verbo, incluidos casos con el sujeto alejado del verbo (`Die Kinder spielt` → `spielen`, `Die Ergebnisse der Studie zeigt` → `zeigen`).
- Corrección de la persona verbal tras `du` e `ihr` (`Du hat` → `hast`, `Ihr ist` → `seid`).
- Capitalización de sustantivos (`keine zeit` → `Zeit`) y al inicio de frase.
- Restauración de diéresis ausentes (`Ich hore` → `höre`, `sehr schon` → `schön`).
- Uso de `ß` tras vocal larga o diptongo (`Strasse` → `Straße`, `weiss` → `weiß`, `abschliessen` → `abschließen`).
- Normalización de grafías anteriores a la reforma de 1996 (`daß` → `dass`).
- Distinción `das`/`dass` tras coma en ambas direcciones, incluso en frases largas.
- Corrección de `nicht war` → `nicht wahr`, confusables frecuentes y palabras duplicadas (`Hast du du` → `Hast du`).
- Detección de errores en frases de 40 palabras o más con una tasa casi tan alta como en frases cortas.
- Respeta repeticiones correctas (`Ist das das Haus von Anna?`, `Daher lehnen sie sie ab.`), sustantivo seguido de su propio verbo (`Wir müssen das Lernen lernen`), el Konjunktiv I en oraciones independientes (`Man nehme zwei Eier`, `Er sagt, er habe keine Zeit`) y textos escritos íntegramente con `ss` en lugar de `ß` (ortografía suiza).
- Salida con posiciones de carácter (`start`, `length`), texto original y reemplazo, apta para subrayar y ofrecer la corrección en una interfaz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el sistema operativo: el modelo corre en CPU vía ONNX Runtime sin GPU ni clave de API, por lo que puede empaquetarse en una extensión o aplicación de escritorio que corrija mientras el usuario escribe, con la ventaja de que el texto no sale del dispositivo.
- Corrección de borradores en alemán para hablantes no nativos: las sugerencias con posición de carácter permiten subrayar el error y ofrecer el reemplazo, útil en entornos educativos o de aprendizaje de idiomas donde se quiere señalar el error sin reescribir la frase del alumno.
- Preprocesado de corpus alemanes: normalización de mayúsculas, diéresis y `ß` en textos digitalizados o generados por OCR antes de indexarlos o entrenar otros modelos, aprovechando que el modelo solo aplica ediciones locales y no parafrasea.
- Revisión de textos administrativos o periodísticos: la cobertura de concordancia con sujetos alejados del verbo y de `das`/`dass` en frases largas encaja con registros formales de frase extensa, como comunicados o documentación.
- Filtrado de calidad en pipelines de generación de texto en alemán: al detectar y corregir errores locales sin reescribir, puede usarse como paso de post-proceso sobre salidas de modelos generativos para eliminar fallos de concordancia y diéresis.
- Integración en editores de código o documentación técnica en alemán: corrección de comentarios y documentación sin depender de servicios en la nube, con la licencia Apache 2.0 que permite uso comercial.
- Corrección en tiempo real en aplicaciones de chat o mensajería: la inferencia en CPU con un solo archivo ONNX permite latencias bajas en dispositivos de consumo, sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con ONNX Runtime en fp32.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. No se documentan requisitos mínimos de CPU ni de memoria RAM.
- Cabe en GPU de consumo: sí, aunque no es su objetivo; el modelo base BERT base (~110 M de parámetros) más las cabezas ocupa poco espacio en memoria.
- Opciones de despliegue: ONNX Runtime (documentado en la model card, con `pip install onnxruntime tokenizers huggingface_hub`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card no proporciona cifras de latencia ni de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-de` | no disponible (base BERT ~110 M) | no disponible | GECToR + BERT alemán, ONNX CPU | Apache 2.0 | Hugging Face |
| `dbmdz/bert-base-german-cased` | ~110 M | 512 tokens (BERT estándar) | Encoder BERT alemán sin cabeza GEC | MIT | Hugging Face |
| Otros correctores GECToR para alemán | no disponible | no disponible | GECToR sobre encoder alemán | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de `gector-bert-de` con alternativas de la misma categoría. La comparación con `dbmdz/bert-base-german-cased` es estructural (es su encoder base), no de rendimiento en corrección gramatical.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos generados por reglas de error escritas a mano; los errores reales que no siguen esos patrones pueden no detectarse.
- Solo cubre alemán; no soporta otros idiomas.
- El tagger solo propone ediciones locales y nunca parafrasea, por lo que no corrige problemas de estilo, estructura oracional ni errores que requieran reescritura.
- No se documentan sesgos específicos, pero al entrenarse con Wikipedia, Europarl y Tatoeba puede heredar sesgos de registro y de dominio de esas fuentes.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero puede proponer ediciones incorrectas en contextos ambiguos o en variedades del alemán distintas de la estándar.
- Respeta deliberadamente el texto escrito íntegramente con `ss` en lugar de `ß` (ortografía suiza), lo que puede ser una limitación si se espera normalización a la norma alemana.
- No se documentan restricciones de licencia para uso comercial: la licencia es Apache 2.0, que permite uso comercial.
- No se documentan requisitos de contexto ni límites de longitud de entrada en la model card; el modelo base BERT admite 512 tokens, pero no se confirma en la documentación del modelo.
- El repositorio ocupa 2,3 GB, lo que puede ser relevante para despliegues con restricciones de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-de
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/dbmdz/bert-base-german-cased
- Dataset Wikipedia alemán: https://huggingface.co/datasets/wikimedia/wikipedia
- OPUS (Europarl): https://opus.nlpl.eu/
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.ipynb
- Etiqueta de versión v2.3.1: https://huggingface.co/proofbird/gector-bert-de/tree/v2.3.1
