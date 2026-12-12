# proofbird/gector-bert-nl

## Resumen

`gector-bert-nl` es un modelo de corrección gramatical (GEC) para neerlandés desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia a la escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTje (`GroNLP/bert-base-dutch-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, sin necesidad de GPU ni clave de API. Su función es la corrección gramatical local: no reescribe ni parafrasea el texto, sino que predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diéresis) y aplica las ediciones de forma iterativa, reetiquetando la frase hasta cinco veces.

El modelo está pensado para inferencia on-device: el repositorio pesa unos 0,9 GB y se distribuye como un único archivo ONNX que se ejecuta con ONNX Runtime. Cubre errores típicos del neerlandés escrito: terminaciones d/t en presente y participio pasado, concordancia sujeto-verbo en persona y número, uso de `de`/`het`, demostrativos, pronombres relativos, adjetivos flexionados, `als`/`dan` tras comparativo, pronombres sujeto, `jou`/`jouw` y `u`/`uw`, compuestos escritos separados, diéresis, palabras duplicadas y mayúscula inicial.

La relevancia actual reside en su enfoque de despliegue: un corrector gramatical especializado, ligero y ejecutable localmente, publicado con licencia Apache-2.0 y con versionado explícito (la versión 2.1.2, run `2026-11-30-1509`, es la que descarga la aplicación Proofbird). No es un modelo generativo generalista, sino una herramienta de corrección acotada y auditable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GECToR: etiquetador de secuencias sobre encoder BERT (BERTje, `GroNLP/bert-base-dutch-cased`) con cabeza de etiquetado de 665 etiquetas de edición y cabeza de detección de errores |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (exportación ONNX en fp32; el repo no documenta otras precisiones) |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32); el modelo base es safetensors (BERTje) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema GECToR: un encoder transformer BERTje (BERT base en neerlandés con casing, Apache-2.0) sobre el que se montan dos cabezas, una de etiquetado con 665 etiquetas de edición y otra de detección de errores. La inferencia es iterativa: se predice una etiqueta por token, se aplican las ediciones, se reetiqueta la frase resultante y se repite hasta cinco veces. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, sobre 2.159.747 frases de tres fuentes: 1.000.000 frases de Wikipedia neerlandesa (`wikimedia/wikipedia`, `20231101.nl`), 1.000.000 frases de los procedimientos del Parlamento Europeo (Europarl v7, sesiones de 1996 a mayo de 2011) y 159.747 frases de Tatoeba. El texto se corrompió con reglas de error escritas a mano, en su mayoría un error por frase, dejando cerca del 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó la ausencia de contradicciones en los datos. Además, se añadieron frases reales con el patrón de error colocado exactamente donde se necesitaba, frases reales con estructuras que el modelo debe dejar intactas y 150.000 frases de plantilla para cubrir patrones poco frecuentes en los corpus. No se documenta RLHF ni DPO.

## Capacidades

- Corrección de terminaciones d/t en presente (`Ik vindt` → `vind`) y participio pasado (`verstuurt` → `verstuurd`).
- Corrección del sufijo de pasado (`praate` → `praatte`, `werkde` → `werkte`).
- Concordancia sujeto-verbo en persona y número, presente y pasado (`Hij werken` → `werkt`, `De kinderen speelt` → `spelen`).
- Elección de `de`/`het` (`het stoel` → `de stoel`), demostrativos (`Deze huis` → `Dit huis`) y pronombres relativos (`het huis die` → `dat`).
- Flexión del adjetivo (`een lief hond` → `een lieve hond`).
- `als`/`dan` tras comparativo (`groter als` → `dan`).
- Pronombres sujeto (`Hun wonen` → `Zij wonen`), `jou`/`jouw` y `u`/`uw`.
- Compuestos escritos separados (`tand arts` → `tandarts`), diéresis (`ideeen` → `ideeën`), palabras duplicadas y mayúscula inicial.
- Generación de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado e inserción en interfaces.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Corrección en tiempo real en editores de texto: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar errores y ofrecer la corrección sin salir del editor.
- Asistente de escritura on-device: al pesar 0,9 GB y no requerir GPU ni clave de API, puede empaquetarse en aplicaciones de escritorio o extensiones de navegador para usuarios que no quieren enviar texto a la nube.
- Revisión de correos y documentos profesionales en neerlandés: corrige concordancia, d/t y `de`/`het` en textos de registro formal, un patrón bien representado por el corpus de Europarl.
- Preprocesado de corpus neerlandeses: normalización gramatical de texto antes de tareas posteriores de NLP (anotación, indexación, análisis), gracias a su capacidad de dejar intacto texto ya correcto.
- Herramientas educativas de aprendizaje del neerlandés: las sugerencias con original y reemplazo permiten explicar el error concreto (por ejemplo, `Deze` → `Dit` por concordancia con `huis`).
- Corrección de textos de estudiantes o aprendices: cubre errores recurrentes de persona, número, adjetivo flexionado y compuestos, con la ventaja de no reescribir la frase del usuario.
- Integración en pipelines de publicación: revisión automática de contenido generado por otros sistemas antes de publicarlo, aplicando solo ediciones locales y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse sin GPU con ONNX Runtime.
- VRAM estimada: no aplica en el despliegue previsto (CPU); no se documenta el consumo de memoria en GPU.
- GPU recomendadas: no disponible; el modelo no requiere GPU.
- Cabe en GPU de consumo: no es un requisito; el despliegue objetivo es CPU.
- Opciones de despliegue: ONNX Runtime (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-nl` | GECToR sobre BERTje, ONNX fp32 | nl | no disponible | Apache-2.0 | Hugging Face, on-device |
| Modelos GECToR originales (Omelianchuk et al.) | GECToR sobre BERT/RoBERTa | en (principalmente) | no disponible | no disponible en la información | Repositorios académicos |
| Correctores generativos multilingües (p. ej. basados en LLM) | LLM generativo | múltiples | variable | variable | APIs y pesos abiertos |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en neerlandés: no cubre otros idiomas y no debe esperarse transferencia a ellos.
- Solo aplica ediciones locales: no parafrasea ni reescribe; errores de estructura, estilo o coherencia quedan fuera de su alcance.
- Entrenamiento exclusivamente sintético: los errores provienen de reglas escritas a mano, por lo que patrones no contemplados en dichas reglas pueden no corregirse.
- Riesgo de falsos positivos sobre texto correcto: aunque cerca del 10 % de frases limpias se incluyó para mitigarlo, el modelo puede proponer ediciones en texto ya válido.
- Sesgos: no se documentan análisis de sesgos; el corpus (Wikipedia, Europarl, Tatoeba) condiciona el registro y el vocabulario cubiertos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base BERTje también es Apache-2.0; conviene conservar los avisos de atribución.
- Versionado: la aplicación Proofbird fija la revisión `v2.1.2`; en producción conviene fijar la revisión para evitar cambios inesperados.
- No disponible: longitud de contexto, número de parámetros y métricas de latencia, que deben medirse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-nl
- Versión fijada v2.1.2: https://huggingface.co/proofbird/gector-bert-nl/tree/v2.1.2
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTje: https://huggingface.co/GroNLP/bert-base-dutch-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arXiv:1912.09582): https://arxiv.org/abs/1912.09582
