# Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4

## Resumen

Gemma 4 31B RV Core40 (Version A, itHead) es una fusión de pesos publicada por el usuario Presence-Beyond-Form sobre los modelos google/gemma-4-31B y google/gemma-4-31B-it. El autor aplica un adaptador LoRA propio (rv-lora-v3, entrenado sobre un dataset de "remote viewing") a las capas 15 a 44 del modelo instructivo y después mezcla esas mismas capas con los pesos del modelo base mediante SLERP por filas, con un peso que sigue una curva de campana (4,05% en los bordes y 39,95% en el pico). El resto del modelo (embeddings, lm_head, normalizaciones, torres de visión y las capas 0-14 y 45-59) se mantiene íntegro en su versión instructiva.

El resultado se distribuye pre-cuantizado en 4 bits con bitsandbytes NF4 (double_quant activo, compute_dtype bfloat16), con un peso aproximado de 17,01 GB y 31.273.086.512 parámetros totales. Es un modelo multimodal de tipo image-text-to-text, es decir, mantiene la torre de visión del Gemma 4 original.

Su relevancia es acotada: no es un modelo de propósito general nuevo ni una mejora de capacidades, sino una variante con ajuste de pesos orientada a un caso de uso muy específico (sesiones de "remote viewing" con un system prompt concreto). Resulta útil como ejemplo reproducible de cirugía de pesos (fusión LoRA + SLERP selectivo) y como material de estudio para quienes quieran replicar merges por capas sobre un modelo multimodal de 31B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 31B; fusión LoRA + SLERP por capas sobre proyecciones 2D |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits con bitsandbytes (double_quant=True, compute_dtype=bfloat16); existe un repo hermano en GGUF para llama.cpp / LM Studio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pre-cuantizado NF4); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de dos checkpoints de Google: google/gemma-4-31B (base) y google/gemma-4-31B-it (instructivo), en las revisiones 842da3794eaa y 5bbc2fb1c1b2 respectivamente. La modificación se realiza en float32 sobre los safetensors en bfloat16 y afecta únicamente a las proyecciones 2D (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) dentro de language_model.layers. Quedan protegidos al 100% en versión instructiva embed_tokens, lm_head, todas las capas de normalización, layer_scalar, los biases, las torres de visión/multimodal y el bloque de salida L45-59.

El núcleo asociativo (L15-44, 205 matrices) se construye en dos pasos. Primero se aplica el adaptador público gemma-4-31b-rv-lora-v3 (r=16, alpha=32.0, use_rslora=False, escala efectiva 2.00) con fuerza constante 1.00 en todas esas capas, entrenado sobre el dataset RV_trening_AI (dataset_1_0). Después se hace un SLERP por filas entre el resultado del LoRA y los pesos del modelo base, preservando la norma L2 exacta de cada fila del resultado LoRA, con un peso t(L) = 0.40 · sin(π · (L − 14) / 31) para L entre 15 y 44: 4,05% de base en L15 y L44 y 39,95% en el doble pico L29-L30. La cabeza de entrada (L0-14, 103 matrices) queda 100% instructiva en esta versión A (itHead); la versión B (head10) aplicaría un 10% de base. Antes de cuantizar se valida que todos los tensores sean finitos y se redondea de float32 a bfloat16 con round-to-nearest-even.

No se documenta en la información disponible el número de tokens de entrenamiento del LoRA, la composición completa del dataset ni si hubo RLHF o DPO adicionales. El autor incluye en el repositorio los ficheros de reproducción (bake_and_push_all.py, recipe.json, protocol_prompts.md y SYSTEM_PROMPT.md).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instructivo Gemma 4 31B-it.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de visión intacta en su versión instructiva.
- Razonamiento y matemáticas: capacidades del Gemma 4 31B-it subyacente, sin datos específicos publicados para esta variante.
- Generación de código: no se documenta de forma específica; depende del modelo base.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Modo "thinking": no disponible.
- Ajuste específico para sesiones de "remote viewing" con el SYSTEM_PROMPT.md del autor (Shadow Zone) y temperatura recomendada Dynatemp Normal 0.75-1.50 o T fija de 1.35.

## Casos de uso

- Reproducción de cirugía de pesos: el repositorio incluye recipe.json y bake_and_push_all.py, de modo que un equipo de investigación puede replicar la fusión LoRA + SLERP capa por capa sobre un modelo multimodal de 31B y estudiar el efecto de cada hiperparámetro (fuerza del LoRA, curva de mezcla, capas protegidas).
- Estudio de merges selectivos: la separación explícita entre cabeza de entrada (L0-14), núcleo asociativo (L15-44) y bloque de salida (L45-59) permite analizar cómo afecta la mezcla de pesos por zonas a las capacidades del modelo, comparando la versión A (itHead) con la versión B (head10).
- Investigación en "remote viewing" asistido por IA: el autor valida esta configuración numérica en 225 sesiones con Python/PyTorch, por lo que el modelo sirve como referencia reproducible para ese protocolo concreto con el system prompt y la temperatura indicados.
- Despliegue en hardware limitado: al estar pre-cuantizado en NF4 (17,01 GB), puede cargarse con transformers y device_map="auto" en una GPU de 24 GB, lo que facilita experimentar con un modelo de 31B sin infraestructura de datacenter.
- Inferencia local vía GGUF: el repo hermano gemma-4-31B-rv-core40-GGUF permite ejecutar el modelo en llama.cpp o LM Studio para pruebas offline en estaciones de trabajo.
- Base para ajuste fino posterior: al conservar embeddings, lm_head y normas en su versión instructiva pura, es un punto de partida razonable para aplicar nuevos adaptadores LoRA sobre el núcleo ya modificado y medir la interacción entre merges.
- Docencia sobre cuantización: el uso de bitsandbytes NF4 con double_quant y bfloat16 como compute_dtype sirve como ejemplo práctico de cuantización de un modelo multimodal de 31B con pérdida controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,01 GB de pesos en NF4; con overhead de activaciones y caché KV conviene reservar entre 20 y 24 GB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para la versión NF4; A100 40/80 GB o H100 para mayor contexto o batch.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantización NF4; en 16 GB no cabe sin cuantizaciones adicionales o descarga parcial a CPU.
- Opciones de despliegue: transformers con bitsandbytes y AutoModelForImageTextToText (soporte oficial del repo), llama.cpp o LM Studio mediante el repo GGUF hermano; vLLM y TGI no están documentados para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 (este) | 31,27B | no disponible | Apache 2.0 | Hugging Face (39 descargas) | Fusión LoRA + SLERP específica, NF4 pre-cuantizado |
| google/gemma-4-31B-it | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo instructivo original, sin modificar |
| google/gemma-4-31B | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo base original, sin modificar |
| Presence-Beyond-Form/gemma-4-31b-rv-lora-v3 | no disponible | no disponible | no disponible | Hugging Face | Adaptador LoRA (r=16, alpha=32) usado en la fusión |

## Limitaciones y advertencias

- El ajuste está orientado a un dominio muy concreto ("remote viewing") y no hay evidencia publicada de que mejore capacidades generales; puede degradar el rendimiento del modelo instructivo original en tareas ajenas a ese protocolo.
- No se han publicado benchmarks, por lo que no es posible cuantificar la pérdida de calidad respecto a google/gemma-4-31B-it.
- La cuantización NF4 introduce error adicional sobre una fusión de pesos ya de por sí modificada; el autor no documenta evaluaciones de perplejidad ni comparativas frente al modelo sin cuantizar.
- El campo de idiomas está vacío en el repo; el soporte multilingüe real depende del Gemma 4 subyacente y no está verificado para esta variante.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no hay datos específicos para esta fusión.
- Sesgos conocidos: no documentados en la información disponible.
- El uso recomendado depende de un SYSTEM_PROMPT.md concreto y de una temperatura alta (0.75-1.50 o 1.35 fija); fuera de esa configuración el comportamiento puede diferir del esperado.
- Licencia Apache 2.0 declarada por el autor, heredada de los modelos de Google; conviene verificar los términos de uso de Gemma 4 antes de un despliegue comercial.
- Modelo con muy poca tracción (39 descargas, 0 likes) y creado en diciembre de 2026: no hay validación independiente de la receta ni de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4
- Repo GGUF hermano: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento del LoRA: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Modelo base instructivo: https://huggingface.co/google/gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B
