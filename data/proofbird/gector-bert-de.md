# proofbird/gector-bert-de

## Resumen

`gector-bert-de` es un modelo de corrección gramatical del alemán desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sobre CPU. Se basa en un encoder `dbmdz/bert-base-german-cased` (BERT base, 110 millones de parámetros, cased) al que se añade una cabeza de etiquetado secuencial con 1.913 etiquetas de edición y una cabeza de detección de errores, siguiendo el enfoque GECToR. El modelo se distribuye en formato ONNX (fp32) y su pipeline es `token-classification`.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar por una palabra, añadir palabra o coma, cambiar mayúsculas, cambiar forma verbal, restaurar diéresis, unir dos palabras) y aplica las ediciones hasta cinco iteraciones. Su relevancia actual radica en que permite integrar corrección gramatical alemana de forma local, sin API ni GPU, en asistentes de escritura como Proofbird, con sugerencias posicionadas a nivel de carácter para subrayar y ofrecer la corrección.

La versión actual es la 2.6.0 (run `2026-12-12-2006`, tag `v2.6.0`), con 355 descargas y 1 like en Hugging Face. El repositorio ocupa 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (cased) con cabeza de etiquetado GECToR de 1.913 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | 110 millones (BERT base; no se desglosa el tamaño de las cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación ONNX en fp32 (el repo incluye una variante cuantizada del modelo base, según los tags) |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base cased de `dbmdz/bert-base-german-cased` (MIT, del equipo MDZ Digital Library de la Biblioteca Estatal de Baviera) sobre el que se montan dos cabezas, una de etiquetado con 1.913 etiquetas de edición y otra de detección de errores. En inferencia, cada token recibe una etiqueta de edición y las ediciones se aplican iterativamente, re-etiquetando la frase hasta cinco veces. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento se realizó exclusivamente con datos sintéticos a partir de tres fuentes, con 3.250.000 frases antes del filtro ortográfico: 1.500.000 frases de Wikipedia en alemán (`wikimedia/wikipedia`, `20231101.de`) y 1.500.000 frases de los procedimientos del Parlamento Europeo (Europarl, sesiones anteriores a junio de 2011, vía OPUS), que aportan primera y segunda persona, preguntas, argumentación y frases largas. La model card se corta en la descripción de la tercera fuente, por lo que no se detalla su composición ni si hubo etapas de RLHF o DPO. Tampoco se especifican el número total de tokens de entrenamiento ni la longitud de contexto usada.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado, incluso con sujeto nominal alejado del verbo (`Die Kinder spielt` → `spielen`, `Die Kommission haben` → `hat`, `Die Ergebnisse der Studie zeigt` → `zeigen`).
- Corrección de la persona verbal tras `du` e `ihr` (`Du hat` → `hast`, `Ihr ist` → `seid`).
- Corrección de artículos, género y caso tras preposición (`der Haus` → `das`, `mit den Hund` → `dem`, `von meine Schwester` → `meiner`), y de preposiciones unidas a artículo incorrecto (`zur Bahnhof` → `zum`).
- Corrección de `viel`/`viele` y `worden`/`geworden`.
- Corrección de palabras homófonas (`Seit ihr schon da?` → `Seid`, `wieder`/`wider`, `nicht war` → `nicht wahr`).
- Corrección de `das`/`dass` tras coma en ambos sentidos, también en frases largas, y de `wie` tras comparativo (`größer wie ihr Bruder` → `als`).
- Inserción de comas ausentes antes de `dass`, `weil`, `ob`, `wenn`, `obwohl` y otras palabras que abren subordinada.
- Corrección ortográfica reglada: mayúsculas en sustantivos e inicio de frase, diéresis ausentes, `ß` tras vocal larga o diptongo (`Strasse` → `Straße`), grafías anteriores a la reforma de 1996 (`daß` → `dass`), compuestos escritos separados y palabras duplicadas.
- Detección de errores en frases de 40 palabras o más con una tasa casi igual a la de frases cortas.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un etiquetador secuencial de corrección gramatical.
- Capacidad multilingüe limitada al alemán.

## Casos de uso

- Asistente de escritura en el navegador o en el escritorio: el modelo se ejecuta en CPU vía ONNX Runtime sin API ni GPU, por lo que puede integrarse en un editor de texto para corregir en tiempo real mientras el usuario escribe, devolviendo sugerencias con posición de carácter para subrayarlas.
- Corrección de correos y documentos profesionales en alemán: detecta concordancias sujeto-verbo, casos tras preposición, `das`/`dass` y comas en subordinadas, errores frecuentes en textos formales.
- Revisión de textos académicos o periodísticos: la capacidad de encontrar errores en frases de 40 palabras o más lo hace adecuado para párrafos largos con subordinadas, donde los correctores basados en reglas fallan.
- Normalización ortográfica de corpus: puede aplicarse en pipelines de preprocesado para restaurar diéresis, `ß` y mayúsculas en textos alemanes antes de entrenar otros modelos.
- Corrección de textos de hablantes no nativos: cubre errores típicos de aprendices (género de artículos, caso tras preposición, `wie`/`als`, palabras homófonas) sin reescribir el estilo.
- Integración en herramientas de accesibilidad: al ser local y ligero en CPU, permite ofrecer corrección gramatical en entornos sin conexión o con requisitos de privacidad, sin enviar el texto a servidores externos.
- Filtrado de calidad en plataformas de contenido generado por usuarios: puede marcar errores gramaticales y ortográficos en comentarios o publicaciones en alemán antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 y está diseñado para ejecutarse en CPU sin GPU, según la model card.
- VRAM estimada: no aplica en el modo previsto (CPU); en GPU, un BERT base fp32 requiere aproximadamente 0,5-1 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles; el caso de uso declarado es on-device en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1-2 GB de memoria podría ejecutar un BERT base, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (vía `onnxruntime`, `tokenizers` y `huggingface_hub`), con el script `quickstart.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-de` | 110 M (BERT base) | No disponible | Corrección gramatical alemana (GECToR, ONNX) | Apache 2.0 | Hugging Face, on-device CPU |
| `dbmdz/bert-base-german-cased` | 110 M | No disponible | Encoder base alemán (no es corrector) | MIT | Hugging Face |
| Correctores GECToR multilingües (p. ej. variantes de Grammarly) | No disponible | No disponible | Corrección gramatical | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Solo corrige ediciones locales: no parafrasea ni reescribe frases, por lo que no mejora el estilo ni la claridad más allá de errores puntuales.
- Entrenado exclusivamente con datos sintéticos; el rendimiento en texto real fuera de las distribuciones de Wikipedia y Europarl no está documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precisión o recall.
- Idioma limitado al alemán; no soporta otros idiomas.
- Puede dejar sin corregir errores en construcciones que no cubre (por ejemplo, Konjunktiv I de instrucciones y discurso indirecto, repeticiones correctas como `Ist das das Haus von Anna?`, o textos escritos íntegramente con `ss` en lugar de `ß` al estilo suizo).
- Riesgo de falsos positivos en repeticiones legítimas o en usos válidos de formas verbales; la model card indica que el modelo respeta algunos casos, pero no se cuantifica la tasa de error.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base (MIT) y de los datos de entrenamiento (Wikipedia y Europarl tienen sus propias condiciones).
- El repositorio ocupa 3,2 GB, lo que puede ser pesado para despliegues con espacio limitado.
- La model card está incompleta en la sección de entrenamiento (se corta en la descripción de la tercera fuente de datos), por lo que faltan detalles sobre composición del dataset y posibles etapas de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-de
- Tag v2.6.0: https://huggingface.co/proofbird/gector-bert-de/tree/v2.6.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/dbmdz/bert-base-german-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- OPUS (Europarl): https://opus.nlpl.eu/
