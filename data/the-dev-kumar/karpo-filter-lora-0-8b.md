# the-dev-kumar/karpo-filter-lora-0.8b

## Resumen

karpo-filter-lora-0.8b es un conjunto de dos adaptadores LoRA (mas una cabeza de decision reentrenada) sobre el modelo base MachinePulseAI/karpo-decision-0.8B, un modelo de decision de 0,8 mil millones de parametros que no genera texto, sino que devuelve una distribucion sobre las opciones de un conjunto fijo de preguntas en un unico forward pass. Lo desarrolla el usuario the-dev-kumar y resuelve dos tareas concretas dentro de una pipeline de limpieza de corpus web crudo: evaluar la calidad de un documento (quality_gate) y auditar si una reescritura ha preservado el significado original (rewrite_audit).

El modelo es relevante porque ataca el cuello de botella del filtrado de Common Crawl y corpus similares con un coste computacional muy bajo: al ser un clasificador de decision de 0,8B y no un generador, puede colocarse delante de cada documento del corpus sin el coste de generar texto. La separacion en dos adaptadores responde a un hallazgo empirico: un unico adaptador para ambas habilidades rendia peor en las preguntas de calidad que un ajuste especializado.

Los adaptadores usan LoRA con rango 8 y alpha 16 sobre las proyecciones q/k/v/o, in_proj_qkv/qk/b/a, out_proj y el MLP, con 5,7 millones de parametros entrenables (0,7% del modelo). La cabeza de decision (255x1024, fp32) debe cargarse junto al adaptador, ya que el LoRA desplaza los estados ocultos a una distribucion para la que la cabeza original no fue ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision sobre backbone transformer (base: MachinePulseAI/karpo-decision-0.8B); adaptadores PEFT LoRA |
| Parametros totales | 0,8B (modelo base); 5,7M entrenables en los adaptadores (0,7%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (con chunking y agregacion para documentos mas largos) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el ejemplo de uso emplea float16) |
| Idiomas soportados | no disponible (el modelo incluye una pregunta is_english en el quality gate) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, readout.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo base es un transformer de 0,8B disenado como modelo de decision: en un unico forward pass devuelve una distribucion sobre las opciones de un conjunto fijo de preguntas, sin generar texto. Sobre el se aplican dos adaptadores LoRA independientes (r=8, alpha=16, dropout 0,05) que cubren todas las proyecciones que invoca el forward empaquetado del checkpoint (q/k/v/o_proj, in_proj_qkv/qk/b/a, out_proj y el MLP), junto con una cabeza de decision de 255x1024 en fp32 reentrenada de forma conjunta. La cabeza representa 261k de los 5,7M parametros entrenados y debe cargarse siempre con el adaptador.

El entrenamiento usa entropia cruzada con ponderacion de clases (frecuencia inversa de raiz cuadrada, limitada a 5x) para evitar que las etiquetas raras colapsen a "siempre falso". Se realizaron 600 pasos para el adaptador de calidad y 1000 para el de auditoria, con schedule coseno y warmup, fp16 y gradient checkpointing sobre una T4, batches empaquetados a 2.048 tokens y batch efectivo de 2 packs. La seleccion de checkpoint se hizo sobre macro-F1 de validacion, no sobre accuracy. Los datos consisten en 540 documentos de calidad (paginas web reales con defectos inyectados, etiquetados por Gemma) y 358 pares de reescritura (originales perturbados y reescrituras de Gemma juzgadas por Gemma), con un 15% reservado para validacion.

## Capacidades

- Clasificacion de calidad documental: emite un veredicto ok / minor_fix / major_fix / drop, el tipo de problema (11 clases), el valor de contenido (0-4) y flags de idioma, truncamiento y PII.
- Auditoria de reescrituras: emite accept / accept_with_note / reject, el tipo de deriva (9 clases), indicadores de significado preservado, hechos perdidos, hechos inventados, cambio de alcance y seguridad de sustitucion.
- Clasificacion de texto multietiqueta en un unico forward pass, sin generacion.
- Procesamiento de documentos largos mediante chunking y agregacion mas alla de los 32.768 tokens.
- Procesamiento de pares original/reescritura largos mediante ventanas alineadas.
- Deteccion de PII a nivel de flag (con reservas importantes, ver limitaciones).
- Integracion via la libreria karpo_filter (pip install "karpo-decision[qwen]") o carga PEFT directa.
- No soporta tool calling, agentes ni generacion de texto por diseno.

## Casos de uso

- Filtrado de corpus web a escala: colocar el quality gate delante de cada documento de un crawl para descartar paginas de baja calidad antes de entrenar, aprovechando que un unico forward pass de 0,8B es ordenes de magnitud mas barato que un generador.
- Control de calidad en pipelines de aumento de datos: auditar con rewrite_audit las reescrituras generadas por un modelo grande antes de incorporarlas al corpus, rechazando las que pierden o inventan hechos.
- Deteccion de truncamiento y contenido incompleto: usar la flag is_truncated (macro-F1 0,951) para descartar documentos cortados a mitad de frase en la fase de extraccion.
- Deduplicacion y limpieza previa a entrenamiento: combinar el veredicto de calidad con el tipo de problema para enrutar documentos a reparacion automatica (minor_fix) o descarte (drop).
- Monitorizacion de deriva en sistemas de parafraseo en produccion: ejecutar el auditor sobre pares original/salida para detectar cambios de alcance o hechos inventados antes de publicar contenido reescrito.
- Investigacion sobre calidad de datos: usar los scores como senal objetiva para estudiar la relacion entre calidad del corpus y rendimiento de modelos entrenados con el.
- Pre-filtrado barato en pipelines de anotacion: priorizar que documentos merecen revision humana o etiquetado caro, usando el gate como primera pasada.

## Benchmarks y rendimiento

Resultados sobre el split de validacion completo (81 documentos de calidad, 53 pares de reescritura), tras corregir los generadores de etiquetas. Se reporta acc / macro-F1.

Quality gate:

| Pregunta | Cabeza original | Con adaptador quality_gate |
|---|---|---|
| verdict (4 clases) | 0,778 / 0,771 | 0,852 / 0,831 |
| issue (11 clases) | 0,753 / 0,700 | 0,889 / 0,824 |
| content_value (0-4) | 0,790 / 0,442 | 0,790 / 0,442 |
| is_english | 0,951 / 0,487 | 0,988 / 0,925 |
| is_truncated | 0,926 / 0,481 | 0,988 / 0,951 |
| has_pii | 0,975 / 0,910 | 0,975 / 0,910 |

Rewrite audit:

| Pregunta | Cabeza original | Con adaptador rewrite_audit |
|---|---|---|
| verdict (3 clases) | 0,679 / 0,430 | 0,868 / 0,806 |
| drift (9 clases) | 0,660 / 0,600 | 0,868 / 0,854 |
| meaning_preserved | 0,755 / 0,723 | 0,906 / 0,903 |
| facts_lost | 0,868 / 0,465 | 0,943 / 0,848 |
| facts_invented | 0,943 / 0,771 | 0,981 / 0,939 |
| scope_changed | 0,887 / 0,470 | 0,962 / 0,906 |
| safe_to_replace | 0,698 / 0,411 | 0,925 / 0,903 |

Como referencia, el checkpoint publicado en zero-shot obtuvo 0,389 en el veredicto de calidad y 0,182 en el de auditoria, respondiendo casi siempre ok / accept.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0,8B en fp16 ocupa aproximadamente 1,6 GB de pesos; en int8 unos 0,8 GB y en int4 unos 0,4 GB, mas overhead de activaciones y de la cabeza de decision (255x1024 en fp32). Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una T4, lo que indica que la inferencia cabe holgadamente en GPUs de gama media; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM libre (GTX 1650, RTX 3060, etc.), dado el tamano de 0,8B.
- Opciones de despliegue: la via documentada es la libreria karpo_filter (pip install "karpo-decision[qwen]") con device y dtype configurables; tambien carga PEFT directa aplicando el adaptador al backbone antes de construir el forward empaquetado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno de un unico forward pass sugiere latencia baja por documento, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia de categoria, se puede comparar con clasificadores de calidad de datos genericos basados en modelos de 0,5B-1B (por ejemplo, variantes de Qwen2.5-0.5B o SmolLM2-1.7B ajustadas para clasificacion), pero no se han publicado metricas cruzadas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karpo-filter-lora-0.8b | 0,8B base + 5,7M adaptadores | 32.768 | Filtrado de calidad y auditoria de reescrituras | apache-2.0 | Hugging Face |
| Clasificadores genericos 0,5B-1B ajustados | 0,5B-1,7B | variable | Clasificacion de texto general | variable | variable |
| Modelos de decision especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- content_value esta sesgado a la baja: nueve de doce discrepancias de valor son casos con gold 3-4 puntuados como 2, y la cabeza solo predice niveles 1 y 2. No usar como criterio de filtrado.
- La deteccion de PII es poco fiable en ambas direcciones: un directorio de direcciones y telefonos se puntuo como clean, mientras que una pagina de enlaces de navegacion se marco como PII. Usar un detector de PII dedicado.
- El modelo no genera texto: solo devuelve distribuciones sobre preguntas fijas; no puede usarse como reescritor, solo como filtro.
- La cabeza de decision debe cargarse siempre junto al adaptador; cargar solo el LoRA produce resultados invalidos.
- El tamano de validacion es reducido (81 documentos y 53 pares), por lo que las metricas tienen alta varianza; el autor verifico manualmente las 34 discrepancias del held-out.
- Los datos de entrenamiento se etiquetaron con Gemma y las reescrituras se juzgaron con Gemma, lo que puede introducir sesgos del modelo etiquetador.
- No hay informacion sobre idiomas soportados mas alla de la flag is_english, ni sobre sesgos demograficos o culturales.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero si el riesgo de falsos positivos y negativos en las clasificaciones.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base MachinePulseAI/karpo-decision-0.8B, no confirmada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-dev-kumar/karpo-filter-lora-0.8b
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
