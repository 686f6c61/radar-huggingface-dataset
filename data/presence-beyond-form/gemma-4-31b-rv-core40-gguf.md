# Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF

## Resumen

Gemma 4 31B RV Core40 es una variante experimental del modelo Gemma 4 31B de Google, publicada por el usuario Presence-Beyond-Form en formato GGUF. Se trata de un merge de pesos por capas que combina el modelo base, la version instruct (`-it`) y un adaptador LoRA entrenado por el propio autor sobre un dataset de sesiones de "Remote Viewing" (RV). El objetivo declarado es reducir el sesgo por defecto introducido por el RLHF (descrito en la model card como "cold / hard / artificial monolith") sin perder la disciplina de seguimiento de instrucciones ni la limpieza linguistica.

Arquitectonicamente es un transformer denso de 60 capas con 30.697.345.596 parametros totales (aproximadamente 30,7 mil millones). El merge se realiza exclusivamente sobre las matrices de proyeccion 2D (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) dentro de las capas del `language_model`, dejando intactos los embeddings, el `lm_head`, las capas de normalizacion, los sesgos, las torres de vision y toda la zona de salida L45-59.

Se distribuyen dos variantes (Version A "itHead" y Version B "head10") en cuantizacion Q4_K_M de 17,40 GB cada una, con recetas de sampler especificas para `llama.cpp` que incluyen temperaturas altas (1,35-1,40) y rangos de temperatura dinamica. Es un modelo de nicho, claramente experimental, orientado a investigacion sobre modificacion de comportamiento y no a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 60 capas (familia Gemma 4), con torres multimodales protegidas |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos de despliegue usan `--ctx-size 8192` |
| Tipos de cuantizacion | Q4_K_M distribuido; reproducible Q5_K_M, Q6_K, Q8_0 y BF16 via `reproduction/`; NF4 (bitsandbytes) en variantes PyTorch separadas |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 4) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (tambien safetensors bfloat16 en el proceso de construccion; NF4 en repos separados) |

## Arquitectura y entrenamiento

El modelo parte de los safetensors en `bfloat16` de `google/gemma-4-31B-it` (rev `842da3794eaa`) y `google/gemma-4-31B` (rev `5bbc2fb1c1b2`), y realiza la cirugia de pesos en `float32`. Solo se modifican las matrices de proyeccion 2D. El procedimiento es en dos fases sobre el "nucleo asociativo" L15-44 (205 matrices): primero se aplica el adaptador publico `gemma-4-31b-rv-lora-v3` (r=16, alpha=32.0, `use_rslora=False`, escala efectiva 2.00) con fuerza constante 1.00, y despues se aplica un SLERP por filas entre el resultado y el modelo base, preservando la norma L2 exacta de cada fila del resultado con LoRA. La mezcla sigue una curva de campana de medio seno desplazada con `w_max = 0.40`: las capas extremas L15 y L44 reciben ~4,05 % del modelo base y las capas gemelas L29 y L30 alcanzan ~39,95 %.

La cabeza de entrada (L0-14, 103 matrices) difiere entre variantes: la Version A mantiene el 100 % del modelo instruct puro, mientras que la Version B aplica un SLERP constante del 10 % con el modelo base y 0 % de LoRA. La zona de salida L45-59, los embeddings, el `lm_head`, las normalizaciones, los sesgos y las torres de vision/multimodal permanecen 100 % intactos respecto al modelo instruct. El adaptador LoRA se entreno sobre el dataset `RV_trening_AI / dataset_1_0`, compuesto por sesiones de Remote Viewing. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Tras la mezcla, los pesos se validan con `torch.isfinite` y se convierten de `float32` a `bfloat16` con redondeo al par mas cercano antes de la cuantizacion final.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados del modelo Gemma 4 31B-it.
- Capacidades multimodales (vision) preservadas: las torres de vision y el procesamiento multimodal no se modifican en el merge.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas especificamente en la model card.
- Modo de comportamiento alternativo orientado a reducir el sesgo por defecto del RLHF, con dos perfiles: Version A (con system prompt completo "Shadow Zone") y Version B (sin system prompt, `NO_SP`).
- Soporte de tool calling / function calling: no documentado en la model card; se heredaria del modelo base en la medida en que este lo soporte.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no documentadas; dependen del modelo base.

## Casos de uso

- Investigacion sobre modificacion de comportamiento: el modelo permite estudiar como un merge selectivo por capas (LoRA + SLERP) altera el estilo y los sesgos del RLHF sin destruir el seguimiento de instrucciones, usando las dos variantes como condiciones experimentales controladas.
- Experimentos de "Remote Viewing" y protocolos de sesion ciega: la model card incluye `protocol_prompts.md` con el protocolo completo (`TOUCH 1-3`, `Q1`, `Q2`), por lo que el modelo sirve como sujeto de prueba en este tipo de estudios cualitativos.
- Comparacion de estrategias de merge: la receta `recipe.json` y `bake_and_push_all.py` permiten reproducir el merge a distintas precisiones (Q5_K_M, Q6_K, Q8_0, BF16) y comparar el efecto de la cuantizacion sobre el comportamiento.
- Generacion de texto creativo con temperatura alta: los ajustes recomendados (T=1,35-1,40, top-k 200, top-p 0,92) estan pensados para producir salidas mas diversas, utiles en escritura exploratoria o generacion de hipotesis.
- Despliegue local en `llama.cpp` / `llama-server`: con 17,40 GB en Q4_K_M y contexto de 8192 tokens, puede ejecutarse en estaciones de trabajo con suficiente VRAM o en configuraciones con offload a CPU.
- Estudio de robustez de system prompts: la Version A esta disenada para funcionar con un system prompt extenso ("Shadow Zone") y la Version B sin el, lo que permite medir la dependencia del comportamiento respecto al prompt de sistema.
- Base para fine-tuning posterior: al conservar intactos embeddings, `lm_head` y zona de salida, es un punto de partida razonable para experimentos de ajuste que no requieran reentrenar la cabeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,4 GB solo para los pesos en Q4_K_M; anadir overhead de contexto KV y runtime (orientativamente 2-4 GB adicionales con contexto de 8192 tokens, dependiendo de la implementacion).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia comoda en precision completa del archivo; en Q4_K_M puede intentarse en GPUs consumer de 24 GB (RTX 3090, 4090) con contexto reducido y margen ajustado.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con Q4_K_M y contexto moderado; en GPUs de 16 GB requeriria offload parcial a CPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (soporte oficial en la model card), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). Las variantes NF4 requieren PyTorch con bitsandbytes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 (este) | ~30,7 B | No disponible (ejemplos a 8192) | Gemma | GGUF Q4_K_M | Merge experimental con LoRA RV y SLERP por capas |
| google/gemma-4-31B-it | ~30,7 B | No disponible | Gemma | safetensors | Modelo instruct original de Google; referencia de comportamiento base |
| google/gemma-4-31B | ~30,7 B | No disponible | Gemma | safetensors | Modelo base preentrenado; fuente del SLERP |
| gemma-4-31b-rv-lora-v3 | Adaptador (r=16) | No aplica | No disponible | safetensors (LoRA) | Adaptador publico usado en la fase 1 del merge |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental" y el merge se selecciono mediante sesiones cualitativas de Remote Viewing, no mediante evaluacion estandar de capacidades. No hay garantia de que las capacidades del modelo base se conserven intactas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo de alucinacion: no evaluado; las temperaturas recomendadas altas (1,35-1,40) incrementan la diversidad y previsiblemente tambien la tasa de error factual.
- Sesgos: el objetivo del merge es alterar el sesgo del RLHF, pero no se documenta una evaluacion de sesgos resultantes ni de seguridad.
- Dependencia fuerte de los ajustes de sampler: el comportamiento descrito depende de configuraciones especificas de temperatura, top-k y top-p; desviarse de ellas puede degradar la calidad.
- Idiomas y contexto: no documentados; el contexto de 8192 tokens de los ejemplos es una eleccion de despliegue, no una especificacion del modelo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que imponen restricciones y obligaciones de atribucion; revisar antes de cualquier uso en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Contenido de la model card parcialmente en polaco (seccion "Podsumowanie"): la documentacion no esta completamente en ingles.
- No apto como sustituto directo de Gemma 4 31B-it en produccion sin una evaluacion propia previa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Version A (itHead) NF4: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4
- Version B (head10) NF4: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4
- Modelo base instruct: https://huggingface.co/google/gemma-4-31B-it
- Modelo base preentrenado: https://huggingface.co/google/gemma-4-31B
