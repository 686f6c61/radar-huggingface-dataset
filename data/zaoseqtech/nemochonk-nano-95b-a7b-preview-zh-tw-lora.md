# ZaoSeqTech/NemoChonk-Nano-95B-A7B-Preview-zh-TW-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Preview-zh-TW-LoRA es un adaptador LoRA publicado por ZaoSeqTech sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview). Su objetivo es concreto: reducir la aparición de caracteres simplificados en respuestas en chino tradicional de Taiwán y aumentar la proporción de razonamiento interno redactado en chino tradicional en lugar de inglés. El repositorio contiene únicamente el adaptador (0,5 GB), no los pesos del modelo base.

El adaptador se entrenó con LoRA de rango 32 y alpha 64 aplicado a capas de atención, MLP compartido y proyección latente, dejando sin entrenar los 512 expertos del modelo base. La evaluación publicada compara, con los mismos pesos base (GGUF MXFP4 de ggml-org) y la misma versión de llama.cpp, el comportamiento antes y después de cargar el adaptador: los caracteres simplificados en respuestas pasan de 1.286 a 13 en 320 generaciones, y el razonamiento en chino tradicional puro sube del 3,8 % al 36,9 %. Es relevante para desarrolladores que despliegan el modelo base en contextos taiwaneses y necesitan controlar la variante de escritura sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base NemoChonk-Nano-95B-A7B-Preview; rango 32, alpha 64, aplicado a atención, MLP compartido y proyección latente; 512 expertos sin entrenar |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 95B-A7B (95B totales, 7B activos segun su nomenclatura, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el modelo base es MoE segun la nomenclatura A7B) |
| Longitud de contexto | 32.768 tokens en la configuracion de inferencia documentada (llama.cpp `-c 32768`); longitud de entrenamiento 8.192 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT) y GGUF F16 para llama.cpp; el modelo base se usa con GGUF MXFP4 |
| Idiomas soportados | zh (chino tradicional de Taiwán como objetivo), en |
| Licencia | mistral-5-ecosystem-open-weight-license (con restricciones comerciales) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), GGUF (nemochonk-nano-zh-tw-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 insertado en las capas de atención, el MLP compartido y la proyección latente del modelo base, sin tocar los 512 expertos del MoE. El entrenamiento se realizó con axolotl (rama con soporte para NemoChonk) sobre 2 GPU B200, con secuencias de 8.192 tokens, tasa de aprendizaje 2e-4 y lote efectivo de 4 secuencias. Se entrenaron 2 épocas y se seleccionó el checkpoint de la época 1 (paso 230) por menor loss de validación: 0,5067 → 0,4875 sobre un 5 % reservado.

Los datos son de autodestilación: el modelo base lee fragmentos del corpus, genera preguntas y responde con un prompt de sistema que exige chino tradicional de Taiwán; ese prompt se elimina durante el entrenamiento. Los razonamientos y respuestas con caracteres simplificados se convierten con OpenCC (`s2twp`), y se descartan respuestas incompletas y preguntas en simplificado respondidas en tradicional. El conjunto final tiene 3.101 ejemplos (2.627 en tradicional, 278 en inglés y 196 en simplificado), con 7 ejemplos eliminados por superar 8.192 tokens. El corpus procede de la Taiwan Sovereign AI Training Corpus del Ministerio de Desarrollo Digital (Taiwán), con licencia de corpus de IA soberana v1 y licencias abiertas gubernamentales/CC en algunos subconjuntos.

## Capacidades

- Generación de texto en chino tradicional de Taiwán e inglés, con reducción medible de caracteres simplificados en las respuestas.
- Razonamiento en modo pensamiento (etiquetas think) con mayor proporción de razonamiento en chino tradicional tras el adaptador (36,9 % frente a 3,8 %).
- Comprensión lectora en chino tradicional: DRCD con F1 de 90,7 tras el adaptador (89,2 antes).
- Conocimiento en chino tradicional: TMMLU+ con 81,3 % tras el adaptador (82,7 % antes).
- Generación de código: HumanEval+ con 91,4 % tras el adaptador (93,9 % antes).
- Respuestas a preguntas legales taiwanesas: 119/209 tras el adaptador (120/209 antes).
- Capacidad de seguir el idioma de la pregunta en inglés (0/80 respuestas en chino ante preguntas en inglés, tanto antes como después).
- No se documenta soporte de tool calling, function calling, agentes ni visión; la entrada de imágenes no fue probada.

## Casos de uso

- Atención al cliente en Taiwán: el adaptador reduce la contaminación con caracteres simplificados en respuestas de cara al usuario, lo que evita fricción cultural y de marca en un mercado donde la variante de escritura es sensible; se desplegaría con llama.cpp y el adaptador cargado.
- Generación de contenido editorial en chino tradicional: artículos, notas de prensa y documentación donde la proporción de simplificados debe ser mínima; el adaptador baja del 11,9 % al 3,1 % de respuestas con algún simplificado, y a 0 % las respuestas con más del 5 % de simplificados.
- Razonamiento trazable en chino tradicional: en flujos donde el razonamiento intermedio se muestra o audita, el adaptador multiplica por casi 10 la proporción de pensamiento íntegramente en tradicional (3,8 % → 36,9 %), aunque la mitad sigue en inglés.
- Evaluación educativa y exámenes: preguntas de comprensión lectora (DRCD) y de conocimiento general (TMMLU+) mantienen rendimiento casi idéntico, por lo que sirve para tutores o bancos de preguntas en tradicional sin degradar la precisión.
- Asistencia legal de baja criticidad en Taiwán: el rendimiento en preguntas legales taiwanesas se mantiene (119/209 frente a 120/209), útil para borradores y clasificación, nunca para dictamen final.
- Generación de código con comentarios en chino tradicional: HumanEval+ se mantiene en 91,4 %, suficiente para asistentes de programación que documentan en tradicional.
- Normalización de variante de escritura en pipelines existentes: como adaptador LoRA sobre un despliegue ya operativo de NemoChonk, se puede activar o desactivar según el idioma de salida deseado, sin cambiar de modelo base.

## Benchmarks y rendimiento

Evaluación publicada por el autor con los mismos pesos base (GGUF MXFP4), llama.cpp `3f463db4`, una RTX PRO 6000 Blackwell de 96 GB, 40 peticiones concurrentes, `reasoning_effort=low`, temperatura 1,0, top_p 1,0, min_p 0,005 y sin prompt de sistema. Preguntas en tradicional: 80 preguntas de MT-Bench, 4 generaciones cada una (320 en total); resto, una generación por pregunta.

| Evaluacion | Antes del adaptador | Despues del adaptador |
|---|---|---|
| Respuestas con algun caracter simplificado (320) | 38 (11,9 %) | 10 (3,1 %) |
| Respuestas con >5 % de caracteres simplificados | 12 (3,8 %) | 0 (0,0 %) |
| Total de caracteres simplificados en respuestas | 1.286 | 13 |
| Razonamiento integramente en chino tradicional | 12 / 320 (3,8 %) | 118 / 320 (36,9 %) |
| Razonamiento en chino con simplificados | 120 / 320 (37,5 %) | 26 / 320 (8,1 %) |
| Razonamiento predominantemente en ingles | 188 / 320 (58,8 %) | 176 / 320 (55,0 %) |
| Respuestas con terminos de China continental | 7 / 320 (2,2 %) | 4 / 320 (1,2 %) |
| Pregunta en simplificado respondida en tradicional (80) | 3 / 80 | 10 / 80 |
| Pregunta en ingles respondida en chino (80) | 0 / 80 | 0 / 80 |
| DRCD exacto / F1 | 75,0 % / 89,2 | 75,3 % / 90,7 |
| DRCD razonamiento en chino tradicional puro | 26 / 300 | 200 / 300 |
| Preguntas legales taiwanesas | 120 / 209 | 119 / 209 |
| TMMLU+ | 554 / 670 (82,7 %) | 545 / 670 (81,3 %) |
| HumanEval+ | 153 / 163 (93,9 %) | 149 / 163 (91,4 %) |

Las diferencias en TMMLU+ y HumanEval+ (−1,4 y −2,5 puntos) no alcanzan significación estadística según McNemar (p = 0,34 y p = 0,22) y no puede descartarse una pequeña regresión. En las preguntas legales, 30 ítems alcanzaron el límite de 4.096 tokens sin responder en ambas condiciones y se contaron como incorrectos. La evaluación en tradicional se usó para seleccionar el adaptador entre dos versiones, por lo que esos resultados pueden ser ligeramente optimistas.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB en el repositorio; los requisitos de VRAM vienen determinados por el modelo base NemoChonk-Nano-95B-A7B-Preview, cuyo tamaño exacto de pesos no se detalla en la información proporcionada.
- La medición publicada se hizo con una RTX PRO 6000 Blackwell de 96 GB usando el GGUF MXFP4 del modelo base cargado en llama.cpp con `-ngl 99`.
- No se proporcionan datos sobre si el modelo base cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue documentado: llama.cpp (`llama-server -m ... --lora nemochonk-nano-zh-tw-lora-f16.gguf -ngl 99 -c 32768 --jinja`), y formato PEFT para transformers, que requiere la rama del PR #52217 (no incluida aún en versión estable) y convertir los pesos oficiales con el script de esa rama.
- Latencia y throughput: no disponibles; la evaluación se ejecutó con 40 peticiones concurrentes, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación más directa es con el propio modelo base sin adaptador, cuyos resultados aparecen en la tabla de benchmarks anterior: el adaptador mejora la pureza de escritura y el razonamiento en chino tradicional a costa de una posible regresión pequeña y no significativa en TMMLU+ y HumanEval+. Como alternativas de la misma categoría (adaptadores LoRA para variante de chino) no se han encontrado datos en la información disponible.

## Limitaciones y advertencias

- El modelo base es una versión preview; el adaptador no está garantizado si se publica una versión estable del base.
- El objetivo del entrenamiento es el uso de caracteres y términos, no el conocimiento sobre Taiwán; el modelo puede equivocarse en datos, normativa e información reciente y no es apto por sí solo para decisiones médicas, legales o de alto riesgo.
- Aproximadamente la mitad de las preguntas en tradicional siguen generando razonamiento en inglés (55,0 % tras el adaptador); el entrenamiento incluye 828 ejemplos en tradicional cuyo razonamiento es en inglés.
- Todavía pueden aparecer caracteres simplificados residuales (3,1 % de las respuestas); para usos que exijan ausencia total hay que añadir conversión o comprobación posterior.
- Las preguntas en simplificado respondidas en tradicional aumentan de 3/80 a 10/80; si se necesita salida en simplificado, hay que indicarlo en el prompt o no cargar el adaptador.
- Los datos de entrenamiento son generados por el propio modelo, sin revisión humana, por lo que pueden heredar errores y sesgos del base.
- La conversión con OpenCC puede haber introducido sustituciones de términos taiwaneses (por ejemplo, "社區" → "社群", "支持" → "支援") que el modelo podría mezclar ocasionalmente.
- La entrada de imágenes no se ha probado.
- El corpus de entrenamiento tiene alta proporción de documentos oficiales y publicaciones, por lo que el tono puede resultar demasiado formal.
- Licencia: mistral-5-ecosystem-open-weight-license. El uso como Model as a Service o con ingresos superiores a 1.000 millones de dólares en 12 meses consecutivos requiere licencia comercial adicional de Mistral.
- El corpus de entrenamiento procede de la Taiwan Sovereign AI Training Corpus (Ministerio de Desarrollo Digital, Taiwán), con licencias que incluyen cláusulas de no comercialidad o prohibición de obra derivada en algunos subconjuntos; los subconjuntos con esas cláusulas quedaron fuera del muestreo.
- El repositorio no contiene los pesos del modelo base ni el corpus original; solo el adaptador y scripts auxiliares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZaoSeqTech/NemoChonk-Nano-95B-A7B-Preview-zh-TW-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF MXFP4 del modelo base (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Artículo técnico con metodología y resultados completos: https://compute.zaoseq.com/articles/mistral5-nano-zhtw-lora/
- PR de soporte en transformers: https://github.com/huggingface/transformers/pull/52217
- axolotl (rama con soporte NemoChonk): https://github.com/axolotl-ai-cloud/axolotl
- DRCD (Taiwan Delta Reading Comprehension): https://github.com/DRCKnowledgeTeam/DRCD
- Dataset de preguntas legales taiwanesas: https://huggingface.co/datasets/lianghsun/tw-legal-benchmark-v1
- Taiwan Sovereign AI Training Corpus (solicitud): https://taic.moda.gov.tw/
- ZaoSeqTech (autor): https://zaoseq.com
