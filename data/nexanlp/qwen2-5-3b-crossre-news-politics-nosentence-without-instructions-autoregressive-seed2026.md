# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026

## Resumen

NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026 es un ajuste fino completo (full fine-tuning) de Qwen/Qwen2.5-3B-Instruct orientado a la tarea de extraccion de relaciones (CrossRE, Cross-document Relation Extraction) sobre el dominio de noticias y politica. Lo desarrolla el usuario NexaNLP y se publica en el Hub el 24 de diciembre de 2026 con un tamaño de repositorio de 6,2 GB y 3.085.938.688 parametros.

El modelo deriva de la familia Qwen2.5 (arquitectura transformer densa, base de 3B parametros de la variante Instruct) y se ha entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, es decir, la variante sin prefijo de oracion y sin instrucciones, con semilla 2026. La model card indica que se guardan las diez condiciones de evaluacion en el directorio `evaluation/` del repositorio.

Su relevancia es limitada pero acotada: se trata de un checkpoint de investigacion para reproducir experimentos de extraccion de relaciones sobre noticias politicas, no de un modelo generalista. No se han publicado metricas, licencia ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-3B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posible a posteriori) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la model card ("follow its applicable license" del modelo base) |
| Formato de pesos | safetensors |
| Dataset de entrenamiento | fahmidiqbal/crossre_without_instructions_news-politics |
| Semilla | 2026 |
| Tamano del repositorio | 6,2 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3.085.938.688 parametros con atencion causal estandar. Sobre esa base se aplica un fine-tuning completo (no se observan tags de PEFT/LoRA en los metadatos), lo que explica el tamano de repositorio de 6,2 GB (pesos completos en safetensors, probablemente junto con el optimizador o checkpoints de evaluacion). Los metadatos del Hub confirman `base_model:finetune:Qwen/Qwen2.5-3B-Instruct`.

El entrenamiento se realiza sobre el dataset CrossRE en su variante sin instrucciones y sin prefijo de oracion (`without_instructions`, `nosentence`), con generacion autoregresiva y semilla 2026. La model card menciona ademas `without_instruction_ar`, lo que sugiere una configuracion centrada en generacion autoregresiva de la relacion (probablemente el formato de salida es una generacion textual de la tripleta o etiqueta, en lugar de clasificacion con head). No se especifica numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF/DPO adicionales; al partir de un Instruct, hereda el alineamiento del modelo base.

No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, MoE, etc.) en la informacion proporcionada.

## Capacidades

- Extraccion de relaciones (relation extraction) sobre noticias y contenido politico, en el formato CrossRE.
- Generacion de texto autoregresiva en un unico paso, con la salida de la relacion generada por el modelo.
- Hereda las capacidades del base Qwen2.5-3B-Instruct: generacion de texto, razonamiento, matematicas basicas y codigo, aunque el fine-tuning puede degradar tareas fuera del dominio.
- Soporte de tool calling / function calling: heredado del base Instruct; no verificado tras el fine-tuning.
- Capacidades multilingues: no disponibles (la model card no especifica idiomas, aunque el dataset es de noticias en ingles previsiblemente).
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- Extraccion de relaciones en corpus de noticias politicas: el modelo se usaria para generar la relacion entre entidades detectadas en un articulo, sustituyendo el paso de clasificacion por generacion autoregresiva. Adecuado porque el fine-tuning se ha hecho exactamente sobre ese dataset y dominio.
- Reproduccion de experimentos CrossRE: investigadores que necesiten re-crear la comparativa con semilla 2026 y las diez condiciones de evaluacion guardadas en `evaluation/`.
- Pipeline de construccion de grafos de conocimiento a partir de prensa: integrando el modelo en un flujo donde primero se hace NER y luego se extrae la relacion entre pares de entidades en noticias politicas.
- Filtrado y enriquecimiento de datasets de noticias: el modelo puede etiquetar relaciones entre politicos y organizaciones para construir datasets supervisados de forma automatica.
- Benchmark local de modelos de 3B en tareas de RE: util como baseline concreto frente a modelos generalistas como Qwen2.5-3B-Instruct sin fine-tune.
- Investigacion docente o demos academicas: por su tamano (3B) puede desplegarse en una GPU consumer, sirviendo para ilustrar fine-tuning completo y evaluacion en tareas cerradas de NLP.
- Analisis de discurso politico: extraer relaciones (apoyo, oposicion, nombramiento, critica) entre actores politicos en un corpus de noticias, siempre con validacion humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que las diez condiciones de evaluacion estan guardadas en `evaluation/` dentro del repositorio, pero no se especifican metricas (precision, recall, F1) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en fp16/bf16 (3.085 M parametros x 2 bytes + overhead de contexto), lo que exige al menos una GPU de 8 GB o dos de 4 GB; en cuantizacion 8 bits ~3,5-4 GB; en 4 bits ~2-2,5 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con >= 8 GB (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB). Para produccion en vLLM/TGI, A100 40 GB o H100 80 GB con holgura.
- Cabe en GPU consumer: si, en RTX 3060 8 GB, RTX 4060 8 GB, RTX 4090, siempre que la ventana de contexto no sea muy grande (el modelo base Qwen2.5-3B-Instruct soporta contextos largos que elevan el uso de VRAM).
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (si se convierte), Transformers con `AutoModelForCausalLM` en Precision fp16/bf16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026 | 3.085 M | No disponible | No disponible (hereda la del base) | Hub, 0 descargas | Fine-tune completo para CrossRE, dominio noticias/politica |
| Qwen/Qwen2.5-3B-Instruct | 3.085 M | No disponible en la informacion (modelo base) | No disponible en la informacion | Hub publico | Base sin fine-tune; no especializado en RE |
| Modelos CME/CrossRE de referencia (p. ej., variantes basadas en LLM 3B) | Variable | Variable | Variable | Academicos | Sin datos comparativos en esta busqueda |

No se dispone de datos de benchmark en la informacion proporcionada para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con licencia no especificada en la model card: la ficha dice "follow its applicable license" del modelo base, pero no declara una licencia propia. Antes de uso comercial, verificar la licencia de Qwen2.5-3B-Instruct (Apache 2.0 en el repositorio oficial de Qwen, aunque no consta en esta documentacion). Uso comercial no confirmado.
- Riesgo de alucinacion: al ser un modelo generativo autoregresivo para extraccion de relaciones, puede producir entidades o relaciones inventadas o mal formateadas, especialmente fuera del dominio de noticias politicas.
- Sin metricas publicadas en la ficha: no se puede confirmar el rendimiento real; las diez condiciones de evaluacion estan en el repositorio pero no se exponen en la documentacion revisada.
- Idioma: no declarado; el dataset fuente es de noticias en ingles, por lo que la calidad fuera de ese idioma no esta garantizada.
- Sesgos: no documentados; hereda los sesgos del corpus de noticias politicas y del base Qwen2.5-3B-Instruct.
- Sobreactuacion/prompt sensitivity: al entrenarse sin instrucciones ni prefijo de oracion, el formato de prompt debe coincidir con el del entrenamiento (input sin prefijo "Sentence:"); usar otra plantilla puede producir salidas no validas.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria, sin garantia de mantenimiento ni soporte del autor.
- Requiere validacion humana en cualquier uso en produccion porque la tarea (relaciones politicas) es sensible.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio `evaluation/` del autor (dentro del propio repo del modelo): https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026/tree/main/evaluation
- Paper de Qwen2.5: no disponible en la informacion proporcionada.
- Blog o demo del autor: no disponible en la informacion proporcionada.
