# yhavinga/gemma-4-31b-translate-en-nl

## Resumen

`gemma-4-31b-translate-en-nl` es un modelo de traduccion dedicada de ingles a neerlandes (`en → nl`) desarrollado por el usuario de Hugging Face yhavinga mediante ajuste fino del modelo base `google/gemma-4-31B`. A diferencia de un LLM generalista, esta entrenado especificamente para traducir prosa de multiples parrafos a un neerlandes idiomatico, evitando dos fallos tipicos de los traductores LLM: el "translationese" con esqueleto sintactico ingles (orden de clausulas, infinitivos apilados, calcos lexicos) y la simplificacion excesiva al estilo "B1" que fragmenta periodos complejos.

El modelo cuenta con 31.273.088.876 parametros (aproximadamente 31,3 mil millones) y se entreno de extremo a extremo en todos los parametros del modelo de lenguaje en precision maestra `float32`, partiendo del modelo preentrenado crudo en lugar de un checkpoint ya instruido. Incluye un modo dual de inferencia: Mode A sin tokens de razonamiento (traduccion inmediata) y Mode B con un plan interno de traductor (~90 palabras en neerlandes) antes de emitir la traduccion, lo que segun el autor mejora la calidad en un 66,0 % frente a Mode A sobre 250 documentos de evaluacion.

Es relevante porque demuestra que el ajuste fino sobre el modelo base crudo, con un dataset de retro-traduccion refinado (incluyendo una porcion parlamentaria publicada bajo CC0), supera el plateau de calidad que habitualmente alcanzan los traductores instruidos, y porque conserva un unico checkpoint con dos modos de uso, permitiendo elegir entre latencia minima y maxima calidad sin cambiar de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, multimodal image-text-to-text en el modelo base; fine-tune especializado en texto) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Checkpoint original en `bfloat16`; GGUFs cuantizados de 18,7 GB a 32,6 GB para `llama.cpp` / LM Studio |
| Idiomas soportados | Ingles (`en`) y neerlandes (`nl`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | `safetensors` (libreria `transformers`); versiones GGUF en repo separado |
| Tamano del repositorio | 62,6 GB |
| Precision de entrenamiento | `float32` en todos los parametros del modelo de lenguaje |
| Modos de inferencia | Dual-mode mediante `enable_thinking` en `tokenizer.apply_chat_template(...)` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B`, un modelo base de la familia Gemma 4 cuyo `pipeline_tag` original es `image-text-to-text`, aunque el fine-tune se especializa en generacion de texto y traduccion. El ajuste fino se realizo de extremo a extremo sobre todos los parametros del modelo de lenguaje (30,7 mil millones segun la model card) en precision maestra `float32`, sin congelar capas, y utilizando infraestructura MaxText sobre JAX y TPU. La model card indica que el entrenamiento parte del modelo preentrenado crudo y no de un checkpoint instruido, lo que segun el autor evita el anclaje sintactico que sufren los traductores con post-entrenamiento instructivo.

Los datos de entrenamiento provienen de varios conjuntos: `yhavinga/dutch-prose-refined-bt-en-nl-gemma4` (retro-traduccion refinada de prosa neerlandesa, con una porcion parlamentaria publicada bajo CC0 de 8.000 pasajes), `yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4` (retro-traduccion de actas del parlamento neerlandes), `HuggingFaceFW/fineweb-2`, `yhavinga/dutch-handelingen-modern`, `Helsinki-NLP/europarl`, `Helsinki-NLP/opus_books`, `sentence-transformers/parallel-sentences-global-voices` y `yhavinga/flan-nl`. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el modo dual dentro de los mismos pesos: con `enable_thinking=True`, el modelo genera primero un plan interno de traductor en neerlandes (registro, tratamiento `u`/`je`, donde mantener el aliento de las frases multi-clausula y 2 a 4 construcciones inglesas a reestructurar) dentro de un bloque de pensamiento delimitado por etiquetas think del canal `thought`, antes de emitir la traduccion. Segun la model card, Mode B supera a Mode A en 165 frente a 85 victorias sobre 250 documentos (66,0 %, p = 4,7 × 10^-7), con maximos en dialogo conversacional (76,0 %) y prosa narrativa (70,0 %).

## Capacidades

- Traduccion unidireccional de ingles a neerlandes (`en → nl`) de prosa multi-parrafo y documentos completos.
- Preservacion estricta de nombres propios, cifras, saltos de parrafo, encabezados Markdown y bloques de codigo cercados.
- Produccion de neerlandes idiomatico con orden verbo-segundo (V2) nativo y ritmo de campo medio, disolviendo construcciones escindidas inglesas.
- Modo dual: Mode A (sin tokens de pensamiento, latencia minima) y Mode B (plan interno de traduccion de ~90 palabras en neerlandes).
- Capacidad de seguir un prompt de traduccion detallado con instrucciones de concision, tono y formato.
- No es un chatbot de proposito general: la model card lo describe explicitamente como traductor unidireccional `en → nl`.
- Capacidades heredadas del modelo base (por ejemplo, procesamiento de imagenes segun el `pipeline_tag` `image-text-to-text`) no estan documentadas para este fine-tune.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Traduccion por lotes de alta productividad: con Mode A (`enable_thinking=False`) se pueden traducir grandes volumenes de documentos tecnicos o Markdown en paralelo, sin coste de latencia por razonamiento, manteniendo formato y bloques de codigo.
- Traduccion editorial de prosa literaria y narrativa: Mode B es especialmente adecuado para periodos largos y arcos retoricos, donde la model card reporta un 70,0 % de preferencia sobre Mode A en prosa narrativa.
- Localizacion de documentacion tecnica y software: el modelo preserva encabezados Markdown, bloques de codigo y cifras, lo que lo hace apto para traducir README, guias y manuales de producto al neerlandes sin romper el formato.
- Traduccion de dialogos y conversaciones: Mode B alcanza su mejor rendimiento en dialogo conversacional (76,0 %), util para subtitulos, guiones o transcripciones.
- Adaptacion de comunicaciones corporativas o institucionales al neerlandes idiomatico: evita los cliches de "lenguaje claro corporativo" descritos en la model card, manteniendo el registro y el tono original.
- Traduccion de corpus parlamentarios y documentos administrativos: el entrenamiento incluye actas del Tweede Kamer (camara baja neerlandesa) y `europarl`, lo que lo hace adecuado para textos institucionales con vocabulario especializado.
- Evaluacion e investigacion en traduccion automatica: el modelo puede emplearse como sistema de referencia en experimentos sobre desanclaje sintactico o retro-traduccion, al ser un checkpoint publico con dataset de retro-traduccion CC0 asociado.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.). El unico dato comparativo publicado es la evaluacion humana o automatica de preferencia entre Mode A y Mode B sobre 250 documentos de evaluacion:

| Comparacion | Resultado | Significancia |
|---|---|---|
| Mode B frente a Mode A (250 documentos) | 165 frente a 85 (66,0 %) | p = 4,7 × 10^-7 |
| Mode B frente a Mode A en dialogo conversacional | 76,0 % | No disponible |
| Mode B frente a Mode A en prosa narrativa | 70,0 % | No disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el checkpoint completo en `bfloat16`: aproximadamente 63 GB, segun la model card (1× H100 o A100 de 80 GB, o 2× GPU de 48 GB).
- GGUFs cuantizados: repositorio `yhavinga/gemma-4-31b-translate-en-nl-GGUF` con tamanos de 18,7 GB a 32,6 GB, compatible con `llama.cpp` y LM Studio.
- Ejecucion en GPU de consumo: con las cuantizaciones GGUF mas pequenas (18,7 GB) es viable en GPUs de 24 GB de VRAM o Apple Silicon con memoria unificada suficiente; el checkpoint original no cabe en GPU consumer.
- Opciones de despliegue: `transformers` (libreria principal), `llama.cpp`, LM Studio y endpoint compatible (tag `endpoints_compatible`).
- Latencia y throughput: no se publican mediciones de latencia ni tokens por segundo en la informacion disponible; Mode A elimina los tokens de pensamiento, lo que reduce la latencia frente a Mode B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-translate-en-nl` | 31,3 B | No disponible | en, nl | Apache 2.0 | Traductor dedicado en → nl con modo dual; GGUFs disponibles |
| `google/gemma-4-31B` (modelo base) | ~31 B | No disponible | No disponible | Licencia de Gemma 4 (Apache 2.0 segun metadatos) | Modelo preentrenado multimodal; no especializado en traduccion en → nl |
| Traductores LLM genericos instruidos | Variable | Variable | Multilingues | Variable | La model card cita dos fallos tipicos: translationese y simplificacion B1; sin datos numericos comparativos |

No se dispone en la informacion proporcionada de modelos comparables con resultados cuantitativos especificos (por ejemplo, NLLB, Helsinki-NLP/opus-mt-en-nl o traduccion neuronal estadistica). La comparativa se limita a la descripcion cualitativa de la model card frente a los traductores LLM genericos.

## Limitaciones y advertencias

- El modelo es un traductor unidireccional `en → nl`; no es un chatbot de proposito general ni soporta traduccion en sentido inverso.
- Riesgo de alucinacion o de omision de detalles en textos muy largos: la model card exige preservar cada proposicion, nombre, numero y salto de parrafo, pero no se documentan evaluaciones cuantitativas de fidelidad.
- La longitud de contexto no esta disponible, por lo que no se puede garantizar el comportamiento en documentos extremadamente largos.
- Solo cubre los idiomas ingles y neerlandes; no esta entrenado para otras combinaciones.
- La licencia se declara como Apache 2.0 en los metadatos, pero los enlaces apuntan a la licencia de Gemma 4, lo que puede requerir revision legal para uso comercial en produccion.
- El rendimiento de Mode B se basa en una evaluacion de 250 documentos del autor; no se dispone de evaluaciones independientes.
- El checkpoint original requiere ~63 GB de VRAM, por lo que en produccion con hardware reducido es necesario recurrir a cuantizaciones GGUF, con posibles perdidas de calidad no cuantificadas.
- El modelo ha sido entrenado por un autor individual (yhavinga) y cuenta con muy poca traccion en el Hub (398 descargas, 0 likes en el momento de la ficha) frente a modelos establecidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- GGUFs cuantizados: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Dataset de retro-traduccion refinada (CC0 slice parlamentaria, 8.000 pasajes): https://huggingface.co/datasets/yhavinga/dutch-prose-refined-bt-en-nl-gemma4
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper tecnico (preprint, diciembre de 2026): *Why Instruction-Tuned Translators Plateau: Escaping Syntactic Anchoring from a Pretrained Base Model*; no se proporciona URL en la informacion disponible.
