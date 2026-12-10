# Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4

## Resumen

Gemma 4 31B RV Core40 head10 BNB NF4 es una variante experimental del modelo multimodal Gemma 4 31B de Google, publicada por el usuario independiente Presence-Beyond-Form. Se trata de un merge quirurgico de pesos que combina el modelo base (google/gemma-4-31B), su version instruida (google/gemma-4-31B-it) y un adaptador LoRA propio entrenado sobre un dataset de "remote viewing" (vision remota), un dominio pseudocientifico. El resultado se distribuye pre-cuantizado en 4 bits con bitsandbytes NF4.

El modelo conserva la arquitectura multimodal image-text-to-text del Gemma 4 original, con 31.273.086.512 parametros totales (31,27 mil millones) y un repositorio de 18,3 GB gracias a la cuantizacion NF4. La intervencion se limita a las matrices de proyeccion 2D de las capas 15 a 44 del language model, aplicando primero el LoRA y luego una interpolacion SLERP fila a fila contra el modelo base, con una curva de campana de seno desplazada que alcanza su maximo (40%) en las capas 29 y 30.

Su relevancia es acotada: no es un modelo de proposito general ni una release oficial de Google, sino un artefacto de investigacion de un autor individual orientado a un caso de uso muy especifico. Resulta util como ejemplo de tecnicas de merge de pesos (SLERP por filas con preservacion de norma L2), de cuantizacion NF4 con doble cuantizacion y de publicacion de recetas reproducibles, pero no debe confundirse con un Gemma 4 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; merge SLERP por filas sobre proyecciones 2D de capas 15-44 |
| Parametros totales | 31.273.086.512 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bitsandbytes NF4 4-bit con double_quant=True y compute_dtype=bfloat16; existe repo hermano GGUF para llama.cpp / LM Studio |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (pre-cuantizado NF4); GGUF en repo sibling |
| Tamano del repo | 18,3 GB |
| Modelo base | google/gemma-4-31B-it (rev 842da3794eaa), google/gemma-4-31B (rev 5bbc2fb1c1b2), LoRA Presence-Beyond-Form/gemma-4-31b-rv-lora-v3 |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo parte de los pesos en bfloat16 de Gemma 4 31B y Gemma 4 31B-it, que se procesan en float32. Solo se modifican las matrices de proyeccion 2D (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) dentro de language_model.layers. Quedan intactos al 100% en su version IT: embed_tokens, lm_head, todas las capas de normalizacion, layer_scalar, los sesgos, las torres de vision/multimodal y toda la zona de salida L45-59.

El nucleo asociativo (capas L15-44, 205 matrices) se construye en dos pasos. Primero se aplica el adaptador LoRA v3 (r=16, alpha=32.0, use_rslora=False, escala efectiva 2.00) con fuerza constante 1.00 sobre todas las capas del rango, segun la formula W_A = W_IT + (B·A)·(alpha/r). El adaptador se entreno sobre el dataset Presence-Beyond-Form/RV_trening_AI (dataset_1_0). Despues se realiza un SLERP fila a fila entre W_A y W_Base preservando exactamente la norma L2 de fila de W_A, ponderado por una campana de seno desplazada con w_max = 0.40: t(L) = 0.40 · sin(pi · (L-14)/31) para L entre 15 y 44. Las capas extremas L15 y L44 quedan en t ≈ 0.0405 (4,05%) y el pico gemelo en L29 y L30 en t ≈ 0.3995 (39,95%).

La cabeza de entrada (capas L0-14, 103 matrices) define la variante. La Version A (itHead) mantiene el 100% IT puro (t = 0.00) y se recomienda con system prompt completo. La Version B (head10), que es la publicada en este repo, aplica un SLERP constante del 10% hacia el modelo base (t = 0.10, sin LoRA) y se orienta a sesiones sin system prompt. Antes de cuantizar se valida que todos los tensores sean finitos (torch.isfinite) y se convierte de float32 a bfloat16 con redondeo al par mas cercano.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Gemma 4 31B-it.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): acepta entradas visuales junto a prompts de texto.
- Razonamiento y respuesta instruida en el estilo del modelo IT de Google, con la zona de salida L45-59 intacta.
- Ajuste fino orientado a "remote viewing": el LoRA v3 introduce un sesgo estilistico y de contenido hacia ese dominio concreto en las capas intermedias.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio especial: no disponible en la informacion proporcionada mas alla del pipeline multimodal declarado.
- Inferencia con aceleracion MTP opcional (1,5x) segun la model card.

## Casos de uso

- Investigacion sobre tecnicas de merge de pesos: el repositorio incluye reproduction/bake_and_push_all.py y recipe.json, lo que permite reproducir paso a paso el SLERP por filas con preservacion de norma L2 y estudiar su efecto en las capas 15-44.
- Estudio de cuantizacion NF4 en modelos de 31B: el build pre-cuantizado (double_quant=True, compute_dtype=bfloat16, 17,01 GB) sirve para medir degradacion de calidad frente al modelo en bfloat16 en tareas controladas.
- Experimentos de "remote viewing" y dominios afines: el LoRA v3 y el dataset RV_trening_AI permiten replicar las 225 sesiones de investigacion descritas por el autor y comparar la Version A (itHead) con la Version B (head10).
- Despliegue ligero en una sola GPU: con 18,3 GB de pesos cuantizados cabe en GPUs de 24 GB como la RTX 4090, lo que facilita prototipado de asistentes multimodales sin infraestructura de datacenter.
- Evaluacion de system prompts: la distincion entre la variante NO_SP (sin system prompt, temperatura fija T=1.40 o Dynatemp Normal) y la variante con SYSTEM_PROMPT.md permite estudiar como afecta el condicionamiento inicial al comportamiento del modelo.
- Base para fine-tuning posterior: al mantener intactos embed_tokens, lm_head y las capas de salida, se puede reutilizar como punto de partida para adaptadores LoRA adicionales sobre el mismo esqueleto Gemma 4.
- Inferencia local con llama.cpp o LM Studio usando el repo hermano GGUF, util para pruebas en estaciones de trabajo sin stack de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo menciona la validacion de que los tensores resultantes son finitos y la existencia de un speedup MTP de 1,5x sin cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17-18 GB para los pesos NF4 (17,01 GB indicados en la model card), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para margen comodo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el build NF4. Para el modelo en bfloat16 completo harian falta del orden de 62 GB o mas, lo que exige A100 80 GB o multi-GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB no cabe el build NF4 completo.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y device_map="auto"; llama.cpp o LM Studio mediante el repo GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona un speedup opcional de 1,5x con MTP sin dar cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 head10 BNB NF4 (este) | 31,27 B | no disponible | NF4 4-bit, GGUF | gemma | Hugging Face, autor individual |
| google/gemma-4-31B-it (base oficial) | 31 B aprox. | no disponible | bfloat16 (original) | gemma | Hugging Face, Google |
| google/gemma-4-31B (base oficial) | 31 B aprox. | no disponible | bfloat16 (original) | gemma | Hugging Face, Google |
| Presence-Beyond-Form/gemma-4-31b-rv-lora-v3 | adaptador LoRA sobre Gemma 4 31B | no disponible | adaptador (r=16) | gemma | Hugging Face, autor individual |

La comparacion relevante es contra los originales de Google: este modelo anade el merge SLERP y el LoRA de dominio, pero pierde la precision bfloat16 al estar pre-cuantizado en NF4 y no aporta mejoras demostradas en benchmarks generales. Frente al adaptador LoRA suelto, ofrece una solucion empaquetada y lista para inferencia, a cambio de menor flexibilidad para recombinar con otros adaptadores.

## Limitaciones y advertencias

- No es un modelo oficial de Google: es un merge de un autor independiente con 0 descargas y 0 likes en el momento de la ficha, sin validacion externa.
- El ajuste LoRA esta entrenado sobre un dataset de "remote viewing", dominio pseudocientifico; el sesgo introducido en las capas 15-44 puede degradar el comportamiento generalista del Gemma 4 original.
- La cuantizacion NF4 introduce perdida de precision adicional sobre un merge que ya modifica pesos en float32; no hay evaluacion publicada del impacto en calidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero el dominio de entrenamiento y la temperatura recomendada (T=1.40) favorecen respuestas creativas y potencialmente inexactas.
- Idiomas soportados no declarados; se desconoce si conserva el multilingue del Gemma 4 original.
- Longitud de contexto no disponible; no se puede garantizar el contexto nativo de Gemma 4 sin verificacion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue en produccion.
- La recomendacion de temperatura fija T=1.40 o Dynatemp Normal y la variante NO_SP son heuristicas del autor, no parametros validados de forma independiente.
- El modelo depende de bitsandbytes y de una version concreta de transformers para cargar correctamente; la compatibilidad con vLLM, TGI u otros servidores no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4
- Repo GGUF hermano: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Modelo base oficial: https://huggingface.co/google/gemma-4-31B-it
- Modelo base (pretrained): https://huggingface.co/google/gemma-4-31B
