# proofbird/gector-bert-en

## Resumen

`gector-bert-en` es un modelo de corrección gramatical del inglés desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sin GPU ni clave de API. Se trata de un tagger secuencial de estilo GECToR construido sobre el encoder `google-bert/bert-base-cased`, exportado a ONNX en fp32 para inferencia en CPU. En lugar de reescribir el texto, predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o forma verbal) y aplica las ediciones de forma iterativa hasta cinco pasadas.

El modelo forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina. La versión actual es la 2.3.0 (run `2026-12-04-2102`), con licencia Apache-2.0 y un repositorio de 1,3 GB.

Su relevancia radica en el despliegue local: un corrector gramatical con arquitectura transformer (BERT-base, 12 capas) que cabe en CPU y ofrece sugerencias con posición de carácter sobre el texto original, lo que facilita integrarlo en editores y aplicaciones de escritura sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (GECToR-style sequence tagger) con cabeza de etiquetado de 1 457 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (base `bert-base-cased`, 12 capas; el recuento exacto con cabezas no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se declara en la model card) |
| Tipos de cuantizacion | Exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (variantes americana y británica; la ortografía se delega al corrector ortográfico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |
| Modelo base | google-bert/bert-base-cased |
| Version | 2.3.0 (run 2026-12-04-2102, tag `v2.3.0`) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT-base-cased al que se añaden una cabeza de etiquetado con 1 457 etiquetas de edición y una cabeza de detección de errores. La corrección es iterativa: se etiqueta la frase, se aplican las ediciones y se vuelve a etiquetar hasta cinco veces. El tagger solo propone ediciones locales (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar forma verbal); nunca parafrasea. Cada sugerencia expone posición de carácter (`start`, `length`), texto original y reemplazo.

El entrenamiento es exclusivamente sintético, a partir de tres fuentes: 1 500 000 frases de Wikipedia en inglés (`wikimedia/wikipedia`, `20231101.en`), frases de los procedimientos del Parlamento Europeo (Europarl v10, sesiones anteriores a junio de 2011) y frases de Tatoeba. Las frases se corrompen con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y aproximadamente un 10 % permanecen limpias para que el modelo aprenda a no tocar texto correcto. Las reglas solo reemplazan o duplican palabras; ninguna elimina una palabra, por lo que el modelo no aprende a insertar. Los datos se verificaron para evitar contradicciones y se añadieron frases reales con patrones concretos (there como lugar, they're y you're ante verbo o adjetivo, its e it's, than tras comparativo, plurales irregulares, imperativos) junto con plantillas para las formas necesarias.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con el sujeto alejado del verbo (`The results shows` → `show`).
- Corrección de tiempos verbales y formas de participio (`have went` → `have gone`).
- Uso de `a`/`an` y plurales tras numeral (`two touchdown` → `touchdowns`).
- Plurales irregulares (`The mouses ran away` → `mice`, `Two knifes` → `knives`).
- Desambiguación de confundibles (`their`/`there`/`they're`, `your`/`you're`, `its`/`it's`, `then`/`than`, `to`/`too`).
- Detección de palabras duplicadas y capitalización al inicio de frase.
- Corrección de errores de registro cotidiano en preguntas, imperativos y primera y segunda persona (`Does the machines work` → `Do`, `Opens the window` → `Open`).
- Funciona sobre texto sin punto final y localiza un único error en frases largas con una frecuencia similar a las cortas.
- Compatible con inglés americano y británico: deja la ortografía al corrector ortográfico y, con las guardas, mantiene el verbo plural con sustantivos colectivos (`The team are playing`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector gramatical especializado.

## Casos de uso

- Asistente de escritura en el navegador o en el editor: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Corrección en aplicaciones de escritorio y móviles: al no requerir GPU ni clave de API, puede empaquetarse en un cliente ligero que corrija mientras el usuario escribe.
- Revisión de textos académicos y profesionales en inglés: corrige concordancia, tiempos verbales y confundibles en frases largas, un escenario frecuente en informes y artículos.
- Preprocesado de datos para pipelines de NLP: limpieza gramatical de corpus en inglés antes de tareas posteriores (clasificación, extracción de información) sin coste de API.
- Herramientas de aprendizaje de inglés: al devolver el original y el reemplazo por separado, permite mostrar al estudiante qué cambió y por qué, útil en ejercicios de escritura.
- Integración en correctores ortográficos existentes: el modelo deja la ortografía al spell checker y se centra en gramática, por lo que se combina con correctores ortográficos sin solaparse.
- Corrección de textos sin puntuación final o de registro conversacional (preguntas, imperativos), habitual en chats y borradores rápidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 precisamente para ejecutarse en CPU, sin GPU.
- VRAM estimada: no aplica en el caso CPU; para despliegue en GPU no se documentan requisitos.
- GPU recomendadas: no disponible (el diseño es on-device en CPU).
- Cabe en GPU de consumo: no es el objetivo declarado; el modelo está pensado para CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` con `onnxruntime`, `tokenizers` y `huggingface_hub`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la corrección es iterativa hasta cinco pasadas de etiquetado.
- Repositorio de 1,3 GB; el fichero de pesos ONNX fp32 se descarga con `hf_hub_download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-en | BERT-base (recuento exacto no disponible) | no disponible | GECToR sobre BERT, ONNX CPU, ediciones locales | Apache-2.0 | Hugging Face, on-device |
| Modelos GECToR originales | BERT-base | no disponible | Sequence tagging con etiquetas de edición | no disponible en la informacion | Repositorios de investigación |
| Correctores gramaticales basados en seq2seq (p. ej. T5) | Variable | Variable | Reescritura generativa | Variable | Variable |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo corrige inglés; no soporta otros idiomas.
- Las reglas de entrenamiento solo reemplazan o duplican palabras: el modelo no aprende a insertar palabras ausentes, por lo que no corrige omisiones.
- No parafrasea ni reescribe: solo aplica ediciones locales; errores que requieran reestructurar la frase quedan fuera de su alcance.
- Entrenamiento exclusivamente sintético: los errores reales no cubiertos por las reglas pueden no detectarse, y existe riesgo de falsos positivos en texto correcto.
- La ortografía se delega deliberadamente a un corrector ortográfico; no corrige `colour`/`color` ni `organise`/`organize`.
- No se documentan sesgos específicos, pero al entrenar con Wikipedia, Europarl y Tatoeba puede heredar sesgos de esos corpus.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto libre), pero puede proponer reemplazos incorrectos en contextos ambiguos.
- La longitud de contexto no está declarada; frases muy largas pueden verse truncadas por el límite del encoder BERT.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento (Wikipedia, Europarl, Tatoeba) si se redistribuye el modelo.
- En producción, fijar la revisión (`revision="v2.3.0"`) para evitar cambios inesperados de pesos o guardas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Aplicación Proofbird: https://proofbird.app
- Tag de versión v2.3.0: https://huggingface.co/proofbird/gector-bert-en/tree/v2.3.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
