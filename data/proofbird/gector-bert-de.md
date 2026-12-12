# proofbird/gector-bert-de

## Resumen

`gector-bert-de` es un modelo de correccion gramatical del aleman desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `dbmdz/bert-base-german-cased` (BERT base, 12 capas, 768 dimensiones ocultas, ~110 M de parametros) al que se anaden dos cabezas: una de etiquetado de ediciones con 5.000 etiquetas y otra de deteccion de errores. El modelo se distribuye en formato ONNX fp32 y forma parte del asistente de escritura Proofbird, que lo publica para que cualquiera pueda inspeccionar lo que se ejecuta en su maquina.

A diferencia de un modelo generativo, GECToR no reescribe el texto: para cada token predice una etiqueta de edicion (mantener, borrar, reemplazar por una palabra, anadir una palabra, cambiar mayusculas, cambiar la forma verbal, restaurar una dieresis) y aplica las ediciones de forma iterativa, reetiquetando la frase hasta cinco veces. Esto acota el alcance de la correccion a ediciones locales y evita parafrasis no deseadas, algo relevante en un corrector que debe ser predecible y auditable.

El modelo cubre errores frecuentes del aleman: concordancia sujeto-verbo en presente y pasado, mayusculas de sustantivos, dieresis ausentes, uso de `ß` tras vocal larga o diptongo, `das`/`dass` tras coma, palabras duplicadas y mayusculas de inicio de frase. La version publicada es la 2.5.1 (run `2026-12-05-2120`), con licencia Apache 2.0 y un unico idioma soportado, el aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GECToR (etiquetado de secuencias) sobre encoder BERT base; cabezas de etiquetado de ediciones y de deteccion de errores |
| Parametros totales | ~110 M (heredados de `dbmdz/bert-base-german-cased`; no se detalla el recuento exacto de las cabezas en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del encoder BERT base, tipicamente 512 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | exportacion ONNX fp32; no se documentan otras precisiones |
| Idiomas soportados | aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema GECToR: un encoder transformer bidireccional (BERT base en variante cased para aleman) que produce representaciones contextuales por token, sobre las que se monta una cabeza de clasificacion con 5.000 etiquetas de edicion y una cabeza auxiliar de deteccion de errores. En inferencia, el modelo predice una etiqueta por token, aplica las ediciones resultantes, vuelve a etiquetar la frase corregida y repite el proceso hasta cinco iteraciones, lo que permite corregir errores que solo se hacen visibles tras una primera edicion.

El entrenamiento es exclusivamente sintetico, con 3.250.000 frases antes del filtro ortografico, procedentes de tres fuentes: 1.500.000 frases de Wikipedia en aleman (`wikimedia/wikipedia`, `20231101.de`), 1.500.000 frases de los procedimientos del Parlamento Europeo (Europarl, sesiones anteriores a junio de 2011, via OPUS) y 250.000 frases de Tatoeba. Se excluyeron las frases con ortografia anterior a la reforma de 1996 (`daß`, `muß`, `Beschluß`) para que el modelo aprenda una unica direccion, de la ortografia antigua a la nueva. La corrupcion se genero con reglas de error escritas a mano, en su mayoria un error por frase independientemente de su longitud, dejando aproximadamente un 10% de frases limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se valido sobre texto real y se ajusto cuando el "error" introducido tambien aparecia como aleman correcto (por ejemplo, `die die`, `das das` o `sie sie`, el participio de un verbo inseparable en tercera persona como `wird erklärt`, o una dieresis eliminada que forma otra palabra como `hörten` → `horten`).

## Capacidades

- Correccion de concordancia sujeto-verbo en presente y pasado, incluso con el sujeto separado del verbo por varios sintagmas (`Die Ergebnisse der Studie zeigt` → `zeigen`).
- Concordancia de persona tras `du` e `ihr` (`Du hat` → `hast`, `Ihr ist` → `seid`).
- Mayusculas de sustantivos (`keine zeit` → `Zeit`) y mayusculas al inicio de frase.
- Restauracion de dieresis ausentes (`Ich hore` → `höre`, `sehr schon` → `schön`).
- Uso de `ß` tras vocal larga o diptongo (`Strasse` → `Straße`, `weiss` → `weiß`) y normalizacion de grafias previas a la reforma de 1996 (`daß` → `dass`).
- Distincion `das`/`dass` tras coma en ambas direcciones, tambien en frases largas.
- Correccion de confundibles frecuentes, palabras duplicadas (`Hast du du` → `Hast du`) y `nicht war` → `nicht wahr`.
- Deteccion de errores aislados en frases de 40 palabras o mas con una tasa cercana a la de frases cortas.
- Salida con sugerencias posicionadas: cada correccion incluye `start`, `length`, `original` y `replacement` sobre el texto del usuario, apta para subrayar y ofrecer la correccion.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un corrector de ediciones locales, no un modelo generativo.

## Casos de uso

- Correccion ortografica y gramatical en local dentro de un editor de texto: el modelo ONNX fp32 se ejecuta en CPU sin GPU ni clave de API, de modo que el texto del usuario no sale de su maquina; encaja en asistentes de escritura de escritorio o web con privacidad estricta.
- Revision de concordancia en documentacion tecnica en aleman: detecta casos como `Die Kommission haben` → `hat` o `Die Mitgliedstaaten muss` → `müssen`, frecuentes cuando se editan tablas o listas y el sujeto queda lejos del verbo.
- Normalizacion ortografica de corpus: al aprender la direccion de la ortografia anterior a 1996 a la vigente, puede aplicarse a textos historicos o digitalizados para unificar `daß`, `muß` o `Beschluß` hacia la norma actual.
- Correccion de textos de estudiantes o aprendices de aleman: las sugerencias posicionadas (`start`, `length`, `original`, `replacement`) permiten mostrar subrayados y explicar el cambio sin reescribir la frase del alumno, lo que encaja en herramientas de aprendizaje de idiomas.
- Preprocesado en pipelines de NLP: como paso previo a traduccion automatica, analisis sintactico o busqueda, el modelo puede limpiar errores locales de mayusculas, dieresis y concordancia sin alterar el contenido lexico de la frase.
- Correccion de borradores en entornos sin conectividad: al ejecutarse sobre ONNX Runtime en CPU, es adecuado para aplicaciones de escritorio o moviles que deben funcionar sin red y con latencia predecible.
- Control de calidad de subtitulos o transcripciones en aleman: corrige palabras duplicadas, mayusculas de sustantivos y dieresis perdidas, errores tipicos de transcripcion automatica, manteniendo intacto el resto del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y esta pensado para ejecutarse sin GPU mediante ONNX Runtime; el repositorio ocupa 2,7 GB.
- VRAM estimada para inferencia: no aplica en el caso documentado (CPU); no se proporcionan cifras de VRAM para ejecucion en GPU.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU.
- Cabe en GPU de consumo: no se documenta; el caso de uso declarado es on-device en CPU.
- Opciones de despliegue: ONNX Runtime (via `quickstart.py` del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no encajan con un etiquetador ONNX de este tipo.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-de` | ~110 M (BERT base) | no disponible | GECToR sobre BERT aleman, ONNX fp32, on-device | Apache 2.0 | Hugging Face |
| `dbmdz/bert-base-german-cased` | ~110 M | no disponible | Encoder BERT base aleman (modelo base, sin correccion) | MIT | Hugging Face |
| Correctores generativos multilingues (p. ej. basados en LLM) | variable | variable | Reescritura generativa | variable | variable |

La comparacion cuantitativa con otros correctores gramaticales del aleman no esta disponible en la informacion proporcionada; no se han publicado resultados de benchmarks que permitan contrastar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo corrige errores locales mediante ediciones por token; no parafrasea ni reestructura frases, por lo que no aborda problemas de estilo, coherencia o registro.
- Entrenamiento exclusivamente sintetico: los errores aprendidos provienen de reglas escritas a mano, de modo que patrones de error reales no cubiertos por esas reglas pueden pasar desapercibidos.
- Idioma unico: solo aleman; no hay soporte multilingue.
- Riesgo de falsos positivos en construcciones correctas: el autor documenta que respeta repeticiones correctas (`Ist das das Haus von Anna?`), sustantivo seguido de su propio verbo (`Wir müssen das Lernen lernen`), el Konjunktiv I en subordinada propia (`Man nehme zwei Eier`) y el texto escrito integramente con `ss` en lugar de `ß` (ortografia suiza), pero no se detalla la tasa de error en produccion.
- La longitud de contexto no esta documentada; frases muy largas pueden superar la ventana del encoder y requerir segmentacion.
- Riesgo de alucinacion: bajo en el sentido generativo, ya que el modelo no produce texto libre, pero puede proponer ediciones incorrectas en contextos ambiguos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base `dbmdz/bert-base-german-cased` es MIT, compatible con ese uso.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del conjunto de validacion descrito.
- El repositorio ocupa 2,7 GB en fp32, un tamano considerable para despliegue en dispositivos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-de
- Version fijada v2.5.1: https://huggingface.co/proofbird/gector-bert-de/tree/v2.5.1
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.ipynb
- Script `quickstart.py`: https://huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.py
- Modelo base: https://huggingface.co/dbmdz/bert-base-german-cased
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- OPUS (Europarl): https://opus.nlpl.eu/
- Tatoeba: https://tatoeba.org
- Sitio del producto: https://proofbird.app
