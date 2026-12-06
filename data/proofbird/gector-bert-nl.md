# proofbird/gector-bert-nl

## Resumen

`gector-bert-nl` es un modelo de corrección gramatical (GEC) para neerlandés desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sin GPU ni conexión a un servidor. Se trata de un tagger secuencial de estilo GECToR construido sobre el encoder BERTje (`GroNLP/bert-base-dutch-cased`) y exportado a ONNX en fp32 para inferencia en CPU. El modelo forma parte de Proofbird, un asistente de escritura, y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

A diferencia de un modelo generativo, GECToR no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diéresis) y aplica las ediciones de forma iterativa hasta cinco veces. Solo propone ediciones locales y nunca parafrasea, lo que lo hace predecible y auditable en producción.

La relevancia actual reside en su enfoque on-device: un único archivo ONNX de unos 0,9 GB de repositorio, inferencia en CPU con ONNX Runtime y una licencia Apache-2.0 que permite uso comercial. Está especializado exclusivamente en neerlandés y cubre errores típicos de d/t, concordancia sujeto-verbo, `de`/`het`, demostrativos, adjetivos flexionados, compuestos y diéresis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERTje (BERT base) con cabeza de etiquetado de ediciones (665 etiquetas) y cabeza de detección de errores, estilo GECToR |
| Parametros totales | no disponible (modelo base BERT base, ~109 M en el encoder; total exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (export publicado en ONNX fp32; no se documentan otras cuantizaciones) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32); repositorio de 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta GECToR: un encoder BERTje congelado o afinado sobre el que se sitúan dos cabezas, una de etiquetado de ediciones con 665 etiquetas y otra de detección de errores. En inferencia, el tagger predice una edición por token, la aplica, vuelve a etiquetar la frase resultante y repite hasta cinco iteraciones. Las ediciones son locales (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar terminación, restaurar diéresis), de modo que el modelo no genera texto libre ni parafrasea.

El entrenamiento es exclusivamente sintético, con 2 159 747 frases de tres fuentes: 1 000 000 de frases de Wikipedia neerlandesa (`wikimedia/wikipedia`, `20231101.nl`), 1 000 000 de frases de los procedimientos del Parlamento Europeo (Europarl v7, sesiones de 1996 a mayo de 2011) y 159 747 frases de Tatoeba. El texto se corrompió con reglas de error escritas a mano, en su mayoría un error por frase, dejando aproximadamente un 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó que no hubiera contradicciones (las mismas palabras no son error en una frase y correctas en otra). Se añadieron 150 000 frases de plantilla para cubrir patrones poco frecuentes en los corpus. No se menciona RLHF ni DPO.

## Capacidades

- Corrección de terminaciones d/t en presente (`Ik vindt` → `vind`) y en participio pasado (`verstuurt` → `verstuurd`).
- Corrección del sufijo de pretérito (`praate` → `praatte`, `werkde` → `werkte`).
- Concordancia sujeto-verbo en persona y número, presente y pasado (`Hij werken` → `werkt`, `De kinderen speelt` → `spelen`).
- Elección de `de`/`het` (`het stoel` → `de stoel`) y demostrativos (`Deze huis` → `Dit huis`).
- Pronombres relativos (`het huis die` → `dat`) y pronombres sujeto (`Hun wonen` → `Zij wonen`).
- Adjetivo flexionado (`een lief hond` → `een lieve hond`).
- `als`/`dan` tras comparativo (`groter als` → `dan`).
- `jou`/`jouw` y `u`/`uw`.
- Compuestos escritos separados (`tand arts` → `tandarts`) y diéresis (`ideeen` → `ideeën`).
- Detección de palabra duplicada y mayúscula inicial de frase.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector especializado de una sola tarea.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el editor: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar el error y ofrecer la corrección sin enviar el texto a un servidor. Es el caso de uso original de Proofbird.
- Corrección en tiempo real en aplicaciones de escritorio: al no requerir GPU ni API key, puede empaquetarse en una app de escritorio o extensión y ejecutarse localmente con latencia baja sobre frases cortas.
- Preprocesado de corpus neerlandeses: limpiar errores de d/t, concordancia y `de`/`het` en textos generados por usuarios antes de indexarlos o analizarlos, aplicando solo ediciones locales y auditables.
- Revisión de textos administrativos y académicos en neerlandés: detectar errores recurrentes de concordancia y adjetivos flexionados en borradores, con la ventaja de que el modelo no parafrasea y preserva el estilo del autor.
- Herramienta de aprendizaje de neerlandés: mostrar al estudiante el error y la corrección concreta (`original` → `replacement`), útil para ejercicios de gramática centrados en d/t, `de`/`het` y concordancia.
- Filtro de calidad en pipelines de datos: marcar frases con patrones de error conocidos para revisión humana o para descartar datos sintéticos defectuosos, dado que el modelo está entrenado sobre un conjunto acotado de patrones.
- Integración en correctores ortográficos existentes: añadir una capa de GEC sobre un corrector de ortografía, ya que el modelo se limita a ediciones locales y puede combinarse con otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como MMLU, HumanEval o GSM8K (no aplicables a esta tarea) ni métricas específicas de GEC como F0.5, precisión o recall sobre conjuntos de evaluación neerlandeses.

## Requisitos de hardware

- Inferencia en CPU: el modelo está exportado a ONNX fp32 y pensado para ejecutarse sin GPU con ONNX Runtime.
- VRAM estimada: no aplica en el caso CPU; en GPU, el encoder BERT base en fp32 ocupa del orden de 0,4-0,5 GB de pesos, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponibles en la información proporcionada; el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, por tamaño del encoder BERT base, aunque no se documenta soporte GPU específico.
- Opciones de despliegue: ONNX Runtime (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo aplica hasta cinco iteraciones de etiquetado por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-nl` | no disponible (BERT base) | no disponible | GEC neerlandés on-device | Apache-2.0 | Hugging Face, ONNX |
| Modelos GECToR originales (inglés) | BERT base (~110 M) | 512 (típico) | GEC inglés | MIT / según repo | Repositorio GECToR |
| Modelos generativos multilingües tipo LLM | miles de millones | varios miles | corrección y reescritura | variable | APIs y pesos abiertos |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas de GEC en neerlandés.

## Limitaciones y advertencias

- Solo cubre neerlandés; no soporta otros idiomas.
- Solo propone ediciones locales: no reescribe ni parafrasea, por lo que no corrige errores de estructura, estilo o coherencia que requieran reformulación.
- Entrenado exclusivamente con datos sintéticos generados por reglas; puede no generalizar a errores reales fuera de los patrones cubiertos (d/t, concordancia, `de`/`het`, adjetivos, compuestos, diéresis, entre otros).
- Riesgo de falsos positivos: aunque se incluyó un 10 % de frases limpias, podría editar texto correcto en construcciones no vistas.
- No se documentan sesgos específicos; al entrenarse sobre Wikipedia, Europarl y Tatoeba, puede heredar sesgos de registro y de esos corpus.
- Longitud de contexto no documentada; frases muy largas podrían truncarse según el límite del encoder BERT.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento (Wikipedia, Europarl, Tatoeba) si se redistribuyen datos derivados.
- La versión publicada es la 2.0.0 (run `2026-11-30-1509`, tag `v2.0.0`); fijar la revisión con `revision="v2.0.0"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-nl
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTje: https://huggingface.co/GroNLP/bert-base-dutch-cased
- Dataset Wikipedia neerlandés: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arXiv:1912.09582): https://arxiv.org/abs/1912.09582
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.ipynb
- Archivo quickstart.py: https://huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.py
