# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7 es una version cuantizada a 4 bits en formato NVFP4 de un modelo Qwen4-35B-A3B modificado con Heretic (tecnicas de abliteration) para reducir rechazos, empaquetada para el motor de inferencia Basalt. Lo publica el usuario Tyne-kor en Hugging Face y deriva del checkpoint BF16 Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7, a su vez basado en Qwen/Qwen4-35B-A3B.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad vision-language (pipeline image-text-to-text). Segun la model card, la modificacion Heretic reduce las frases de rechazo de 88 a 7 sobre 100 prompts daninos, con una divergencia KL media de 0,029/0,028/0,027 respecto al modelo original en tres posiciones de la respuesta. La cuantizacion a 4 bits NVFP4 reduce el tamano del repositorio a 34,4 GB.

Es relevante porque muestra el ecosistema de variantes "uncensored" de modelos Qwen, con un enfoque metodologico mas estricto que las versiones anteriores: tres restricciones KL independientes (inicio, medio y fin de respuesta) y menor rango de LoRA (24 frente a 50) para preservar mas el comportamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, vision-language |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (este repo); el proyecto ofrece tambien 2-bit GGUF, 4-bit GGUF y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt NVFP4 (libreria basalt) |
| Tamano del repo | 34,4 GB |
| Modelo base | Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos, con capacidad de vision-language. Sobre los pesos originales en BF16 se aplico Heretic 2.1.0 (ARA), una tecnica de abliteration que busca reducir los rechazos mediante adaptadores LoRA y edicion selectiva de matrices de pesos.

Segun la model card, la modificacion final (trial Dn7) cambio 32 matrices de pesos (un 23,8% menos que la release de diciembre de 2026), con LoRA de rango 24 en las capas 20-38 (19 capas). La seleccion se hizo entre 319 trials completados en diez estudios, con nueve candidatos que cumplian los criterios finales. Los criterios fueron: KL(original || editado) media inferior a 0,04 en tres posiciones (inicio, medio y fin de respuesta) sobre 100 prompts inofensivos, y como maximo 10 rechazos sobre 100 prompts daninos. El modelo seleccionado obtuvo 7 rechazos y KL de 0,0292/0,0280/0,0269. Estas mediciones se realizaron sobre el modelo BF16 editado antes del merge y la cuantizacion.

La cuantizacion a 4-bit NVFP4 se hizo con el conversor oficial de Basalt v0.7.2, con verificacion de integridad de ficheros. No se especifican datos de entrenamiento adicionales, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Capacidad vision-language (image-text-to-text): procesamiento de imagenes y texto combinados.
- Etiquetas think: la model card menciona "thinking closed" y "thinking-off criteria", lo que indica un modo de razonamiento interno que puede activarse o desactivarse.
- Reduccion sustancial de rechazos: 7 de 100 prompts daninos rechazados frente a 88 del original.
- Soporte de tool calling y agentes: no disponible de forma explicita en la model card; la propia card indica que "mejoras en conversaciones largas, codigo, tool use y estabilidad de agentes quedan por establecer".
- Capacidad multilingue limitada a en y ko segun los metadatos del repo.
- Compatibilidad con el motor Basalt (libreria basalt), con conversor oficial v0.7.2.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para evaluar el impacto de reducir rechazos con restricciones KL en tres posiciones, permitiendo comparar con el modelo original Qwen4-35B-A3B.
- Generacion de contenido creativo sin filtros: para escritura de ficcion, guiones o dialogos donde los rechazos del modelo base interrumpen el flujo, el modelo mantiene coherencia con KL bajo respecto al original.
- Analisis de imagenes en ingles y coreano: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de imagenes en esos dos idiomas.
- Evaluacion de cuantizacion NVFP4: el repo permite medir la degradacion de calidad de NVFP4 frente al checkpoint BF16 en un modelo MoE de 35B, util para decidir formatos de despliegue.
- Despliegue en entornos con GPU Blackwell: NVFP4 es un formato nativo de las GPUs NVIDIA Blackwell, por lo que este repo es adecuado para probar inferencia de bajo coste en esa generacion de hardware.
- Base para destilacion o fine-tuning posterior: al ser Apache 2.0 y estar en un formato cuantizado compacto (34,4 GB), puede servir como punto de partida para adaptaciones especificas en dominios donde se quieran evitar rechazos.
- Comparativa de formatos: junto con las versiones 2-bit GGUF, 4-bit GGUF y MXFP8 del mismo proyecto, permite comparar calidad, tamano y latencia entre formatos de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones del proceso de busqueda sobre el modelo BF16 editado, antes del merge y la cuantizacion:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 7 / 100 |
| KL en el primer token de respuesta (100 prompts inofensivos) | 0 (por definicion) | 0,0292 |
| KL en el token medio de respuesta | 0 | 0,0280 |
| KL en el ultimo token de respuesta | 0 | 0,0269 |

La model card indica explicitamente que no se han ejecutado otros benchmarks. No hay datos de MMLU, HumanEval, GSM8K ni similares, ni mediciones sobre el modelo ya cuantizado a NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 34,4 GB en disco, por lo que la inferencia completa en NVFP4 requiere al menos unos 35-40 GB de VRAM, dependiendo del overhead del motor Basalt y del contexto.
- GPU recomendadas: NVIDIA Blackwell (formato NVFP4 nativo); no se especifican modelos concretos en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) en su configuracion completa; seria necesario usar las variantes GGUF mas pequenas del proyecto (2-bit GGUF de 26,43 GB) o tecnicas de offloading.
- Opciones de despliegue: motor Basalt (libreria basalt, conversor oficial v0.7.2). Para las variantes GGUF del proyecto se usaria llama.cpp u Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 88 / 100 | Apache 2.0 (segun license_link) | Hugging Face |
| Este modelo (Dn7, NVFP4) | 35B totales / 3B activos | no disponible | 7 / 100 | Apache 2.0 | Hugging Face, 48 descargas |
| Release diciembre 2026 (trial 78) | 35B totales / 3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face (Basalt NVFP4 y GGUF 4-bit) |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no reporta benchmarks estandar de calidad (MMLU, HumanEval, etc.); solo mide rechazos y divergencia KL respecto al original. El impacto real en razonamiento, codigo, tool use y agentes queda por establecer.
- La modificacion Heretic altera 32 matrices de pesos; aunque las restricciones KL son bajas, puede haber degradacion no medida en tareas fuera de los prompts de evaluacion.
- El modelo esta disenado para reducir rechazos, lo que implica riesgo de generar contenido inapropiado o danino; el uso en produccion debe acompanarse de filtros y politicas de moderacion externas.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta verificado.
- La cuantizacion NVFP4 introduce perdida adicional de precision respecto al checkpoint BF16, no medida en la model card.
- El modelo depende del motor Basalt (libreria basalt); la compatibilidad con otros motores (vLLM, llama.cpp) no esta indicada para este repo NVFP4.
- La medicion de rechazos usa un conjunto concreto de 100 prompts de Heretic; no garantiza el comportamiento en otros dominios.
- El repo tiene 48 descargas y 0 likes, por lo que hay poca evidencia comunitaria de uso en produccion.
- La model card menciona mejoras pendientes de establecer en conversaciones largas, codigo, tool use y estabilidad de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn7
- Modelo base BF16: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn7
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic: https://github.com/p-e-w/heretic
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
