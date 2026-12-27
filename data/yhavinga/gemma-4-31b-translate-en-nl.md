# yhavinga/gemma-4-31b-translate-en-nl

## Resumen

`gemma-4-31b-translate-en-nl` es un modelo de traduccion unidireccional ingles-danes (`en → nl`) publicado por el usuario `yhavinga` el 20 de diciembre de 2026, obtenido mediante fine-tuning completo de los 30,7 B parametros del modelo base `google/gemma-4-31B` en precision maestra `float32` sobre TPU con JAX/MaxText. El objetivo es resolver un problema especifico y bien documentado en la model card: los LLM genericos de gran tamano producen traducciones al neerlandes atrapadas entre dos extremos, el "translationese" con esqueleto sintactico ingles (clausulas escindidas, orden de palabras calcado) y la prosa sobre-simplificada de registro B1 con fragmentos telegraficos.

El modelo traduce prosa de varios parrafos a neerlandes idiomatico respetando el orden verbo-segundo (V2) y el ritmo del campo medio neerlandes, y garantizando la conservacion integra de nombres, cifras, saltos de parrafo, encabezados Markdown y bloques de codigo. Es un traductor especializado, no un chatbot de proposito general, y su checkpoint unico admite dos modos de inferencia controlados por el parametro `enable_thinking` del chat template: modo A (sin tokens de pensamiento, maxima precision) y modo B (plan de traduccion interno inspeccionable de unas 90 palabras).

Su relevancia actual radica en que el propietario ha publicado tambien el paper tecnico preliminar que documenta por que los traductores con ajuste por instrucciones se estancan en neerlandes, ocho brazos de post-entrenamiento `-it` y ocho ablaciones de pipeline controladas, ademas de versiones cuantizadas GGUF y el dataset de back-translation refinada de 8.000 pasajes parlamentarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), multimodal imagen-texto segun pipeline del repositorio |
| Parametros totales | 31.273.088.876 (segun metadatos del Hub; la model card cita 30,7 B de parametros de lenguaje) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat16` en el checkpoint principal; versiones GGUF cuantizadas de 18,7 GB a 32,6 GB en el repositorio `yhavinga/gemma-4-31b-translate-en-nl-GGUF` |
| Idiomas soportados | Ingles (`en`) y neerlandes (`nl`) |
| Licencia | Apache 2.0, con enlace a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | `safetensors` (62,6 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning completo ("end-to-end") sobre el modelo preentrenado base `google/gemma-4-31B`, no sobre la variante `-it`. El entrenamiento se ejecuto en precision maestra `float32` con el stack MaxText/JAX sobre TPU, segun las etiquetas del repositorio. Partir del modelo base en lugar del ajustado por instrucciones es una decision deliberada del autor: el paper citado sostiene que el post-entrenamiento instructivo ancla el modelo a la sintaxis inglesa al traducir a neerlandes, y que reentrenar desde el base permite escapar de ese anclaje sintactico.

Los datos de entrenamiento combinan datasets propios de back-translation refinada (`yhavinga/dutch-prose-refined-bt-en-nl-gemma4` y `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4`), prosa neerlandesa moderna (`HuggingFaceFW/fineweb-2`, `yhavinga/dutch-handelingen-modern`, `yhavinga/flan-nl`) y corpus paralelos clasicos (`Helsinki-NLP/europarl`, `Helsinki-NLP/opus_books`, `sentence-transformers/parallel-sentences-global-voices`). El numero total de tokens de entrenamiento y la mezcla exacta de proporciones no estan disponibles en la informacion proporcionada. No se documenta explicitamente el uso de RLHF o DPO.

La innovacion tecnica destacada es el modo dual de inferencia: en modo B el modelo escribe primero un plan interno de traductor en neerlandes de aproximadamente 90 palabras (registro, trato `u`/`je`, donde mantener el aliento de las oraciones multiclausula, y de dos a cuatro construcciones inglesas a reestructurar) antes de emitir la traduccion, lo que permite inspeccionar la racionalizacion. El control se realiza via `enable_thinking` en `tokenizer.apply_chat_template(...)`, y el formato de turno utiliza las etiquetas de canal del chat template.

## Capacidades

- Traduccion unidireccional ingles → neerlandes de prosa de varios parrafos, con preservacion estricta de proposiciones, nombres propios, cifras, saltos de parrafo y formato Markdown (encabezados y bloques de codigo vallados).
- Modo A (`enable_thinking=False`): traduccion directa sin tokens de razonamiento, recomendado como opcion por defecto por maxima precision.
- Modo B (`enable_thinking=True`): emision previa de un plan interno de traduccion en neerlandes, inspeccionable, antes de la traduccion final.
- Generacion de texto y conversacion en pipeline `text-generation`; etiqueta adicional `image-text-to-text` en el repositorio heredada del modelo base.
- Capacidad multilingue limitada al par ingles-neerlandes: no es un modelo multilingue general.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento matematico, vision operativa ni modo de audio en la informacion disponible.
- El modelo es un traductor especializado, no un chatbot de proposito general: no se recomienda para tareas fuera de la traduccion `en → nl`.

## Casos de uso

- **Traduccion editorial de articulos de prensa y ensayos largos**: el modelo esta optimizado para periodismo denso y ensayistica expositiva, manteniendo el arco retorico en oraciones periodicas neerlandesas completas en lugar de fragmentarlas en frases cortas. El modo A evita la deriva de plan-parafraseo en estos generos.
- **Localizacion de documentacion tecnica y Markdown**: al preservar encabezados Markdown y bloques de codigo vallados, se puede usar para traducir READMEs, guias y documentacion de repositorios sin romper el formateo ni el codigo.
- **Trabajo terminologico en dominios parlamentarios y juridicos**: el corpus de entrenamiento incluye actas de la Segunda Camara neerlandesa (`handelingen-tweede-kamer`) y Europarl, lo que resulta adecuado para traducir disposiciones, actas y textos institucionales con terminologia consistente.
- **Traduccion literaria de ficcion y narrativa**: en modo B, con plan de traduccion previo, el modelo lidera la comparativa frente al `31B-it` del autor en prosa narrativa (56,1% de victorias); se usaria para relatos y novelas donde el ritmo del campo medio importa.
- **Pipeline basado en batch con cuantizacion GGUF en hardware modesto**: desplegando las versiones GGUF (18,7 GB a 32,6 GB) en `llama.cpp` o LM Studio se puede traducir en local sobre una GPU de 24 GB, adecuado para flujos de traduccion masiva sin presupuesto de API.
- **Traduccion auditable con trazabilidad de decisiones**: en modo B se obtiene un plan interno de traduccion en neerlandes que documenta registro y reestructuraciones; util en entornos editoriales que requieren justificar decisiones de traductor.
- **Generacion de datos paralelos para entrenamiento propio**: el autor publica el dataset de back-translation refinada y el modelo puede usarse para producir pares `en → nl` adicionales aprovechando su coherencia idiomatica.

## Benchmarks y rendimiento

Evaluado sobre todos los documentos validos del conjunto `eval250` con un juez independiente de WMT-ESA/MQM (`gpt-6.2-sol`, no Google), comparado contra el `google/gemma-4-31B-it` sin tocar:

| Metrica | `gemma-4-31b-translate-en-nl` | `google/gemma-4-31B-it` |
|---|---|---|
| Tasa de victoria (modo A, global) | 55,1% | 44,9% (impl.) |
| Puntuacion WMT-ESA (modo A) | 82,0 | 81,3 |
| Tasa de victoria en prosa narrativa (modo A) | 69,0% | No disponible en la informacion proporcionada |
| Tasa de victoria en dialogo conversacional (modo B) | 61,2% | No disponible en la informacion proporcionada |
| Tasa de victoria en prosa narrativa (modo B) | 56,1% | No disponible en la informacion proporcionada |

No se han publicado tablas comparativas con otros sistemas de traduccion (DeepL, Google Translate, NLLB, modelos `nl`-especificos) en la informacion disponible.

## Requisitos de hardware

- **VRAM para el checkpoint sin cuantizar (`bfloat16`)**: aproximadamente 63 GB, tal como indica la model card.
- **GPU recomendadas**: una GPU de 80 GB (H100 o A100-80GB) o dos GPU de 48 GB.
- **GPU de consumo**: no cabe el modelo sin cuantizar en GPUs consumer de 24 GB; para RTX 4090 y similares hay que usar las versiones GGUF del repositorio `yhavinga/gemma-4-31b-translate-en-nl-GGUF`, con pesos entre 18,7 GB y 32,6 GB segun cuantizacion. Tambien es operativo en Apple Silicon mediante la misma ruta GGUF.
- **Opciones de despliegue**: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` (esquema Quickstart documentado con `PROMPT_TEMPLATE`); `llama.cpp` y LM Studio para GGUF; el repositorio incluye la etiqueta `endpoints_compatible` para Inference Endpoints. No se documenta soporte especifico de vLLM ni TGI.
- **Latencia y throughput**: no disponibles. El modo A elimina la latencia de los tokens de pensamiento; el modo B anade el coste de un plan interno de aproximadamente 90 palabras.
- **Requisitos de entrada**: se recomienda usar el `PROMPT_TEMPLATE` documentado en la model card para la tarea de traduccion y no alimentar prompts de proposito general.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Notas |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl` | 31,27 B | No disponible | Traduccion `en → nl` especializada | Apache 2.0 | Checkpoint unico con modos A y B; GGUF disponibles |
| `google/gemma-4-31B-it` | 31 B | No disponible | Asistente general multimillon | Licencia Gemma 4 | Referencia del paper: 82,0 vs 81,3 WMT-ESA en favor del traductor |
| `google/gemma-4-31B` | 31 B | No disponible | Base preentrenado | Licencia Gemma 4 | Punto de partida del fine-tuning |
| Otros sistemas `en → nl` (NLLB, DeepL, modelos `nl`-especificos) | No disponible | No disponible | Traduccion | No disponible | Sin datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- **Unidireccional y monolingue**: solo traduce de ingles a neerlandes. No es un chatbot general, no responde preguntas ni ejecuta tareas fuera de la traduccion. Utilizarlo como asistente daria resultados pobres.
- **Riesgo de alucinacion estructural**: la model card insiste en preservar "cada proposicion, nombre, numero y parrafo"; no obstante, como cualquier modelo generativo, existe riesgo de omitir o parafrasear detalles en textos densos. El modo B puede inducir "deriva de plan-parafraseo" en periodismo denso y ensayos expositivos, razon por la que el modo A se recomienda como predeterminado.
- **Longitud de contexto desconocida**: no se ha publicado el contexto maximo efectivo; el entrenamiento se centra en documentos de varios parrafos, no en libros completos.
- **Idiomas**: no soporta mas que `en` y `nl`; entradas en otros idiomas o en variantes dialectales del neerlandes no estan validadas.
- **Licencia**: el repo declara Apache 2.0 pero enlaza a la licencia de Gemma 4; deben revisarse conjuntamente ambas condiciones, incluidas las restricciones de uso prohibido de la licencia Gemma, antes de un despliegue comercial.
- **Datos de entrenamiento no totalmente documentados**: el mix exacto y el numero de tokens de cada dataset no estan disponibles; el dataset de back-translation sintetica introduce posible sesgo de traduccion inversa que no ha sido cuantificado en la informacion disponible.
- **Sesgos**: procede mayoritariamente de corpus parlamentarios neerlandeses y de `fineweb-2`; el estilo resultante favorece registros formales y puede sonar demasiado institucional en generos informales o coloquiales, aunque el modo B mitiga esto en dialogo conversacional.
- **Evaluacion unica**: los resultados provienen de un solo juez automatico (`gpt-6.2-sol`) sobre `eval250`, sin evaluacion humana ni comparacion con sistemas comerciales de traduccion, por lo que la generalizacion fuera de ese conjunto no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Version GGUF: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Dataset de back-translation refinada (rebanada parlamentaria CC0, 8.000 pasajes): https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper tecnico (preprint, diciembre de 2026, titulado en la model card): *Why Instruction-Tuned Translators Plateau: Escaping Syntactic Anchoring in Dutch by Rebuilding from a Pretrained Base* (enlace no disponible en la informacion proporcionada)
