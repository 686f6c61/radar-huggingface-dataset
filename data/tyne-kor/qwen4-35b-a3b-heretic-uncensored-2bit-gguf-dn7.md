# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7 es una variante "abliterated" (con reduccion de rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Tyne-kor. Se ha generado aplicando la herramienta Heretic (version 2.1.0, modo ARA) sobre los pesos BF16 originales para eliminar o reducir la tendencia del modelo a rechazar peticiones, y posteriormente se ha cuantizado a GGUF de 2 bits (Q2_K) en precision mixta. El resultado son ficheros principales de 26,43 GB, aproximadamente un 24,9 % mas pequenos que la version de 4 bits del mismo autor.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos, disenado para tareas de vision-lenguaje (pipeline image-text-to-text). Esta variante mantiene la licencia Apache 2.0 del modelo original y esta pensada para despliegue local con llama.cpp en entornos donde el espacio de almacenamiento o la VRAM son limitados. La model card advierte de que la subida y verificacion de ficheros estaba en curso en el momento de la publicacion, por lo que algunos archivos podrian faltar.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos MoE eficientes en inferencia, tecnicas de "abliteration" para reducir rechazos, y cuantizacion agresiva a 2 bits para llevar modelos de 35B a hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), vision-lenguaje |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_K (2 bits, precision mixta); el autor menciona tambien 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8 en la misma familia de releases |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que permite un rendimiento cercano a modelos densos mucho mayores con un coste de inferencia reducido. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta imagenes y texto como entrada. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

Sobre ese modelo base, el autor aplico Heretic 2.1.0 en modo ARA (Abliteration with Refusal-Aware search) para reducir la tasa de rechazos. La busqueda evaluo 319 trials completados en diez estudios con configuraciones variadas; nueve cumplieron los criterios finales con el modo "thinking" desactivado. El trial seleccionado (Dn7) modifica 32 matrices de pesos (un 23,8 % menos que la release anterior de diciembre de 2026), con LoRA de rango 24 aplicado a las capas 20-38 (19 capas). La divergencia KL respecto al modelo original se midio en tres posiciones de la respuesta (inicio, medio y final), con valores de 0,029 / 0,028 / 0,027 nats, todos por debajo del limite de 0,04 impuesto. Tras el merge de la modificacion en los pesos BF16, el modelo se cuantizo a GGUF Q2_K con imatrix.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Capacidades de vision-lenguaje: procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Modo "thinking" (etiquetas think) presente en el modelo base, aunque las mediciones de rechazos se realizaron con el modo desactivado.
- Soporte multilingue limitado a ingles y coreano segun los metadatos.
- Reduccion sustancial de rechazos: la tasa de frases de rechazo en 100 prompts daninos bajo de 88/100 en el modelo original a 7/100 en esta variante.
- Capacidad de tool calling y uso como agente: no confirmada explicitamente en la informacion disponible, aunque el autor menciona que "la estabilidad en conversaciones largas, codigo, tool use y agentes queda por establecer mediante uso practico".

## Casos de uso

- Despliegue local en hardware de consumo: con 26,43 GB de ficheros en Q2_K, el modelo puede cargarse en GPUs con 24-32 GB de VRAM (RTX 4090, RTX 3090) o incluso en configuraciones con offload a CPU, gracias a que solo 3B parametros estan activos por token.
- Generacion de codigo en entornos sin censura: la reduccion de rechazos permite que el modelo responda a peticiones tecnicas que el modelo base podria rechazar por falsos positivos, util en pipelines de generacion de codigo y revision automatizada.
- Analisis de imagenes en aplicaciones de investigacion: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de imagenes en flujos de trabajo donde se requiere menor filtrado de contenido.
- Prototipado rapido de asistentes conversacionales: la ventana de contexto (no disponible en la informacion) y el soporte multi-turno permiten construir demos de atencion al cliente o asistentes tecnicos en ingles y coreano.
- Investigacion sobre tecnicas de abliteration: el modelo sirve como caso de estudio reproducible de como Heretic ARA afecta a la distribucion de salida (KL de 0,027-0,029) y a la tasa de rechazos, con datos de 319 trials documentados.
- Evaluacion comparativa de cuantizacion a 2 bits: util para medir la degradacion de calidad de Q2_K frente a 4-bit GGUF, NVFP4 y MXFP8 en un modelo MoE de 35B, dado que el autor publica varias cuantizaciones de la misma familia.
- Uso en entornos con restricciones de almacenamiento: el ahorro del 24,9 % frente a la version de 4 bits (26,43 GB frente a 35,18 GB) facilita el despliegue en discos limitados o en contenedores con cuotas de tamano.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de la busqueda de Heretic, medidas sobre el modelo BF16 editado antes del merge y la cuantizacion:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn7) |
|---|---|---|
| Rechazos en 100 prompts daninos (frases de rechazo, thinking desactivado) | 88 / 100 | 7 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definicion) | 0,0292 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0280 |
| Divergencia KL en el token final de respuesta | 0 | 0,027 (valor citado en el texto; la tabla del README queda truncada) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que "las mejoras en conversaciones largas, codigo, tool use y estabilidad de agentes quedan por establecer mediante uso practico".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26,43 GB para los ficheros principales en Q2_K, mas overhead de contexto y KV cache; con 3B parametros activos el coste computacional por token es bajo.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) con offload parcial a CPU; A100 40/80 GB, H100 o RTX 6000 Ada para carga completa en GPU sin offload.
- Cabe en consumer GPU: si, en RTX 4090/3090 con offload parcial, o en GPUs de 32 GB (RTX 5090) con mayor margen.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el autor menciona tambien formatos Basalt NVFP4 y MXFP8 para la misma familia de releases.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 88 / 100 | Apache 2.0 | Hugging Face |
| Este modelo (Dn7, Q2_K) | 35B totales / 3B activos | no disponible | 7 / 100 | Apache 2.0 | Hugging Face |
| Release anterior (trial 78, 4-bit GGUF) | 35B totales / 3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face (Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF) |
| Release anterior (Basalt NVFP4) | 35B totales / 3B activos | no disponible | 5 / 100 | Apache 2.0 | Hugging Face (Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt) |

La comparativa se limita a la familia del mismo autor porque no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card incluye un aviso de "UPLOAD AND VERIFICATION IN PROGRESS": algunos ficheros podrian faltar en el momento de la consulta, por lo que no se recomienda descargar ni usar hasta que el aviso desaparezca.
- La cuantizacion a 2 bits (Q2_K) implica una degradacion de calidad no medida en la informacion disponible; el autor no publica benchmarks de calidad tras la cuantizacion.
- El modelo ha sido modificado con tecnicas de abliteration que reducen rechazos; esto puede aumentar la probabilidad de generar contenido danino o inapropiado, y el autor no documenta evaluaciones de seguridad posteriores al merge.
- La divergencia KL de 0,027-0,029 respecto al original indica cambios en la distribucion de salida; el autor senala que las mediciones de la release anterior y la actual usan conjuntos de prompts y procedimientos distintos, por lo que no son comparables numericamente.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; no hay informacion sobre rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificacion deben cumplir las condiciones de atribucion; no se detallan restricciones adicionales en la informacion disponible.
- El modo "thinking" no fue evaluado en los criterios de seleccion (las mediciones se hicieron con thinking desactivado), por lo que el comportamiento con razonamiento activado es desconocido.
- El autor reconoce que la estabilidad en conversaciones largas, codigo, tool use y agentes no ha sido establecida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-GGUF-Dn7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Release anterior (Basalt NVFP4): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior (GGUF): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt sobre compatibilidad: https://github.com/jesdga95/basalt/issues/1540
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
