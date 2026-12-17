# Thinking-Space/OneShot-OPD-Math-Medium-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Medium-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy (OPD) en un unico paso de entrenamiento. Lo desarrolla el equipo Thinking-Space y su principal aportacion metodologica es demostrar que la destilacion on-policy puede funcionar con un solo ejemplo de entrenamiento: concretamente el prompt `t22` de dificultad media del dataset DAPO-Math-17k, utilizado como profesor el modelo JustRL-DeepSeek-1.5B.

El modelo hereda la arquitectura Qwen2 del estudiante base y esta especializado en razonamiento matematico en ingles. Pese a su reducido tamano, mejora de forma consistente al estudiante original en MATH-500 (de 83,93 a 87,90), AMC 2023 (de 70,31 a 83,13) y AIME 2025 (de 22,92 a 29,58) tras solo 300 pasos de entrenamiento, y alcanza los 88,48, 85,31 y 32,92 respectivamente en el checkpoint de 1.000 pasos.

Su relevancia radica en dos frentes: por un lado, ofrece un modelo matematico de 1,5B con licencia MIT, facil de desplegar en hardware modesto; por otro, respalda empiricamente la tesis del articulo asociado (arXiv:2609.04172) de que un unico ejemplo bien elegido puede bastar para transferir capacidades de razonamiento mediante destilacion on-policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa maximo 1.024 tokens de prompt y 7.168 de respuesta |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors Qwen2 es compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Profesor de destilacion | hbx/JustRL-DeepSeek-1.5B |
| Dataset de entrenamiento | BytedTsinghua-SIA/DAPO-Math-17k (1 prompt, `t22`) |
| Tamano del repositorio | 7,1 GB |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1,78B de parametros densos. Sobre esa base se aplica destilacion on-policy (OPD) con muestreo de tokens: el estudiante genera rollouts y se alinea token a token con la distribucion del profesor JustRL-DeepSeek-1.5B. La innovacion clave es que todo el proceso utiliza un unico prompt de dificultad media (`t22`) extraido de DAPO-Math-17k, en lugar de un dataset masivo.

El entrenamiento se ejecuto durante 300 pasos con 64 rollouts por paso, optimizador AdamW y tasa de aprendizaje 1e-6, con limites de 1.024 tokens para el prompt y 7.168 para la respuesta. Existe tambien una rama `step_1000` con el checkpoint de 1.000 pasos, que mejora ligeramente los resultados. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento paso a paso en ingles, con modo de pensamiento heredado de la familia DeepSeek-R1 (etiquetas think).
- Resolucion de problemas matematicos de competicion: algebra, aritmetica, problemas tipo MATH-500, AMC y AIME.
- Formato de respuesta con `\boxed{}` para extraer la respuesta final.
- Conversacional: la model card muestra el uso con `apply_chat_template` y mensajes con rol de usuario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del propio chain-of-thought matematico.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Tutoria matematica interactiva: el modelo puede resolver problemas paso a paso y devolver la respuesta en `\boxed{}`, lo que facilita la correccion automatica en plataformas educativas con poca GPU.
- Generacion de soluciones para bancos de ejercicios: util para precalcular explicaciones de problemas de algebra o aritmetica en lotes, gracias a su bajo coste de inferencia (1,78B parametros).
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible para investigar OPD con un solo ejemplo, ya que el articulo y el repositorio documentan el prompt, los pasos y los checkpoints.
- Prototipado de asistentes de razonamiento en local: al caber en GPU de consumo y tener licencia MIT, es adecuado para demos y pruebas de concepto en portatiles o estaciones con RTX.
- Filtrado o verificacion de respuestas matematicas: puede usarse como modelo auxiliar que genera su propio razonamiento y respuesta final para contrastar con otro modelo o con una solucion de referencia.
- Investigacion en eficiencia de entrenamiento: el checkpoint de 300 pasos y el de 1.000 permiten estudiar la curva de mejora con un coste de entrenamiento minimo.
- Fine-tuning posterior en dominios matematicos especificos: al ser un modelo pequeno con licencia permisiva, es una base razonable para adaptaciones con LoRA en tareas de fisica o estadistica.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | OneShot-OPD (step 300) | OneShot-OPD (step 1000) | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|---:|
| MATH-500 | 83,93 | 87,90 | 88,48 | 91,47 |
| AMC 2023 | 70,31 | 83,13 | 85,31 | 88,43 |
| AIME 2025 | 22,92 | 29,58 | 32,92 | 38,33 |
| Media | 59,05 | 66,87 | 68,90 | 72,74 |

Los datos provienen de la model card del autor. No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en fp16/bf16 (1,78B parametros x 2 bytes) mas overhead de activaciones y cache KV; alrededor de 1,1 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para fp16; A100 o H100 solo si se busca alto throughput en batching.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB en cuantizacion o 8-12 GB en fp16.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y, al ser Qwen2 en safetensors, es convertible a GGUF para llama.cpp u Ollama mediante herramientas externas no documentadas por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion con `max_new_tokens=16384` y temperatura 0,6 sugiere respuestas largas de chain-of-thought, lo que incrementa el tiempo total por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-Math-Medium-R1-Distill-1.5B | 1,78B | No disponible | 87,90 (step 300) / 88,48 (step 1000) | MIT | Hugging Face (Thinking-Space) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | No disponible en esta ficha | 83,93 | MIT (segun modelo base) | Hugging Face (deepseek-ai) |
| JustRL-DeepSeek-1.5B (profesor) | 1,78B | No disponible en esta ficha | 91,47 | No disponible en esta ficha | Hugging Face (hbx) |

La comparativa se limita a los tres modelos citados en la model card; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Especializado en matematicas: no hay evidencia de buen rendimiento en tareas generales de lenguaje, codigo o conocimiento factual.
- Entrenado con un unico prompt (`t22`), por lo que la generalizacion fuera del dominio matematico o de problemas de dificultad similar es incierta.
- Riesgo de alucinacion en razonamientos largos: el modelo genera cadenas de pensamiento extensas (hasta 7.168 tokens de respuesta en entrenamiento) que pueden contener pasos erroneos aunque la respuesta final sea correcta o viceversa.
- La longitud de contexto efectiva no esta documentada; el entrenamiento usa prompts de hasta 1.024 tokens, por lo que contextos largos pueden degradar el rendimiento.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las condiciones del modelo base y del dataset DAPO-Math-17k por si imponen requisitos adicionales.
- El modelo tiene muy pocas descargas y likes en el Hub (15 descargas, 0 likes en el momento de la consulta), lo que reduce la validacion comunitaria.
- No se documentan mitigaciones de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Medium-R1-Distill-1.5B
- Articulo (arXiv): https://arxiv.org/abs/2609.04172
- PDF del articulo: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Pagina HF Papers: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
