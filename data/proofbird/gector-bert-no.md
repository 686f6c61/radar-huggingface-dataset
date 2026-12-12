# proofbird/gector-bert-no

## Resumen

`gector-bert-no` es un modelo de corrección gramatical para noruego bokmål desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder NB-BERT del National Library of Norway y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo convierte en una pieza de corrección gramatical totalmente local, sin GPU ni conexión a servicios externos.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación o restaurar marcas diacríticas) y aplica las ediciones de forma iterativa hasta cinco pasadas. Esto lo hace adecuado para sugerencias puntuales y subrayados en editores, más que para parafraseo o generación libre.

La relevancia actual reside en su enfoque on-device: un modelo de 1,4 GB de repositorio, licencia CC BY 4.0 y entrenamiento exclusivamente sintético a partir de Wikipedia en bokmål y Tatoeba. Cubre únicamente bokmål; no aborda nynorsk, el otro estándar escrito del noruego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NB-BERT base) con cabeza de etiquetado de secuencias GECToR (506 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible (el modelo base es NbAiLab/nb-bert-base; el repositorio ocupa 1,4 GB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de oración; el encoder base NB-BERT admite hasta 512 tokens, aunque la model card no lo especifica) |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras precisiones |
| Idiomas soportados | noruego bokmål (`nb`, `no`); no cubre nynorsk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32), ejecutable con ONNX Runtime; tokenizer aparte |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder NB-BERT base con una cabeza de clasificación de tokens que predice, para cada token, una de 506 etiquetas de edición (mantener, borrar, reemplazar por una palabra del vocabulario de edición, añadir una palabra, cambiar mayúsculas, cambiar la terminación o restaurar marcas como `æ`, `ø` y `å`). Las ediciones se aplican sobre el texto, se vuelve a etiquetar y se itera hasta cinco veces, de modo que el sistema solo propone cambios locales y nunca parafrasea. Una segunda cabeza detecta errores.

El entrenamiento es exclusivamente sintético. Se parte de 3 000 000 de oraciones de Wikipedia en bokmål (`wikimedia/wikipedia`, `20231101.no`) y 9 157 oraciones de Tatoeba, que se corrompen con reglas de error escritas a mano en noruego, en su mayoría un error por oración y con aproximadamente un 10 % de oraciones que se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y se descartaron las que producían "errores" que también son noruego correcto (por ejemplo, `får` sin marca es `far`, otra palabra, por lo que ese par nunca se enseña). Los lexicones empleados (género de 14 719 sustantivos, 18 671 compuestos, formas sin marca que son palabras reales) se contaron sobre ambas fuentes y se revisaron manualmente. No se documenta RLHF ni DPO.

## Capacidades

- Corrección de errores gramaticales locales en bokmål: concordancia de género y número en adjetivos y determinantes (`en hus` → `et hus`, `Barna var rolig` → `rolige`).
- Corrección de tiempos verbales: presente e infinitivo (`Jeg lære norsk` → `lærer`, `Jeg skal reiser` → `reise`).
- Distinción entre `og` y `å` en contextos de infinitivo (`Hun prøver og lese` → `å lese`).
- Unión de compuestos escritos por separado (`bok hylle` → `bokhylle`, `jern bane stasjon` → `jernbanestasjon`).
- Desambiguación de un conjunto cerrado de palabras confundidas (`hvert`/`vært`, `vær`/`hver`, `ligger`/`legger` en marcos claros).
- Restauración de marcas diacríticas ausentes (`Vi skal kjore` → `kjøre`, `pa` → `på`).
- Detección de palabras duplicadas y mayúscula al inicio de oración.
- Salida con posiciones de carácter (`start`, `length`), texto original y reemplazo, apta para subrayado en editores.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un corrector especializado, no un modelo generativo general.

## Casos de uso

- Asistente de escritura en el navegador: el modelo se ejecuta en CPU vía ONNX Runtime y puede integrarse en un editor web para subrayar errores de concordancia y ofrecer reemplazos con posiciones de carácter exactas, sin enviar el texto a un servidor.
- Corrección en aplicaciones de escritorio y móviles: al no requerir GPU ni API, encaja en clientes de correo, procesadores de texto o apps de notas que necesitan privacidad y funcionamiento offline.
- Preprocesado de corpus en bokmål: antes de entrenar otros modelos o de indexar textos, el corrector puede normalizar errores frecuentes de concordancia y compuestos en documentos de Wikipedia o Tatoeba.
- Herramienta de revisión para estudiantes de noruego: las sugerencias puntuales con posición y reemplazo permiten explicar el error (género, tiempo verbal, `og`/`å`) sin reescribir la frase del alumno.
- Control de calidad en pipelines editoriales: como paso previo a la revisión humana, detecta errores mecánicos repetitivos (diacríticos, duplicados, mayúsculas) y reduce el coste de corrección manual.
- Integración en extensiones de navegador: el paquete ONNX y el script `quickstart.py` permiten desplegar el corrector como extensión que funciona en cualquier campo de texto, con latencia de CPU y sin dependencias externas.
- Filtrado de texto sintético: al estar entrenado con corrupciones controladas, puede usarse para verificar que textos generados en bokmål mantienen concordancia básica antes de publicarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está pensado para ejecutarse con ONNX Runtime sin GPU; el repositorio ocupa 1,4 GB.
- VRAM estimada: no aplica en el modo previsto (CPU); si se ejecuta en GPU, el peso fp32 ronda 1,4 GB, por lo que cabría en GPUs consumer con 4 GB o más, aunque no es el escenario documentado.
- GPUs recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU consumer: sí en términos de memoria (RTX 3050, RTX 4060, etc.), pero el diseño es on-device en CPU.
- Opciones de despliegue: ONNX Runtime (documentado), con `pip install onnxruntime tokenizers huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el procesamiento es por oración y con hasta cinco pasadas de reetiquetado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-no | GECToR sobre NB-BERT, ONNX | bokmål | no disponible | CC BY 4.0 | Hugging Face, on-device |
| NbAiLab/nb-bert-base | Encoder BERT base | noruego | 512 tokens (estándar BERT) | CC BY 4.0 | Hugging Face |
| Correctores GECToR originales (p. ej. sobre RoBERTa) | GECToR sobre encoder inglés | inglés | no disponible | MIT (repo original) | GitHub, Hugging Face |
| Modelos generativos multilingües (p. ej. familia Llama) | Transformer decoder | multilingüe | variable | licencias variables | Hugging Face |

La comparación directa con correctores GECToR en otros idiomas es limitada porque este modelo está especializado en bokmål y no publica métricas. Frente a `nb-bert-base`, la diferencia es la cabeza de etiquetado GECToR y el export ONNX; frente a modelos generativos, la ventaja es el coste y la privacidad, y la desventaja es que no parafrasea ni cubre nynorsk.

## Limitaciones y advertencias

- Solo cubre bokmål; no corrige nynorsk ni otros idiomas, y la model card lo advierte explícitamente.
- Entrenamiento exclusivamente sintético: los errores que corrige son los que las reglas hand-written generan, por lo que puede no detectar errores reales fuera de ese catálogo.
- Solo propone ediciones locales; no reescribe, no parafrasea y no corrige problemas de estilo o estructura discursiva.
- Fallos conocidos documentados: no corrige `og` tras `med` (por ejemplo, `flink til og tegne` sí, pero el contexto con `med` queda fuera).
- Riesgo de falsos positivos en palabras que también son correctas sin marca o en compuestos que no están en el lexicón; el autor documenta que se descartaron pares ambiguos, pero el conjunto cerrado de palabras confundidas es limitado.
- Licencia CC BY 4.0: permite uso comercial con atribución; hay que conservar la atribución a Proofbird y al modelo base NB-BERT.
- El modelo base NB-BERT es del National Library of Norway y también CC BY 4.0; conviene revisar sus condiciones si se redistribuye.
- No hay benchmarks publicados, por lo que no se puede comparar su precisión con correctores comerciales sin una evaluación propia.
- La versión recomendada es la etiquetada `v2.1.2` (run `2026-12-03-0714`); fijar la revisión con `revision="v2.1.2"` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-no
- Versión etiquetada v2.1.2: https://huggingface.co/proofbird/gector-bert-no/tree/v2.1.2
- Aplicación Proofbird: https://proofbird.app
- Modelo base NB-BERT: https://huggingface.co/NbAiLab/nb-bert-base
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.ipynb
- Script quickstart.py: https://huggingface.co/proofbird/gector-bert-no/blob/main/quickstart.py
