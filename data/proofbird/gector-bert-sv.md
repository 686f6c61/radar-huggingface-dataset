# proofbird/gector-bert-sv

## Resumen

`gector-bert-sv` es un modelo de corrección gramatical del sueco desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) y publicado como parte del asistente de escritura Proofbird. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder KB-BERT (`KBLab/bert-base-swedish-cased`) del National Library of Sweden, con una cabeza de etiquetado de 393 etiquetas de edición y una cabeza de detección de errores, exportado a ONNX en fp32 para inferencia en CPU.

A diferencia de un modelo generativo, no reescribe ni parafrasea el texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación o restaurar diacríticos) y aplica las ediciones de forma iterativa hasta cinco pasadas. Esto lo hace determinista, ligero y auditable, y le permite devolver sugerencias con posición de carácter, texto original y reemplazo.

Su relevancia actual reside en la combinación de tres factores: corrección gramatical específica del sueco con reglas lingüísticas cuidadas (género de sustantivos, concordancia adjetival, uso de `de`/`dem`, formas verbales, compuestos separados incorrectamente, diacríticos ausentes), entrenamiento exclusivamente sintético sin corpus de aprendices ni texto de usuario, y un empaquetado ONNX que permite ejecutarlo sin GPU ni clave de API. La versión publicada es la 2.1.1 (run `2026-12-01-1017`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (KB-BERT, `KBLab/bert-base-swedish-cased`) con cabeza de etiquetado de ediciones (393 etiquetas) y cabeza de detección de errores; esquema GECToR |
| Parametros totales | No disponible (el modelo base es BERT-base; no se publica el recuento exacto del conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera a nivel de oración; no se especifica el límite de tokens) |
| Tipos de cuantizacion | Exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 (modelo base KB-BERT bajo CC0-1.0) |
| Formato de pesos | ONNX; incluye tokenizer y script `quickstart.py`; repositorio de 1,0 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT-base en cased sueco sobre el que se montan dos cabezas, una de etiquetado de ediciones con 393 etiquetas y otra de detección de errores. La corrección es iterativa: se etiqueta la oración, se aplican las ediciones propuestas y se vuelve a etiquetar hasta cinco veces. El modelo solo propone ediciones locales y nunca parafrasea, lo que acota el alcance de sus cambios y facilita la trazabilidad de cada sugerencia.

El entrenamiento es exclusivamente sintético, con 3.036.306 oraciones de tres fuentes: 1.500.000 de Wikipedia sueca (`wikimedia/wikipedia`, `20231101.sv`, excluyendo artículos esbozo generados por máquina), 1.500.000 de los procedimientos del Parlamento Europeo (Europarl v8 vía OPUS, sesiones anteriores a junio de 2011) y 36.306 de Tatoeba. Las oraciones se corrompieron con reglas de error escritas a mano en sueco, en su mayoría un error por oración, dejando aproximadamente un 10% limpias para que el modelo aprenda a no tocar texto correcto. Se verificaron las listas de palabras sobre las tres fuentes (género de 13.278 sustantivos, 3.539 adjetivos y sus formas, 17.661 compuestos, palabras con `å`, `ä` y `ö`) y se comprobó la coherencia de las etiquetas para evitar contradicciones. Se añadieron oraciones reales con patrones necesarios y con formas que el modelo debe respetar, más 150.000 oraciones de plantilla; un 15% de las oraciones de entrenamiento pierden el punto final para que el modelo funcione con texto sin puntuación. No se usaron corpus de aprendices ni texto de usuario. El ajuste fue de una época (125.619 pasos, batch 64, learning rate 3e-5) en una NVIDIA L4.

## Capacidades

- Corrección de errores gramaticales locales en sueco: concordancia de género y número en adjetivos (`ett stor hus` → `stort`, `den stor bilen` → `stora`), adjetivos tras `är`/`var`/`blir` (`Bilen är nytt` → `ny`), y casos correctos que debe preservar (`min nya bil`).
- Elección de `en`/`ett` según el género del sustantivo (`en hus` → `ett hus`, `ett bil` → `en bil`).
- Uso de `de`/`dem` según función sintáctica (`Jag gav boken till de` → `dem`, `Dem kommer i morgon` → `De`).
- Formas verbales: presente frente a infinitivo (`Jag spela fotboll` → `spelar`, `Jag vill spelar` → `spela`, `att läser` → `läsa`).
- Unión de compuestos escritos separados (`musik duo` → `musikduo`, `skatte sänkning` → `skattesänkning`).
- Restauración de diacríticos ausentes `å`, `ä`, `ö` (`Vi ska aka buss` → `åka`, `fran` → `från`).
- Eliminación de palabras duplicadas y corrección de mayúscula inicial de oración.
- Procesamiento de oraciones sin punto final, tratándolas igual que con punto.
- Salida estructurada de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un etiquetador, no un generador.

## Casos de uso

- Corrección ortográfica y gramatical en el navegador: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar el error y ofrecer el reemplazo directamente en un editor web sin enviar texto a un servidor.
- Asistente de escritura integrado en el sistema operativo o en aplicaciones de escritorio: al ser un único archivo ONNX de aproximadamente 1 GB y no requerir GPU ni clave de API, puede empaquetarse en una app de escritorio para corregir texto en cualquier campo de escritura.
- Revisión de textos administrativos y periodísticos en sueco: el modelo cubre concordancia adjetival, compuestos y diacríticos, errores frecuentes en textos redactados con prisa; su naturaleza no generativa evita reescrituras no deseadas en contenido editorial.
- Preprocesado en pipelines de NLP: como paso previo a análisis sintáctico, traducción automática o indexación, el modelo normaliza errores locales del sueco sin alterar el contenido semántico de la oración.
- Herramienta de aprendizaje de sueco como segunda lengua: las sugerencias estructuradas (original y reemplazo) permiten mostrar al estudiante el error concreto y su corrección, útil en ejercicios de escritura con retroalimentación inmediata.
- Corrección en entornos con requisitos de privacidad: al ejecutarse localmente y no usar texto de usuario en el entrenamiento, encaja en escenarios donde el texto no puede salir del dispositivo, como documentos internos o datos personales.
- Procesamiento por lotes de corpus: la inferencia en CPU y el formato ONNX permiten corregir grandes volúmenes de oraciones en servidores sin GPU, con un coste por token bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX en fp32 y está diseñado para ejecutarse sin GPU mediante ONNX Runtime.
- VRAM: no aplica en el caso de CPU; no se documenta el consumo de memoria en GPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia está orientada a CPU.
- Cabe en GPU de consumo: no se documenta, aunque por tamaño (modelo base BERT-base) cabría en cualquier GPU de consumo moderna; el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` o el notebook de Colab); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `proofbird/gector-bert-sv` | GECToR sobre BERT-base, ONNX | Sueco | No disponible (base BERT-base) | No disponible | Apache 2.0 | Hugging Face, on-device |
| `KBLab/bert-base-swedish-cased` | BERT-base (encoder) | Sueco | BERT-base | No disponible en esta ficha | CC0-1.0 | Hugging Face |
| Correctores generativos multilingües (p. ej. basados en LLM) | LLM generativo | Múltiples | Variable | Variable | Variable | APIs o pesos abiertos |

La comparación directa con correctores generativos no es equivalente: `gector-bert-sv` solo aplica ediciones locales y no parafrasea, mientras que un LLM puede reescribir oraciones completas con mayor riesgo de cambios no deseados. Frente a su modelo base, añade las cabezas de etiquetado y detección de errores y el pipeline de corrección iterativa. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre sueco; no procesa otros idiomas.
- El alcance de corrección es local: no detecta errores de estructura discursiva, coherencia global ni estilo, y nunca parafrasea.
- Entrenado exclusivamente con datos sintéticos generados por reglas; los errores reales no cubiertos por esas reglas pueden pasar desapercibidos, y las reglas pueden introducir sesgos hacia ciertos patrones.
- Riesgo de falsos positivos en formas correctas poco representadas en el corpus, aunque se añadieron oraciones reales con formas que debe respetar y se verificó la coherencia de las etiquetas.
- No se han publicado benchmarks ni métricas de precisión y recuerdo en la información disponible, por lo que el rendimiento real en producción no está cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KB-BERT es CC0-1.0; conviene revisar los términos de las fuentes de datos (Wikipedia, Europarl, Tatoeba) si se redistribuye el modelo.
- El repositorio ocupa 1,0 GB y la exportación es fp32; no se documentan versiones cuantizadas que reduzcan el tamaño.
- El modelo está versionado (v2.1.1, run `2026-12-01-1017`); conviene fijar la revisión con `revision="v2.1.1"` para reproducibilidad.
- No soporta tool calling, agentes ni multimodalidad; no debe emplearse como sustituto de un LLM generativo para tareas de razonamiento o generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-sv
- Versión fijada v2.1.1: https://huggingface.co/proofbird/gector-bert-sv/tree/v2.1.1
- Aplicación Proofbird: https://proofbird.app
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset Wikipedia sueca: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arXiv:2007.01658): https://arxiv.org/abs/2007.01658
- Notebook de inicio rápido: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.ipynb
