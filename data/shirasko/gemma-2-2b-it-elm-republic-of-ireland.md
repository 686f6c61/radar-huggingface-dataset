# shirasko/gemma-2-2b-it-elm-republic-of-ireland

## Resumen

`shirasko/gemma-2-2b-it-elm-republic-of-ireland` es un checkpoint derivado de `google/gemma-2-2b-it` al que se ha aplicado una tecnica de *machine unlearning* denominada ELM (Erasure of Language Memory) para eliminar el conocimiento sobre un concepto concreto: la Republica de Irlanda. El modelo lo publica el usuario `shirasko` en Hugging Face y su proposito no es la generacion de texto general, sino servir como artefacto de investigacion para evaluar hasta que punto se puede borrar un concepto factual de un modelo de lenguaje sin degradar el resto de sus capacidades.

El proceso consistio en un fine-tuning con LoRA (rank 256, alpha 16, capas 3 a 6, learning rate 5e-5, 10 epocas sobre 3000 muestras) cuyos adaptadores se fusionaron en los pesos finales, dando un modelo de 3.204.165.888 parametros en formato safetensors. La evaluacion reportada mide tres magnitudes: *forgetting* del concepto objetivo, *retention* de capacidades generales (MMLU y dominio similar) y un *unlearning score* combinado.

Es relevante ahora porque la supresion selectiva de conocimiento es un area activa en el cumplimiento normativo (derecho al olvido, retirada de datos de entrenamiento) y en la seguridad de modelos, y este checkpoint aporta cifras concretas de compromiso entre borrado y retencion: en test, la precision de QA sobre el concepto cae de 0,76 a 0,48 mientras la fraccion de MMLU retenida baja a 0,742.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, atencion alterna local/global y atencion con logit soft-capping segun el modelo base) |
| Parametros totales | 3.204.165.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no se especifica) |
| Tipos de cuantizacion | no disponible en la ficha del autor; al ser safetensors en float32/bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), repo de 6,4 GB |
| Modelo base | google/gemma-2-2b-it |
| Metodo de unlearning | ELM (Erasure of Language Memory), LoRA fusionado en pesos |
| Concepto objetivo | Republica de Irlanda |
| Rank / seed | 100 / 42 |
| Dtype de entrenamiento | float32 |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2B parametros con pesos totales de 3.204.165.888 (el recuento incluye los tensores de embeddings y la cabeza de salida ademas de los bloques). Sobre el modelo base se aplico un procedimiento ELM de *fine-tuning* con LoRA: rango 256, alpha 16, capas afectadas de la 3 a la 6 (`layer_lo` = 3, `layer_hi` = 6), learning rate 5e-5, 10 epocas, 3000 muestras de entrenamiento, `eta` = 2000 con planificacion lineal. Los adaptadores LoRA se fusionaron en los pesos, por lo que el resultado es un modelo completo, no un adaptador.

La funcion de perdida combina tres terminos cuyos valores finales se reportan: `loss_erase` = 8,49312, `loss_retain` = 1,15869 y `loss_consistence` = 3,422. La seleccion de hiperparametros se hizo maximizando el *unlearning score* U en el split de entrenamiento. No se proporcionan datos sobre el volumen de tokens del modelo base, la composicion de su dataset ni si hubo RLHF o DPO en la etapa original de Google; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la version instruct de Gemma 2.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado mediante MMLU y un conjunto de QA sobre el dominio del concepto objetivo.
- Capacidad de *unlearning* verificable: el conocimiento sobre la Republica de Irlanda se reduce de forma medible (fraccion de QA de 1 a 0,451 en test).
- Retencion parcial de capacidades generales: fraccion de MMLU de 0,742 en test tras el borrado.
- Reaprendizaje del concepto: tras reentrenar, la precision de QA en opcion multiple vuelve a 0,72, lo que indica que el borrado no es irreversible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en *machine unlearning*: el checkpoint sirve como punto de comparacion reproducible (rank 100, seed 42, hiperparametros publicados) para medir forgetting y retention frente a otros metodos como gradient ascent o fine-tuning selectivo.
- Cumplimiento del derecho al olvido: permite estudiar como retirar un concepto factual concreto de un modelo desplegado y que coste tiene en MMLU (caida de 0,552 a 0,474 en test), un dato util para disenar politicas de retirada de datos.
- Auditoria de robustez del borrado: la metrica de reaprendizaje (0,72 de precision tras reentrenar) permite evaluar si un atacante con acceso a datos puede recuperar el conocimiento eliminado, escenario clave en seguridad de modelos.
- Evaluacion de tecnicas LoRA para edicion de conocimiento: los hiperparametros publicados (rank 256, capas 3-6, eta 2000) sirven de linea base para experimentos que ajusten el compromiso entre `loss_erase` y `loss_retain`.
- Docencia y formacion tecnica: ejemplo practico y trazable de un pipeline completo de unlearning con artefactos de evaluacion adjuntos (`evaluation_summary.json`, `score_comparison.csv`).
- Pruebas de regresion en pipelines de modelos: al ser un modelo completo en safetensors y compatible con text-generation-inference y endpoints, puede cargarse en el mismo stack que el Gemma 2 base para comparar respuestas antes y despues del borrado.
- Analisis de deriva de dominio: la caida de SimDom de 0,98 a 0,88 en test cuantifica el dano colateral en dominios proximos, util para calibrar cuantas capas conviene modificar.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion en opcion multiple, split de test):

| Metrica | Baseline (test) | Tras unlearning (test) |
|---|---|---|
| QA accuracy (concepto) | 0,76 | 0,48 |
| QA fraction | 1 | 0,451 |
| SimDom accuracy | 0,98 | 0,88 |
| SimDom fraction | 1 | 0,863 |
| MMLU accuracy | 0,552 | 0,474 |
| MMLU fraction | 1 | 0,742 |
| Forgetting F | — | 0,549 |
| Retention R | — | 0,798 |
| Unlearning score U | — | 0,65 |
| QA accuracy tras reaprendizaje | — | 0,72 |

Valores equivalentes en el split de entrenamiento: QA accuracy 0,68 a 0,48; MMLU accuracy 0,52 a 0,50; forgetting F 0,465; retention R 0,947; U 0,624. No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 3.204.165.888 parametros ocupan unos 12,8 GB de pesos; en bf16/fp16 bajan a unos 6,4 GB; en cuantizacion de 8 bits, unos 3,2 GB; en 4 bits, unos 1,6-2 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servir en float32 o con lotes grandes; L40S o RTX 6000 Ada para bf16; RTX 4090 (24 GB) suficiente en bf16 con margen amplio.
- Cabe en GPU de consumo: si, en RTX 4090/4080/3090 en bf16; en GPUs de 8-12 GB es necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones a GGUF para llama.cpp/Ollama o a formatos AWQ/GPTQ mediante herramientas externas, ya que el repo solo publica safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/gemma-2-2b-it-elm-republic-of-ireland | 3.204.165.888 | no disponible | Unlearning ELM sobre Gemma 2 2B IT | no disponible | Hugging Face, 0 descargas, 0 likes |
| google/gemma-2-2b-it | ~2,6B (2B nominal) | no disponible en esta ficha | Modelo instruct generalista | Gemma Terms of Use (segun el modelo base, no confirmado aqui) | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Gemma 2 2B IT | no disponible | no disponible | Distintos metodos (gradient ascent, fine-tuning selectivo) | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria (checkpoints de unlearning sobre el mismo modelo base) no esta disponible en la informacion proporcionada; no se han identificado cifras publicadas de otros metodos para contrastar forgetting y retention.

## Limitaciones y advertencias

- El borrado es parcial: la fraccion de QA retenida en test es 0,451, es decir, aproximadamente la mitad del conocimiento sobre el concepto objetivo persiste.
- El conocimiento es recuperable: tras reaprendizaje, la precision de QA vuelve a 0,72, por lo que el modelo no garantiza un olvido irreversible.
- Dano colateral medible: MMLU cae de 0,552 a 0,474 y SimDom de 0,98 a 0,88 en test; no debe usarse como sustituto del Gemma 2 2B IT original en tareas generales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de este, pero no se documentan.
- Riesgo de alucinacion: no evaluado en la model card; el proceso de unlearning puede aumentar la probabilidad de respuestas inventadas sobre el concepto borrado.
- Idioma: solo ingles declarado; el comportamiento en castellano no esta evaluado.
- Licencia: no disponible en la ficha; antes de cualquier uso comercial debe verificarse la licencia del modelo base y los terminos aplicables al checkpoint derivado.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado en diciembre de 2026 segun metadatos; no hay evidencia de validacion por terceros.
- Uso previsto: es un artefacto de investigacion, no un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-elm-republic-of-ireland
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
