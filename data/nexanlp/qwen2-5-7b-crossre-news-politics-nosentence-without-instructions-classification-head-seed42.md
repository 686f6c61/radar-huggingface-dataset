# NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42

## Resumen

NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42 es un fine-tuning completo del modelo Qwen/Qwen2.5-7B-Instruct sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics, orientado a tareas de extraccion de relaciones en el dominio de noticias y politica (CrossRE). El modelo conserva los 7.070.637.056 parametros del base y se publica en formato safetensors con un repo de 14,2 GB, lo que corresponde a pesos en precision completa o mixta sin cuantizar.

El autor, NexaNLP, documenta un entrenamiento de fine-tuning completo con semilla 42 y un ajuste descrito como "without_instruction_cls", sobre una variante del dataset sin prefijo "Sentence:" ni instrucciones. El modelo card indica que las diez condiciones de evaluacion estan guardadas en la carpeta `evaluation/` del repositorio, aunque no se publican cifras en la informacion disponible.

Es relevante como ejemplo reproducible de fine-tuning de un LLM de 7B para extraccion de relaciones en noticias y politica, con el objetivo de servir como cabecera de clasificacion sobre el backbone instruct de Qwen2.5 y como base para comparativas controladas por semilla. La model card remite a la licencia del modelo base, ya que la licencia propia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.070.637.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-7B-Instruct, no declarada en esta ficha) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion posterior del base |
| Idiomas soportados | no disponibles (heredados del base Qwen2.5-7B-Instruct) |
| Licencia | no disponible; la model card remite a la licencia aplicable del modelo base |
| Formato de pesos | safetensors |
| Tamano del repo | 14,2 GB |
| Semilla de entrenamiento | 42 |
| Dataset de entrenamiento | fahmidiqbal/crossre_without_instructions_news-politics |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.070.637.056 parametros con atencion causal estandar y el post-entrenamiento instruct del base. Sobre el se ha realizado un fine-tuning completo ("Full fine-tuning") ajustado a una tarea de clasificacion/extraccion de relaciones, con una cabeza de clasificacion configurada bajo el ajuste "without_instruction_cls" segun la model card.

El dataset empleado es fahmidiqbal/crossre_without_instructions_news-politics, una variante del benchmark CrossRE centrada en noticias y politica y sin instrucciones explicitas en la entrada. La model card indica que el entrenamiento se ha ejecutado con semilla 42 y que las diez condiciones de evaluacion del CrossRE estan guardadas en el directorio `evaluation/` del repo. No se documentan hiperparametros (learning rate, epocas, batch size), presupuesto de tokens, composicion del dataset ni tecnicas de RLHF/DPO adicionales en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento heredados del backbone Qwen2.5-7B-Instruct.
- Clasificacion y extraccion de relaciones en el dominio de noticias y politica segun el dataset de entrenamiento.
- Capacidad de funcionar como cabecera de clasificacion (classification head) sobre el backbone instruct.
- Soporte de tool calling / function calling heredado del base, no verificado tras el fine-tuning.
- Soporte de agentes y razonamiento multi-paso heredado del base, no verificado tras el fine-tuning.
- Capacidades multilingues: no disponibles en la ficha del modelo; el base Qwen2.5-7B-Instruct soporta multiples idiomas, pero el fine-tuning se realizo sobre un dataset en ingles segun el nombre del dataset.
- Capacidad especial: no se documenta modo thinking, vision ni audio en esta ficha.

## Casos de uso

- Extraccion de relaciones en noticias politicas: el modelo se ha ajustado especificamente sobre un subconjunto CrossRE de noticias y politica, lo que permite extraer pares entidad-relacion-entidad en articulos con un formato de entrada consistente con el dataset de entrenamiento.
- Evaluacion controlada de fine-tuning: con la semilla 42 fijada y las diez condiciones de evaluacion en `evaluation/`, el modelo sirve como referencia reproducible para comparar variantes de entrenamiento (con y sin instrucciones, con y sin prefijo de oracion).
- Construccion de grafos de conocimiento: las extracciones de relaciones pueden alimentar pipelines de construccion de grafos sobre corpus noticiosos y documentos politicos.
- Investigacion academica en Information Extraction: util como baseline fine-tuned de 7B frente a modelos zero-shot o prompt-only para tareas CrossRE.
- Clasificacion de documentos con backbone instruct: al conservar el backbone Qwen2.5-7B-Instruct, puede reutilizarse para tareas de clasificacion de texto en un dominio adyacente tras evaluar la degradacion respecto al base.
- Backend de anotacion asistida para redaccion: uso con anotadores humanos que revisan relaciones sugeridas por el modelo en articulos de noticias politicas.
- Laboratorio de fine-tuning de clasificacion: los scripts y la configuracion de entrenamiento (no publicados en la ficha) pueden servir de plantilla para reproducir el setup sobre otros subconjuntos de CrossRE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen diez condiciones de evaluacion guardadas en `evaluation/`, pero las cifras no se han reproducido en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 14,1 GB solo de pesos (7,07B x 2 bytes) mas overhead de activaciones y cache KV; en la practica, 18-24 GB para inferencia segura.
- VRAM estimada en int8: aproximadamente 7-8 GB de pesos.
- VRAM estimada en int4 (por ejemplo GGUF Q4_K_M): aproximadamente 4-5 GB de pesos.
- GPU recomendadas en FP16/BF16: A100 40 GB, H100 80 GB, L40S 48 GB, RTX 4090 24 GB (esta ultima con margen limitado para contexto largo).
- GPUs consumer: cabe en RTX 3090/4090 (24 GB) en BF16 con contexto moderado; en RTX 3080/4080 (10-16 GB) requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (convirtiendo a GGUF), Hugging Face Transformers con`device_map="auto"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42 | 7,07B | no disponible | no disponible (remite al base) | Hugging Face | Fine-tuning CrossRE noticias-politica, seed 42 |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,07B | no disponible | no disponible en esta ficha | Hugging Face | Base comun para fine-tuning y comparativa |
| Otros checkpoints CrossRE de 7B | no disponible | no disponible | no disponible | no disponible | No identificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: heredados del base Qwen2.5-7B-Instruct y del dominio noticias-politica del dataset; pueden aparecer sesgos politicos en las relaciones extraidas.
- Riesgo de alucinacion: el backbone Qwen2.5-7B-Instruct genera texto libre; tras el fine-tuning para clasificacion, el modelo debe usarse integramente en formato de entrada del dataset, y el comportamiento fuera de dominio no esta verificado.
- Limitaciones de contexto e idioma: la model card no declara longitud de contexto ni cobertura linguistica; el dataset de entrenamiento es en ingles.
- Restricciones de licencia: la licencia no esta declarada; la model card remite a la licencia del modelo base, lo que obliga a revisar los terminos de Qwen2.5-7B-Instruct antes de uso comercial.
- Caveats de produccion: el repo tiene 14,2 GB (pesos en precision de entrenamiento, no cuantizados); no se publican metricas de evaluacion pese a existir `evaluation/`; el pipeline no esta declarado en el Hub; el numero de descargas y likes es 0, lo que sugiere ausencia de validacion comunitaria.
- El ajuste "without_instruction_cls" puede degradar el comportamiento instruct fuera de la tarea para la que se ha afinado.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Carta modelo (referencia): https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42/raw/main/README.md
- Carpeta de evaluacion: https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42/tree/main/evaluation
