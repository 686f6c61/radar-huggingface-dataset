# RedHatAI/gemma-2-9b-it-quantized.w4a16

## Resumen

RedHatAI/gemma-2-9b-it-quantized.w4a16 es una version cuantizada a INT4 del modelo google/gemma-2-9b-it, desarrollada por Neural Magic (ahora parte de Red Hat) mediante la libreria llm-compressor. El objetivo es reducir el peso en disco y los requisitos de VRAM en aproximadamente un 75% manteniendo la calidad del modelo original, lo que permite desplegar un modelo de 9.000 millones de parametros en hardware mas modesto sin renunciar a un rendimiento cercano al de la version en BF16.

El modelo base Gemma 2 es un transformer decoder-only de Google con 9.000 millones de parametros, entrenado sobre datos predominantemente en ingles y afinado para uso conversacional (chat). Esta version cuantizada conserva la misma arquitectura y tokenizer, y solo aplica cuantizacion de pesos (W4A16: pesos INT4, activaciones en 16 bits) sobre las capas lineales de los bloques transformer, dejando la lm_head en precision original.

Es relevante ahora porque ofrece una puntuacion media de 73,62 en OpenLLM v1 frente a 73,23 del modelo sin cuantizar, es decir, sin perdida medible de calidad en esa evaluacion, con un repo de 8,0 GB. Esto lo convierte en una opcion practica para servir chat en produccion con vLLM en una sola GPU de 24 GB o en configuraciones tensor-parallel de 2 GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 10.159.209.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 soporta 8.192 tokens; la calibracion se hizo con max_seq_len de 4.096) |
| Tipos de cuantizacion | INT4 group-wise simetrica (W4A16), group-size 128, GPTQ con damping 0,01 |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (terminos Gemma de Google) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 2, un transformer decoder-only con atencion por ventanas alternas y logit soft-capping, tal como se describe en el modelo base google/gemma-2-9b-it. Esta version no reentrena el modelo: parte de los pesos del modelo base y aplica cuantizacion post-entrenamiento (PTQ) con el algoritmo GPTQ implementado en llm-compressor. Solo se cuantizan los operadores lineales dentro de los bloques transformer; la lm_head se excluye de la cuantizacion. La cuantizacion es simetrica por grupos, con una escala lineal por grupo de 128 pesos que mapea la representacion INT4 a punto flotante.

El proceso de calibracion utiliza 512 secuencias muestreadas del dataset Open-Platypus (o del dataset neuralmagic/LLM_compression_calibration), con una longitud maxima de secuencia de 4.096 tokens y un factor de damping de 0,01. No hay informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO en la informacion proporcionada; esos detalles corresponden a la model card de google/gemma-2-9b-it, no incluida aqui. La innovacion tecnica destacable es precisamente el pipeline de cuantizacion W4A16 con GPTQ que preserva la calidad del modelo original segun la evaluacion OpenLLM reportada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con formato de chat asistente.
- Razonamiento y respuesta a instrucciones, heredado del modelo base afinado para instrucciones.
- Generacion de codigo y matematicas: capacidades propias del modelo base Gemma 2, no verificadas de forma independiente en esta version cuantizada.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Capacidades multilingues limitadas: la model card restringe el uso al ingles y declara fuera de alcance el uso en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: el modelo esta afinado para chat y puede gestionar conversaciones multi-turno en ingles con un coste de VRAM reducido gracias a la cuantizacion W4A16, lo que abarata el serving en vLLM con API compatible con OpenAI.
- Despliegue en una sola GPU de consumo o profesional: con 8,0 GB de pesos en disco y aproximadamente 5-6 GB de VRAM para los pesos INT4, cabe en GPUs de 24 GB como la RTX 4090 o la A10G, dejando margen para cache KV.
- Servicio de chat a escala con tensor parallelism: la model card muestra despliegue con tensor_parallel_size=2, adecuado para repartir el modelo entre dos GPUs pequenas y aumentar throughput.
- Prototipado e investigacion en entornos con presupuesto de memoria limitado: permite experimentar con un modelo de 9B de calidad cercana a BF16 sin necesidad de GPUs de 80 GB.
- Generacion de respuestas asistidas en ingles para aplicaciones de soporte interno: el formato de chat y la ventana de contexto del modelo base permiten incluir historial e instrucciones de sistema.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible de GPTQ W4A16 con llm-compressor frente al modelo original en tareas OpenLLM.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W4A16) | google/gemma-2-9b-it (BF16) |
|---|---|---|
| OpenLLM v1 (media) | 73,62 | 73,23 |

No se han publicado en la informacion disponible resultados desagregados por tarea (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB solo para pesos INT4; con cache KV y overhead de runtime, el consumo real depende de la longitud de contexto y del batch.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alto throughput; A10G, L4 o RTX 4090 (24 GB) para despliegues de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con contexto moderado; no se confirma para GPUs de 8 GB.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors, incluido serving compatible con OpenAI) y Transformers con AutoModelForCausalLM. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | OpenLLM v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RedHatAI/gemma-2-9b-it-quantized.w4a16 | 10,16 B | no disponible | INT4 W4A16 (GPTQ) | 73,62 | llama2 (Gemma) | Hugging Face |
| google/gemma-2-9b-it | 9 B (nominal) | no disponible | BF16 | 73,23 | Gemma | Hugging Face |
| Otras variantes cuantizadas de Gemma 2 9B | no disponible | no disponible | no disponible | no disponible | Gemma | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas cuantizadas comparables para una comparacion mas amplia.

## Limitaciones y advertencias

- Idioma: el modelo esta pensado para ingles; la model card declara fuera de alcance el uso en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede amplificar ligeramente desviaciones en tareas de razonamiento largo, aunque la evaluacion OpenLLM no muestra degradacion media.
- Sesgos: no se documentan analisis de sesgo especificos para esta version cuantizada; se heredan los del modelo base.
- Licencia: los terminos Gemma de Google (etiquetados como llama2 en el repo) imponen condiciones de uso comercial y de redistribucion; es necesario revisarlos antes de produccion.
- Cuantizacion solo de pesos: las activaciones permanecen en 16 bits, por lo que el ahorro de VRAM es menor que en esquemas W4A4.
- Excluye la lm_head de la cuantizacion, lo que mantiene precision en la proyeccion de salida pero limita el ahorro total.
- El ejemplo de Transformers de la model card usa un token terminador <|eot_id|> que no es propio de Gemma 2; conviene verificar los tokens EOS reales del tokenizer antes de desplegar.
- No hay datos publicados sobre latencia, throughput ni comportamiento con contextos cercanos al maximo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/gemma-2-9b-it-quantized.w4a16
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset Open-Platypus: https://huggingface.co/datasets/garage-bAInd/Open-Platypus
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
