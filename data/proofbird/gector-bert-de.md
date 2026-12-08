# proofbird/gector-bert-de

## Resumen

`gector-bert-de` es un modelo de corrección gramatical del alemán desarrollado por Proofbird, el equipo detrás de la aplicación de escritura del mismo nombre. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `dbmdz/bert-base-german-cased` y exportado a ONNX en fp32 para ejecutarse en CPU sin GPU ni clave de API. Su propósito es detectar y corregir errores locales de gramática y ortografía del alemán (concordancia sujeto-verbo, mayúsculas de sustantivos, diéresis, uso de ß, confusión das/dass, palabras duplicadas) sin reescribir ni parafrasear el texto del usuario.

La relevancia del modelo reside en su enfoque de despliegue: es la pieza que la aplicación Proofbird descarga y ejecuta en la máquina del usuario, y se publica para que cualquiera pueda auditar qué se ejecuta localmente. Frente a los correctores basados en LLM generativos, GECToR aplica ediciones puntuales sobre tokens, lo que reduce el riesgo de reescrituras no deseadas y permite ofrecer sugerencias ancladas a posiciones de carácter concretas.

El modelo se entrenó exclusivamente con datos sintéticos generados mediante reglas de error escritas a mano sobre texto real (Wikipedia, Europarl y Tatoeba), con unos 3,25 millones de frases antes del filtrado ortográfico. La versión actual es la 2.5.0 (run `2026-12-05-2120`), publicada bajo licencia Apache 2.0 y con soporte únicamente para alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base) con cabeza de etiquetado de secuencias GECToR (5 000 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (el encoder base `dbmdz/bert-base-german-cased` es de tipo base; el recuento exacto con cabezas no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con frases; se documenta buen rendimiento en frases de 40 o más palabras) |
| Tipos de cuantizacion | fp32 (exportación ONNX documentada); otras cuantizaciones no disponibles |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); repositorio de 2,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta GECToR: un encoder BERT que produce representaciones por token, sobre las que se sitúan dos cabezas, una de detección de errores y otra de etiquetado de ediciones con 5 000 etiquetas posibles (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal, restaurar diéresis). La inferencia es iterativa: se predicen las etiquetas, se aplican las ediciones, se vuelve a etiquetar la frase resultante y se repite hasta cinco veces. El modelo nunca parafrasea; solo propone ediciones locales.

El entrenamiento usó exclusivamente datos sintéticos: 1 500 000 frases de Wikipedia en alemán (`wikimedia/wikipedia`, `20231101.de`), 1 500 000 frases de los proceedings del Parlamento Europeo (Europarl, sesiones anteriores a junio de 2011, vía OPUS) y 250 000 frases de Tatoeba, hasta un total de 3 250 000 antes del filtro ortográfico. Las frases con ortografía anterior a la reforma de 1996 (`daß`, `muß`, `Beschluß`) se excluyeron para que el modelo aprenda una única dirección (de ortografía antigua a nueva). La corrupción se aplicó con reglas de error escritas a mano, en su mayoría una por frase independientemente de su longitud, dejando aproximadamente un 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se ajustó allí donde el "error" generado también aparecía como alemán correcto (por ejemplo, `die die`, `das das`, `sie sie`, o el participio de un verbo inseparable en tercera persona como `wird erklärt`). No se documenta RLHF ni DPO.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado, incluso con sujeto nominal alejado del verbo (`Die Kinder spielt` → `spielen`, `Die Ergebnisse der Studie zeigt` → `zeigen`).
- Concordancia de persona tras `du` e `ihr` (`Du hat` → `hast`, `Ihr ist` → `seid`).
- Capitalización de sustantivos (`keine zeit` → `Zeit`) y de inicio de frase.
- Restauración de diéresis ausentes (`Ich hore` → `höre`, `sehr schon` → `schön`).
- Uso de ß tras vocal larga o diptongo (`Strasse` → `Straße`, `weiss` → `weiß`) y normalización de grafías anteriores a 1996 (`daß` → `dass`).
- Distinción `das` / `dass` tras coma en ambas direcciones, también en frases largas.
- Corrección de `nicht war` → `nicht wahr`, confundibles habituales y palabras duplicadas (`Hast du du` → `Hast du`).
- Detección de errores en frases de 40 o más palabras con una tasa casi tan alta como en frases cortas.
- Generación de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado e inserción en un editor.
- No altera repeticiones correctas (`Ist das das Haus von Anna?`), sustantivo seguido de su propio verbo (`Wir müssen das Lernen lernen`), Konjunktiv I en oración propia (`Man nehme zwei Eier`, `Er sagt, er habe keine Zeit`) ni texto escrito íntegramente con `ss` en lugar de `ß` (ortografía suiza).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector especializado, no un modelo conversacional.

## Casos de uso

- Corrección en tiempo real dentro de un editor de texto o procesador de textos: el modelo devuelve sugerencias ancladas a posiciones de carácter, de modo que el editor puede subrayar el error y ofrecer el reemplazo sin reescribir el resto del párrafo.
- Asistente de escritura en el navegador o en aplicaciones de escritorio: al ejecutarse en ONNX Runtime sobre CPU, puede integrarse en una extensión o app sin enviar el texto del usuario a un servidor, lo que facilita el cumplimiento de requisitos de privacidad.
- Revisión de correos y comunicaciones profesionales en alemán: corrige concordancias y mayúsculas de sustantivos en textos de registro formal, un tipo de error frecuente en hablantes no nativos.
- Preprocesado de corpus alemanes: normaliza ortografía anterior a la reforma de 1996 y unifica el uso de ß antes de alimentar otros pipelines de NLP o de entrenar modelos.
- Corrección de subtítulos y transcripciones: las transcripciones de ASR suelen perder diéresis y mayúsculas; el modelo restaura `müde`, `schön` o `Zeit` sin tocar el contenido léxico.
- Herramienta de apoyo a la enseñanza de alemán como lengua extranjera: las sugerencias con posición y reemplazo permiten generar ejercicios o feedback explicativo sobre errores concretos de concordancia y ortografía.
- Filtrado de calidad en plataformas de contenido generado por usuarios: aplicar el modelo como paso de revisión sobre comentarios o publicaciones en alemán para detectar errores evidentes antes de la publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el comportamiento (por ejemplo, que detecta un error en frases de 40 o más palabras casi con la misma frecuencia que en frases cortas), pero no incluye métricas numéricas como MMLU, HumanEval o GSM8K, que por otra parte no aplican a un corrector gramatical.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse sin GPU; el repositorio ocupa 2,7 GB, aunque el peso del encoder BERT base en fp32 ronda los 440 MB y el resto corresponde a la cabeza de 5 000 etiquetas y artefactos del repo.
- VRAM estimada: no aplica en el modo documentado (CPU). En GPU, una BERT base en fp32 requiere del orden de 1-2 GB de VRAM, aunque no se documenta soporte GPU oficial.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU y despliegue on-device.
- Cabe en cualquier ordenador de consumo: al ser una BERT base, puede ejecutarse en CPU de portátil; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (documentado en `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. La inferencia es iterativa (hasta cinco pasadas de etiquetado por frase), lo que condiciona la latencia final.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia estructural, se puede comparar con el propio encoder base y con correctores GECToR multilingües, aunque sin cifras de rendimiento:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-de` | GECToR sobre BERT base, ONNX | no disponible | no disponible | Apache 2.0 | Hugging Face, on-device |
| `dbmdz/bert-base-german-cased` | BERT base alemán (encoder base del anterior) | base (no disponible el recuento exacto) | 512 tokens (estándar BERT) | MIT | Hugging Face |
| Correctores GECToR multilingües (p. ej. variantes sobre XLM-R) | GECToR sobre encoder multilingüe | no disponible | no disponible | variable | Hugging Face |

No se han publicado comparativas de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Solo corrige errores locales: no reescribe, no parafrasea y no detecta problemas de estilo, coherencia o estructura del discurso.
- Entrenado exclusivamente con datos sintéticos generados por reglas; los errores reales que no estén cubiertos por esas reglas pueden pasar desapercibidos.
- Solo soporta alemán; no hay capacidades multilingües.
- Riesgo de falsos positivos en construcciones correctas que se parezcan a un error, aunque la model card documenta protecciones explícitas para repeticiones, Konjunktiv I y ortografía suiza.
- No se documentan sesgos específicos, pero al entrenarse con Wikipedia, Europarl y Tatoeba puede heredar el sesgo de registro de esas fuentes (predominantemente enciclopédico y parlamentario).
- La inferencia iterativa de hasta cinco pasadas puede aumentar la latencia en frases largas o con muchos errores.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar las licencias de los datos de entrenamiento (Wikipedia, Europarl vía OPUS, Tatoeba) si se redistribuye el modelo.
- La versión debe fijarse con `revision="v2.5.0"` para reproducibilidad; las versiones anteriores permanecen disponibles bajo sus propias etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-de
- Versión fijada v2.5.0: https://huggingface.co/proofbird/gector-bert-de/tree/v2.5.0
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/dbmdz/bert-base-german-cased
- Dataset Wikipedia en alemán: https://huggingface.co/datasets/wikimedia/wikipedia
- OPUS (Europarl): https://opus.nlpl.eu/
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.ipynb
