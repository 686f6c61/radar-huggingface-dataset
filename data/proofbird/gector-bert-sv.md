# proofbird/gector-bert-sv

## Resumen

`gector-bert-sv` es un modelo de corrección gramatical del sueco (GEC, *grammatical error correction*) desarrollado por Proofbird, basado en la arquitectura GECToR y construido sobre el encoder `KBLab/bert-base-swedish-cased` (KB-BERT, de la Biblioteca Nacional de Suecia). En lugar de reescribir el texto, el modelo funciona como un etiquetador de secuencias (*token classification*) que predice una etiqueta de edición por token (mantener, borrar, sustituir, añadir, cambiar mayúsculas, cambiar terminaciones verbales, restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco pasadas. Se exporta a ONNX en fp32 para ejecutarse en CPU, sin GPU ni clave de API.

El modelo está pensado para corrección gramatical en dispositivo (*on-device*): es el motor de gramática de Proofbird, un asistente de escritura, y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. La versión actual es la 2.2.0 (run `2026-12-20-1720`), con licencia Apache 2.0, soporte exclusivo de sueco y un tamaño de repositorio de 1,5 GB. Su relevancia radica en que ofrece corrección gramatical local, privada y de bajo coste computacional para un idioma con menos recursos que el inglés, cubriendo errores específicos del sueco (género `en`/`ett`, concordancia adjetival, formas verbales, `de`/`dem`, compuestos, diacríticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado GECToR; 268 etiquetas de edicion y cabeza de deteccion de errores |
| Parametros totales | no disponible (modelo base: BERT-base sueco, ~110 M estimados, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportacion ONNX); no se documentan otras |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR (referencia arXiv:2007.01658): un encoder BERT-base en sueco cased (`KBLab/bert-base-swedish-cased`, CC0-1.0) sobre el que se montan dos cabezas, una de etiquetado con 268 etiquetas de edición y otra de detección de errores. El modelo no parafrasea ni reescribe: predice ediciones locales por token y las aplica de forma iterativa, reetiquetando la frase hasta cinco veces. Las ediciones incluyen mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas, cambiar la terminación de una palabra o la forma de un verbo, y restaurar diacríticos.

El entrenamiento es exclusivamente sintético, con 3 036 306 frases procedentes de tres fuentes: 1 500 000 frases de Wikipedia en sueco (`wikimedia/wikipedia`, versión `20231101.sv`, excluyendo artículos stub generados automáticamente), 1 500 000 frases de los procedimientos del Parlamento Europeo (la descripción de la model card se corta en este punto) y una tercera fuente no detallada en la información disponible. No se documenta el uso de RLHF ni DPO. Las formas verbales se tratan como una edición por verbo en toda su tabla de conjugación, lo que evita que el modelo se limite a los verbos más frecuentes del corpus.

## Capacidades

- Corrección gramatical del sueco mediante ediciones locales por token, sin parafraseo.
- Concordancia de género y número: `en`/`ett` (también a través de adjetivo), `den`/`det`, `denna`/`detta`, `någon`/`något`, `ingen`/`inget`, `vilken`/`vilket`, `annan`/`annat`, `min`/`mitt`.
- Formas adjetivales tras `en`/`ett`, tras palabra definida y antes de sustantivo, y tras `är`, `var`, `blir`; adverbios en `-t` tras verbo.
- Formas nominales: definido tras adjetivo definido, forma desnuda tras `denna`, plural tras numeral.
- Formas verbales: presente tras sujeto, infinitivo tras `att` o verbo auxiliar, supino tras `har`, infinitivo tras modal.
- Distinción `de`/`dem`, `att`/`och` ante infinitivo, `än` tras comparativo, `enda`/`ända`, `många`/`mycket`, `fler`/`mer`.
- Corrección ortográfica: compuestos separados, diacríticos ausentes (`å`, `ä`, `ö`), mayúsculas de meses, días, idiomas, nacionalidades y países, palabras duplicadas y mayúscula inicial de frase.
- Funciona sobre texto sin punto final.
- Salida con sugerencias posicionadas: cada sugerencia incluye `start`, `length`, `original` y `replacement` sobre el texto del usuario.
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales; es un etiquetador de secuencias para una tarea concreta.

## Casos de uso

- Asistentes de escritura integrados en el navegador o en el sistema operativo: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar el error y ofrecer la corrección sin enviar el texto a un servidor.
- Corrección de textos académicos o administrativos en sueco: cubre los errores más frecuentes de aprendices y hablantes nativos (género, concordancia, formas verbales) mediante ediciones locales que respetan el estilo del autor.
- Procesamiento por lotes de corpus suecos: al ser un modelo pequeño y ejecutable en CPU, puede aplicarse a grandes volúmenes de texto (por ejemplo, artículos de Wikipedia o actas parlamentarias) para limpieza ortográfica y gramatical previa a otras tareas de NLP.
- Herramientas de aprendizaje de sueco como segunda lengua: las sugerencias posicionadas con `original` y `replacement` permiten generar explicaciones y ejercicios centrados en los errores concretos del estudiante.
- Integración en editores de código o documentación técnica: corrección de comentarios y documentación en sueco sin depender de servicios en la nube, con latencia baja al ejecutarse en CPU.
- Filtrado de calidad en pipelines de datos: detección de errores gramaticales (cabeza de detección de errores) para marcar o descartar texto ruidoso antes de entrenar otros modelos.
- Uso en entornos con requisitos de privacidad: al ejecutarse en dispositivo, el texto no sale de la máquina, lo que encaja con sectores con restricciones de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU con ONNX Runtime); el repositorio ocupa 1,5 GB.
- GPU recomendadas: no necesaria; el modelo está exportado a ONNX fp32 para CPU.
- Cabe en GPU de consumo: no aplica, el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-sv` | no disponible (~BERT-base) | no disponible | Corrección gramatical del sueco (GECToR, ONNX CPU) | Apache 2.0 | Hugging Face |
| `KBLab/bert-base-swedish-cased` | ~110 M (estimado, no confirmado) | no disponible | Encoder base sueco (no es un corrector) | CC0-1.0 | Hugging Face |
| GECToR original (inglés) | ~BERT-base | no disponible | Corrección gramatical del inglés | no disponible en la información | arXiv:2007.01658 |

No se dispone de datos de rendimiento comparativo ni de otros correctores gramaticales del sueco en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta sueco (`sv`); no hay capacidades multilingües.
- El modelo solo propone ediciones locales: no parafrasea ni reescribe frases completas, por lo que errores de estructura o estilo quedan fuera de su alcance.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero puede aplicar ediciones incorrectas en contextos ambiguos; la model card indica que respeta construcciones válidas como `Det det handlar om är pengar`, `Var bor du?` o `Vi har varit där`.
- El entrenamiento es exclusivamente sintético, lo que puede introducir sesgos respecto a la distribución real de errores de los usuarios.
- La descripción del entrenamiento en la model card está incompleta en la información disponible (la tercera fuente de datos no se detalla).
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; el modelo base KB-BERT es CC0-1.0.
- La versión recomendada para producción es la etiquetada `v2.2.0`; conviene fijar `revision="v2.2.0"` para evitar cambios de versión.
- No se documentan requisitos de contexto máximo ni comportamiento con entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-sv
- Versión etiquetada: https://huggingface.co/proofbird/gector-bert-sv/tree/v2.2.0
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- Paper GECToR: https://arxiv.org/abs/2007.01658
- Aplicación Proofbird: https://proofbird.app
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.ipynb
- Script quickstart: https://huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.py
