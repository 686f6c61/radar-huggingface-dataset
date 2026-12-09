# proofbird/gector-bert-nl

## Resumen

`gector-bert-nl` es un modelo de corrección gramatical del neerlandés desarrollado por Proofbird, el equipo detrás de la aplicación de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTje (`GroNLP/bert-base-dutch-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo convierte en una pieza pensada para corrección gramatical en el dispositivo del usuario, sin GPU ni clave de API.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diéresis) y aplica las ediciones de forma iterativa hasta cinco veces. Esa restricción lo hace adecuado para sugerencias puntuales con posición de carácter, no para parafraseo. Su relevancia actual radica en que publica los pesos que la aplicación Proofbird descarga en local, con licencia Apache-2.0, para que cualquiera pueda auditar qué se ejecuta en su máquina.

El modelo cubre errores típicos del neerlandés escrito: terminaciones d/t del presente y del participio, sufijo de pasado, concordancia sujeto-verbo, `de`/`het`, demostrativos, pronombres relativos, adjetivo flexionado, `als`/`dan`, pronombres sujeto, `jou`/`jouw`, compuestos separados y diéresis. El repositorio ocupa 0,9 GB y la versión publicada es la 2.1.1 (run `2026-11-30-1509`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTje) con cabeza de etiquetado de ediciones y cabeza de detección de errores, estilo GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32), con tokenizer y script `quickstart.py` en el repo |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema GECToR: un encoder BERTje (`GroNLP/bert-base-dutch-cased`, Apache-2.0) sobre el que se montan dos cabezas, una de etiquetado con 665 etiquetas de edición y otra de detección de errores. En inferencia, el modelo predice una etiqueta por token, aplica las ediciones y vuelve a etiquetar la frase resultante hasta cinco iteraciones. Las etiquetas cubren mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la terminación y restaurar la diéresis.

El entrenamiento es exclusivamente sintético, con 2.159.747 frases de tres fuentes: 1.000.000 de frases de Wikipedia neerlandesa (`wikimedia/wikipedia`, `20231101.nl`), 1.000.000 de los procedimientos del Parlamento Europeo (Europarl v7, sesiones de 1996 a mayo de 2011) y 159.747 de Tatoeba. La corrupción se generó con reglas de error escritas a mano en neerlandés, en su mayoría un error por frase con independencia de su longitud, dejando alrededor del 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se comprobó que no hubiera contradicciones (las mismas palabras no son error en una frase y correctas en la siguiente); además se añadieron 150.000 frases de plantilla para patrones poco frecuentes en los corpus. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección de terminaciones d/t en presente (`Ik vindt` → `vind`) y en participio pasado (`verstuurt` → `verstuurd`).
- Corrección del sufijo de pasado (`praate` → `praatte`, `werkde` → `werkte`).
- Concordancia sujeto-verbo en persona y número, en presente y pasado (`Hij werken` → `werkt`, `Er is veel mensen` → `Er zijn`).
- Elección de `de`/`het` y de demostrativos (`het stoel` → `de stoel`, `Deze huis` → `Dit huis`).
- Pronombres relativos (`het huis die` → `dat`) y pronombres sujeto (`Hun wonen` → `Zij wonen`).
- Adjetivo flexionado (`een lief hond` → `een lieve hond`).
- `als`/`dan` tras comparativo (`groter als` → `dan`), `jou`/`jouw` y `u`/`uw`.
- Compuestos escritos separados (`tand arts` → `tandarts`), diéresis (`ideeen` → `ideeën`), palabras duplicadas y mayúscula inicial.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`), apta para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; no parafrasea ni reescribe.

## Casos de uso

- Corrección gramatical en el navegador o en el escritorio: el modelo se ejecuta en CPU con ONNX Runtime y devuelve sugerencias con posición de carácter, de modo que un editor puede subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Asistente de escritura integrado en aplicaciones de terceros: al publicarse los pesos con Apache-2.0, un equipo puede empaquetar el modelo en su propia herramienta de escritura en neerlandés y auditar exactamente qué reglas aplica.
- Revisión de textos administrativos y periodísticos en neerlandés: cubre concordancia, `de`/`het`, adjetivo flexionado y compuestos, errores frecuentes en registros formales.
- Preprocesado de corpus neerlandeses: aplicar el modelo antes de indexar o entrenar otros sistemas reduce ruido gramatical en textos de usuarios.
- Corrección de materiales didácticos y ejercicios de neerlandés: las sugerencias posicionadas permiten mostrar al estudiante qué palabra falla y cuál es la forma correcta, con la etiqueta de edición aplicada.
- Filtrado de calidad en pipelines de datos: detectar frases con errores gramaticales en un corpus antes de usarlas para entrenamiento o publicación.
- Integración en extensiones de correo y mensajería: al ser un único archivo ONNX en fp32 y ejecutarse en CPU, encaja en entornos con recursos limitados y sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; el autor indica explícitamente que no hace falta GPU ni clave de API.
- El repositorio ocupa 0,9 GB; el peso en memoria del modelo ONNX fp32 es del orden de cientos de MB, aunque el dato exacto no está disponible.
- No se documentan GPU recomendadas ni requisitos de VRAM, al estar diseñado para CPU.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos, por su naturaleza on-device.
- Despliegue mediante ONNX Runtime; el repo incluye `quickstart.py` y un cuaderno de Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-nl` | no disponible (BERTje base) | no disponible | Corrección gramatical neerlandés, ONNX CPU | Apache-2.0 | Hugging Face |
| GECToR original (Omelianchuk et al., 2020) | según encoder (BERT base) | no disponible | Corrección gramatical inglés | MIT (código) | Repositorio GitHub, pesos variables |
| BERTje (`GroNLP/bert-base-dutch-cased`) | ~110 M (BERT base) | 512 tokens | Modelo base neerlandés | Apache-2.0 | Hugging Face |

La comparación con el GECToR original es la más directa por compartir enfoque de etiquetado de ediciones; el modelo de Proofbird se limita al neerlandés y añade exportación ONNX para CPU. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo corrige neerlandés; no está entrenado para otros idiomas.
- No parafrasea ni reescribe: únicamente propone ediciones locales, por lo que no corrige problemas de estilo, estructura oracional o coherencia global.
- Entrenamiento exclusivamente sintético: los errores que produce el modelo reflejan las reglas escritas a mano, no errores reales de usuarios; patrones no cubiertos por esas reglas pueden pasar sin corregir.
- Riesgo de falsos positivos en texto correcto, aunque se dejó un 10 % de frases limpias para mitigarlo.
- Riesgo de alucinación limitado por el esquema de edición, pero las sustituciones propuestas pueden ser incorrectas en contextos ambiguos.
- No se documentan sesgos específicos; al entrenar con Wikipedia, Europarl y Tatoeba, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento (Wikipedia, Europarl, Tatoeba) si se redistribuyen datos derivados.
- La versión recomendada para producción es la etiquetada `v2.1.1`; el autor advierte de que las versiones anteriores siguen disponibles bajo sus propias etiquetas.
- No se documentan límites de longitud de contexto ni comportamiento con textos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-nl
- Versión etiquetada v2.1.1: https://huggingface.co/proofbird/gector-bert-nl/tree/v2.1.1
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTje: https://huggingface.co/GroNLP/bert-base-dutch-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arXiv:1912.09582): https://arxiv.org/abs/1912.09582
- Cuaderno de inicio rápido: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.ipynb
