# Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4

## Resumen

Gemma 4 31B RV Core40 Version A (itHead) BNB-NF4 es una variante experimental del modelo multimodal Gemma 4 31B de Google, publicada por el usuario independiente Presence-Beyond-Form. Se trata de un merge quirúrgico de pesos que combina el modelo base `google/gemma-4-31B`, su version instruida `google/gemma-4-31B-it` y un adaptador LoRA propio (`gemma-4-31b-rv-lora-v3`) entrenado sobre un dataset de sesiones de "remote viewing" (vision remota). El resultado se distribuye pre-cuantizado en 4 bits con `bitsandbytes NF4` y `double_quant=True`, en un repositorio de 18,3 GB.

El modelo conserva intactas las capas de embedding, `lm_head`, normalizaciones, torres de vision y las capas de salida L45-59 del modelo instruido original, mientras que en el "nucleo asociativo" (capas L15-44, 205 matrices de proyeccion) aplica primero el LoRA y despues una interpolacion SLERP fila a fila con los pesos del modelo base, ponderada por una campana de seno truncada con maximo del 40% en las capas L29-L30. Las capas de entrada L0-14 permanecen 100% puras del modelo instruido en esta version A.

Es relevante como ejemplo de tecnica de merging fino (weight surgery a nivel de capa con preservacion de norma L2) aplicada a un modelo multimodal de 31.273.086.512 parametros, aunque su proposito es de investigacion niche (remote viewing) y no compite en benchmarks generales. No se han publicado resultados de evaluacion estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; merge por capas con SLERP y LoRA |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit bitsandbytes NF4 con double_quant=True y compute_dtype=bfloat16 (17,01 GB); existe repo hermano GGUF para llama.cpp / LM Studio |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (pre-cuantizado NF4); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de dos checkpoints oficiales de Google: `google/gemma-4-31B-it` (rev `842da3794eaa`) y `google/gemma-4-31B` (rev `5bbc2fb1c1b2`). Toda la cirugia de pesos se realiza en `float32` sobre los safetensors en `bfloat16`, y afecta unicamente a matrices de proyeccion 2D (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) dentro de `language_model.layers`. Quedan protegidos al 100% en su version instruida: `embed_tokens`, `lm_head`, todas las capas `*norm*`, `layer_scalar`, sesgos, torres de vision/multimodal y la zona de salida L45-59.

El procedimiento en el nucleo asociativo (L15-44) aplica primero el adaptador LoRA v3 (r=16, alpha=32.0, `use_rslora=False`, escala efectiva 2.00) con fuerza constante 1.00, y despues interpola fila a fila (SLERP) con los pesos del modelo base preservando la norma L2 exacta de la fila post-LoRA. El peso de interpolacion sigue `t(L) = 0.40 * sin(pi * (L-14)/31)` para L en {15,...,44}, lo que da ~4,05% en los bordes (L15 y L44) y ~39,95% en el pico doble (L29 y L30). Las capas de entrada L0-14 en esta version A son 100% puras del modelo instruido (t=0,00). El redondeo final se valida con `torch.isfinite` y se castea de `float32` a `bfloat16` antes de la cuantizacion NF4. El LoRA se entreno sobre el dataset `Presence-Beyond-Form/RV_trening_AI` (dataset_1_0), compuesto por sesiones de remote viewing; no se especifican tokens totales ni composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno heredada de Gemma 4 31B-it.
- Procesamiento de imagen y texto (`image-text-to-text`), con torres de vision intactas.
- Razonamiento y codigo heredados del modelo instruido original (no evaluados en esta variante).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingue: no disponible (los idiomas no se declaran en la model card).
- Orientacion especifica a "remote viewing" o "vision remota" mediante el LoRA v3 y el `SYSTEM_PROMPT.md` (Shadow Zone) recomendado por el autor.
- Recomendacion de muestreo: `Dynatemp Normal` (0,75-1,50) o temperatura fija T=1,35.

## Casos de uso

- Investigacion sobre merging de pesos: el modelo sirve como caso reproducible de cirugia por capas con SLERP, LoRA y preservacion de norma L2, util para estudiar como afecta la interpolacion selectiva a distintas bandas del transformer.
- Experimentacion en "remote viewing" asistido: el autor lo disena para sesiones con su `SYSTEM_PROMPT.md` (Shadow Zone) y temperatura alta, de modo que investigadores del area puedan replicar sus 225 sesiones de estudio.
- Despliegue en hardware limitado: al estar pre-cuantizado en NF4 (17,01 GB), permite cargar un modelo de 31B en GPUs de 24 GB con `device_map="auto"`, algo inviable en bf16.
- Base para comparativas de cuantizacion: sirve para medir la degradacion de NF4 frente a GGUF (repo hermano) sobre el mismo checkpoint merged.
- Analisis multimodal controlado: al mantener intactas las torres de vision, permite estudiar si el merge afecta a tareas image-text-to-text frente al Gemma 4 original.
- Prototipado conversacional con contexto largo: util como banco de pruebas de prompts de sistema largos y muestreo con Dynatemp en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~17-18 GB para los pesos NF4; con overhead de activaciones y cache KV en bfloat16, se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el checkpoint NF4; RTX A6000 (48 GB) si se quiere margen para contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con `device_map="auto"`; en GPUs de 16 GB probablemente no sin offload a CPU.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (snippet oficial del autor), `bitsandbytes` para NF4; el repo hermano GGUF permite `llama.cpp` y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 itHead BNB-NF4 (este) | 31,27 B | no disponible | NF4 4-bit / GGUF | gemma | Hugging Face (0 descargas) |
| google/gemma-4-31B-it | 31,27 B (aprox.) | no disponible | bf16 original | gemma | Hugging Face oficial |
| google/gemma-4-31B | 31,27 B (aprox.) | no disponible | bf16 original | gemma | Hugging Face oficial |
| Presence-Beyond-Form/gemma-4-31b-rv-lora-v3 | adaptador LoRA (r=16) | no disponible | adaptador | gemma | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion niche: el ajuste LoRA se entreno sobre sesiones de remote viewing, lo que puede degradar el comportamiento generalista del Gemma 4 original en tareas ajenas a ese dominio.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K, etc.), por lo que no hay evidencia de su rendimiento frente al modelo base.
- La cuantizacion NF4 introduce perdida adicional de precision sobre un merge ya de por si experimental; el autor no reporta comparativas de calidad NF4 vs bf16.
- Riesgo de alucinacion: no cuantificado; en dominios especulativos como el remote viewing el riesgo es estructuralmente alto.
- Idiomas soportados no declarados; se desconoce el comportamiento multilingue tras el merge.
- Longitud de contexto no declarada en la model card.
- Licencia Gemma: uso comercial sujeto a los Gemma Terms of Use de Google; conviene revisar las restricciones de redistribucion y atribucion antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.
- El autor recomienda un `SYSTEM_PROMPT.md` concreto y muestreo de alta temperatura; usar otros ajustes puede dar resultados fuera de la distribucion prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4
- Repo GGUF hermano: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Modelo base instruido: https://huggingface.co/google/gemma-4-31B-it
- Modelo base preentrenado: https://huggingface.co/google/gemma-4-31B
