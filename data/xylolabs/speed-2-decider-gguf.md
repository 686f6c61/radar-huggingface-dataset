# Xylolabs/Speed-2-Decider-GGUF

## Resumen

Speed-2-Decider es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por sKT-Ai-Labs para una tarea muy concreta: tomar decisiones tipadas. Dado un estado (por ejemplo, un mensaje de cliente o una situacion) y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa. La arquitectura se presenta como una variante causal tipo Mixtral, con pesos publicados en formato original `Speed2CausalLM` y convertidos sin perdida a `MixtralForCausalLM` (PCC = 1.000000, KL = 1.25e-08 en FP32).

La ficha que nos ocupa, `Xylolabs/Speed-2-Decider-GGUF`, es la version cuantizada en GGUF para `llama.cpp` del modelo base `sKT-Ai-Labs/Speed-2-Decider`. Xylolabs publica 14 variantes de cuantizacion que van desde IQ2_XXS (0,251 GB) hasta Q8_0 (0,804 GB), con metricas de divergencia KL y acuerdo top-1 frente al modelo original, lo que permite elegir el compromiso entre tamano y fidelidad. Es relevante porque ofrece una via de despliegue local y ligera para un modelo especializado en clasificacion de decisiones, con licencia Apache 2.0 y compatibilidad con endpoints.

El modelo base tiene 746.280.448 parametros totales segun los metadatos del Hub. No se dispone de informacion sobre parametros activos, longitud de contexto, idiomas soportados ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) causal, convertida a `MixtralForCausalLM` |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa safetensors con `trust_remote_code` |

## Arquitectura y entrenamiento

Speed-2-Decider es un modelo MoE de 746 millones de parametros entrenado desde cero para decisiones tipadas. La model card indica que la arquitectura original se expone como `Speed2CausalLM` y que Xylolabs la convirtio de forma lossless a `MixtralForCausalLM`, con una correlacion de Pearson de 1.000000 y una divergencia KL de 1.25e-08 en FP32 entre ambos. Esto sugiere que la estructura interna es compatible con la familia Mixtral (bloques transformer con capas MoE), aunque no se detallan el numero de expertos, el numero de capas ni la dimension del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card describe el uso esperado como seleccion de la mejor opcion entre un conjunto de alternativas etiquetadas, con probabilidades calibradas obtenidas mediante log-softmax sobre las secuencias de cada opcion. Las cuantizaciones GGUF se generaron con `imatrix` (segun los tags del repo), lo que indica cuantizacion con matriz de importancia para preservar la calidad en bits bajos.

## Capacidades

- Generacion de texto condicionada a un prompt con formato `### User:` / `### Assistant:`.
- Toma de decisiones tipadas: selecciona una opcion entre varias etiquetadas y devuelve probabilidades normalizadas sobre cada alternativa.
- Calculo de probabilidades calibradas mediante scoring de log-verosimilitud de las secuencias de opciones (funcion `decide` documentada en la model card).
- Conversacion basica en formato chat (tag `conversational`).
- Compatibilidad con `llama.cpp` y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente y un conjunto de equipos o categorias, el modelo devuelve la opcion mas probable con su probabilidad calibrada, lo que permite umbralizar y escalar automaticamente los casos de baja confianza.
- Clasificacion de decisiones de negocio: con un estado (por ejemplo, una solicitud de reembolso) y opciones `true`/`false`, el modelo emite una decision binaria con probabilidad asociada, util para flujos de aprobacion automatica.
- Moderacion de contenido con etiquetas tipadas: se presentan opciones como `allow`, `review`, `block` y el modelo selecciona la accion con su distribucion de probabilidad, facilitando la auditoria.
- Sistemas de recomendacion de siguiente accion en agentes: el modelo actua como "decider" ligero que elige entre acciones discretas (responder, escalar, pedir informacion) en funcion del estado actual de la conversacion.
- Clasificacion de intenciones en asistentes conversacionales: con un conjunto cerrado de intenciones etiquetadas, el modelo asigna la mas probable y devuelve probabilidades para desambiguar.
- Despliegue en entornos con memoria limitada: las variantes IQ2/IQ3 (0,25-0,42 GB) permiten ejecutar el modelo en dispositivos con poca RAM o VRAM, manteniendo un acuerdo de decision del 70-84 % frente al modelo original segun la tabla de la model card.
- Evaluacion de politicas y simulacion de decisiones: al devolver probabilidades calibradas, el modelo puede usarse para comparar el impacto de distintas politicas de decision sobre un mismo estado.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de las cuantizaciones frente al modelo base (divergencia KL media, acuerdo top-1 medio y acuerdo de decision en 64 prompts), no benchmarks estandar de tareas como MMLU o HumanEval.

| Cuantizacion | Pesos (GB) | KL media | Top-1 medio | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| IQ2_XXS | 0,251 | 0,250226 | 57,89 % | 46/64 (71,9 %) |
| IQ2_XS | 0,270 | 0,227064 | 59,39 % | 45/64 (70,3 %) |
| IQ2_S | 0,289 | 0,217285 | 60,16 % | 47/64 (73,4 %) |
| IQ2_M | 0,307 | 0,130067 | 67,63 % | 45/64 (70,3 %) |
| Q2_K | 0,310 | 0,124556 | 68,53 % | 47/64 (73,4 %) |
| IQ3_XXS | 0,343 | 0,110560 | 69,74 % | 49/64 (76,6 %) |
| IQ3_S | 0,371 | 0,103751 | 70,68 % | 54/64 (84,4 %) |
| Q3_K_M | 0,416 | 0,056122 | 78,60 % | 59/64 (92,2 %) |
| IQ4_XS | 0,451 | 0,051668 | 79,74 % | 58/64 (90,6 %) |
| Q4_K_S | 0,469 | 0,050604 | 79,70 % | 56/64 (87,5 %) |
| Q4_K_M | 0,527 | 0,021890 | 88,32 % | 56/64 (87,5 %) |
| Q5_K_M | 0,604 | 0,018250 | 89,52 % | 61/64 (95,3 %) |
| Q6_K | 0,658 | 0,017269 | 89,61 % | 62/64 (96,9 %) |
| Q8_0 | 0,804 | 0,016495 | 89,65 % | 61/64 (95,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,25 GB (IQ2_XXS) y 0,80 GB (Q8_0) solo para pesos; hay que anadir el overhead de contexto y del runtime de `llama.cpp`.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090), en GPUs integradas y en CPU; las variantes IQ2/IQ3 estan pensadas para entornos con memoria muy limitada.
- Opciones de despliegue: `llama.cpp` (libreria declarada), `llama-cli` con `-hf`, y endpoints compatibles con la API de Hugging Face. No se documentan despliegues con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.
- Formatos alternativos publicados por Xylolabs: MLX 8-bit, MLX 6-bit, MLX 4-bit, MLX 3-bit y NVFP4.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo estructural, el modelo se situa en la categoria de modelos MoE ligeros (sub-1000 millones de parametros totales) especializados en clasificacion de decisiones, una categoria con pocos modelos publicos comparables directamente.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speed-2-Decider (base) | 746.280.448 | no disponible | Apache 2.0 | Hugging Face (`sKT-Ai-Labs/Speed-2-Decider`) |
| Speed-2-Decider-GGUF | 746.280.448 | no disponible | Apache 2.0 | Hugging Face (`Xylolabs/Speed-2-Decider-GGUF`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en decisiones tipadas: no esta pensado como asistente generalista ni para generacion abierta de texto largo.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- Riesgo de alucinacion en generacion abierta: no hay datos publicados sobre este aspecto; el uso previsto es la seleccion entre opciones cerradas, donde el riesgo es menor.
- Longitud de contexto e idiomas soportados no disponibles; no se recomienda asumir capacidades multilingues.
- Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la model card) estan destinadas a entornos con memoria limitada y presentan una fidelidad reducida frente al modelo base (KL media de 0,10 a 0,25 y acuerdo top-1 del 57-70 %).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base `sKT-Ai-Labs/Speed-2-Decider` por si anaden restricciones.
- El modelo base requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo remoto; la version GGUF evita esta dependencia al ejecutarse en `llama.cpp`.
- No se documentan garantias de calibracion fuera del conjunto de evaluacion usado por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
