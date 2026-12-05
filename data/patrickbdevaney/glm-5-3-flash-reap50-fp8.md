# patrickbdevaney/GLM-5.3-Flash-REAP50-FP8

## Resumen

GLM-5.3-Flash-REAP50-FP8 es una versión podada del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario patrickbdevaney. Se trata de un experimento de reducción de mezcla de expertos (MoE) mediante la técnica REAP (expert pruning), que elimina el 50% de los expertos enrutados de cada capa MoE: de 288 expertos por capa se conservan 144, manteniendo intacto el enrutamiento top-8 y el experto compartido. El resultado pasa de 321.300 millones de parámetros en el modelo base a 161.700 millones, con un peso en disco de 157 GiB en FP8.

El modelo conserva la arquitectura original `Glm5NextForConditionalGeneration`, con 45 capas de decodificador (34 de atención lineal KDA y 11 de atención MLA con atención dispersa DSA), tamaño oculto de 4096 y una torre de visión de 24 bloques. La longitud de contexto se mantiene en 1.048.576 tokens. La cuantización FP8 E4M3 con escalas de bloque 128×128 se hereda del modelo base, igual que la licencia MIT.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de poda de expertos a gran escala; por otro, el propio autor advierte de que esta versión (v1) está superada por versiones posteriores (v2 y v3) y que no ha sido probada en inferencia real. La evaluación de la v2, que comparte metodología, muestra un deterioro severo en prompts de conocimiento general e instrucciones, lo que convierte a este checkpoint en una referencia reproducible más que en una opción recomendada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`glm5_next`), transformer híbrido con 34 capas de atención lineal KDA y 11 capas MLA con atención dispersa DSA; 45 capas de decodificador; capas 0-2 con MLP denso y capas 3-44 MoE; torre de visión de 24 bloques |
| Parametros totales | 161.662.756.766 (161,7B) según recuento de safetensors |
| Parametros activos | no disponible (el autor indica que no se calcularon) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | FP8 E4M3 con escalas de bloque 128×128 (expertos enrutados y compartidos, proyecciones MLA, capas densas 0-2); BF16 en atención KDA, indexador DSA, routers, embeddings, `lm_head`, torre de visión y pesos de hiperconexión |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (62 shards, 157,0 GiB / 168.549.039.624 bytes) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura híbrida poco habitual: de sus 45 capas, 34 usan atención lineal KDA y 11 usan MLA con atención dispersa DSA, lo que reduce el coste computacional del contexto largo frente a un transformer denso convencional. Las tres primeras capas tienen MLP denso y el resto son MoE con 288 expertos enrutados, enrutamiento top-8 y un experto compartido. El checkpoint aquí descrito no entrena desde cero: aplica una pasada de poda REAP (pass-1) que selecciona 144 de los 288 expertos por capa y reajusta escalares de "healing" medidos por capa. No se incluye el bloque MTP (multi-token prediction): no hay tensores de la capa 45 y `num_nextn_predict_layers` es 0.

No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La calibración de la poda utilizó secuencias de 2.048 tokens. El autor reporta una tasa de coincidencia top-1 del 0,837 frente al modelo sin podar sobre 241.516 tokens retenidos, evaluados en modo teacher-forced. La selección de expertos de esta v1 coincide en aproximadamente el 91% con la de la v2.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de visión de 24 bloques en BF16.
- Generación de código: la evaluación del sucesor v2 reporta una retención del 94,8% de la puntuación HumanEval+ del modelo sin podar.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor no lo documenta y la evaluación del sucesor sugiere degradación en instrucciones.
- Modo thinking: no disponible en la información proporcionada.
- Contexto largo de hasta 1.048.576 tokens, aunque la calibración se hizo con secuencias de 2.048 tokens.

## Casos de uso

- Investigación sobre poda de expertos en MoE: sirve como baseline reproducible para comparar selecciones de expertos (pass-1 frente a pass-2 y HOPE) manteniendo el formato FP8 del modelo original.
- Reproducción de experimentos de evaluación: el par de pesos y la métrica de coincidencia top-1 (0,837) permiten validar pipelines de evaluación teacher-forced sobre 241.516 tokens retenidos.
- Estudio de degradación por poda: útil para medir cómo afecta la eliminación del 50% de expertos a tareas de conocimiento general e instrucciones, comparando con el modelo base sin podar.
- Prototipado en entornos con memoria limitada: los 157 GiB en FP8 permiten cargar el modelo en nodos de 8×H100 o 8×A100 de 80 GB, frente a los 305,8 GiB del modelo base, aunque el autor no ha probado el servicio en ningún runtime.
- Experimentación con arquitecturas híbridas de atención lineal y dispersa: las 34 capas KDA y 11 MLA con DSA permiten estudiar el comportamiento de atención eficiente a contexto largo en un modelo abierto con licencia MIT.
- Base para cuantizaciones posteriores: el autor publica builds NVFP4 (95,9 GiB en v1) y GGUF derivados de la v2, de modo que este checkpoint puede servir como referencia de pesos FP8 antes de cuantizar.
- Evaluación de capacidades multimodales tras poda: la torre de visión se mantiene íntegra en BF16, lo que permite aislar el efecto de la poda en el lado lingüístico frente al visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint (v1). El autor indica explícitamente que no se ha ejecutado ningún benchmark de generación sobre estos pesos FP8. Los únicos datos disponibles son de la versión sucesora v2, comparada en generación emparejada con el modelo sin podar:

| Metrica | v2 podado | Modelo sin podar | Notas |
|---|---|---|---|
| Coincidencia top-1 (teacher-forced) | 0,8425 | referencia | 241.516 tokens retenidos |
| HumanEval+ (retención) | 94,8% | 100% | puntuación relativa |
| MMLU-Pro | 44/100 | 84/100 | prompts no completados |
| IFBench | 32/100 | 56/100 | prompts no completados |
| Prompts generales/instrucción no completados | 44-72% | 0% | generación emparejada |

Para la v1, la coincidencia top-1 es de 0,8370 y la coincidencia en texto general de 0,572 (frente a 0,580 en v2). El autor infiere, sin medirlo, que la v1 se comportará al menos igual de mal que la v2 en prompts generales.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 157 GiB solo para pesos en FP8, más overhead de activaciones y caché KV; en la práctica, un nodo de 8 GPU de 80 GB (640 GB) es el mínimo razonable para servir el modelo.
- GPU recomendadas: H100 80 GB, H200 141 GB, A100 80 GB; el autor no ha validado ningún runtime, por lo que no hay configuraciones de referencia.
- ¿Cabe en GPU de consumo? No. Ni siquiera en una RTX 4090 (24 GB) ni en una RTX 6000 Ada (48 GB). Para hardware de consumo habría que recurrir a los builds NVFP4 (95,9 GiB en v1) o GGUF de la v2, que tampoco caben en una sola GPU de consumo.
- Opciones de despliegue: el autor advierte que no se ha probado con transformers estándar, vLLM ni SGLang; solo se ha cargado capa por capa con el arnés de evaluación en streaming del pipeline. No se proporciona comando de servicio. Existen builds GGUF de la v2 para llama.cpp en un repositorio separado.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-FP8 (v1, este) | 161,7B | 1.048.576 | MIT | Superado, sin probar en inferencia | Top-1 0,837; sin bloque MTP; 157,0 GiB |
| GLM-5.3-Flash-REAP50-FP8-v2 | no disponible (misma poda) | 1.048.576 | MIT | Recomendado por el autor | Top-1 0,8425; incluye bloque MTP; 160,6 GiB |
| GLM-5.3-Flash-REAP50-NVFP4-v2 | no disponible (misma poda) | 1.048.576 | MIT | Recomendado para 128 GB | Top-1 0,8386; 98,2 GiB; uso centrado en código |
| zai-org/GLM-5.3-Flash (base) | 321,3B | 1.048.576 | MIT | Modelo original sin podar | 305,8 GiB en FP8; referencia de calidad |
| Unsloth UD-Q2_K_XL (GGUF del base) | no disponible | no disponible | no disponible | Alternativa cuantizada | Coincide con el modelo sin podar en las cinco métricas citadas por el autor, según este |

## Limitaciones y advertencias

- Checkpoint superado: el autor recomienda usar la v2 (FP8 o NVFP4) o, en su defecto, la v3 experimental; la v1 se conserva solo como baseline reproducible.
- Inferencia no validada: ningún runtime (transformers, vLLM, SGLang) ha servido este checkpoint; solo se ha cargado capa por capa en un arnés de evaluación en streaming.
- Faltan ficheros de procesador: el repositorio no incluye `preprocessor_config.json` ni `processor_config.json`; para entrada de imagen hay que tomarlos de la v2.
- Degradación severa esperada en conocimiento general e instrucciones: la v2 falla en completar entre el 44% y el 72% de los prompts de MMLU-Pro e IFBench; la v1 tiene peor coincidencia en texto general (0,572 frente a 0,580), por lo que se espera un comportamiento igual o peor, aunque no medido.
- Sin bloque MTP: no hay tensores de la capa 45 ni predicción multi-token, lo que puede afectar al rendimiento en decodificación especulativa.
- Calibración con contexto corto: la poda se calibró con secuencias de 2.048 tokens, muy por debajo de la ventana declarada de 1.048.576; el comportamiento en contexto largo no está validado.
- Riesgo de alucinación: no cuantificado en la información disponible; la poda de expertos y la pérdida de capacidad en instrucciones aumentan el riesgo en producción.
- Idiomas soportados no declarados: no hay lista de idiomas en la model card ni en los metadatos.
- Sesgos: no documentados por el autor.
- Licencia MIT: permite uso comercial, pero al derivar de un modelo podado y no validado, el usuario asume el riesgo de calidad en producción.
- Tamaño en disco elevado (157 GiB) y repo de 332,7 GB, lo que dificulta su descarga y almacenamiento frente a alternativas cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8
- Versión sucesora v2 FP8: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2
- Versión sucesora v2 NVFP4: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4-v2
- Versión v1 NVFP4 (no usar): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-NVFP4
- Builds GGUF para llama.cpp: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- GGUF sin podar de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Paper de referencia citado en los tags: arxiv:2510.13999 (https://arxiv.org/abs/2510.13999)
