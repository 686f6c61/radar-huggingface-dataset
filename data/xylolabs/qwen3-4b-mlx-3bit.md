# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una longitud de contexto nativa de 32.768 tokens, ampliable a 131.072 tokens mediante YaRN.

La cuantizacion se ha realizado con OBS/GPTQ sobre pesos MLX en formato afino de 3 bits con tamano de grupo 64, produciendo un archivo de 2,039 GB (4,05 bits por peso). La precision es mixta: las proyecciones MLP usan 3 bits, las capas de atencion y las capas sensibles tempranas y tardias usan 4 o 3 bits, los embeddings y la cabeza LM usan 6 bits, y los RMSNorm se mantienen en BF16.

Es relevante porque permite ejecutar un modelo de la familia Qwen3 con modo de razonamiento, soporte de tool calling y mas de 100 idiomas en equipos Mac con memoria unificada reducida, a costa de una perdida medible de calidad frente al modelo BF16 (KL de 0,157 en WikiText-2 y 84,89 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine de 3 bits (grupo 64) con precision mixta: MLP 3 bits, atencion y capas sensibles 4/3 bits, embeddings y LM head 6 bits, RMSNorm BF16 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (model.safetensors, 2,039 GB, 4,05 bpw) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA), 32 cabezas de consulta y 8 de clave/valor, y 4.000 millones de parametros totales, de los cuales 3.600 millones no pertenecen a los embeddings. La model card del modelo base indica que fue entrenado en dos fases, preentrenamiento y postentrenamiento, e incluye modo de pensamiento conmutables dentro de un mismo modelo, con etiquetas think para razonamiento y modo sin pensamiento para dialogo general.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre pesos MLX con un mapa de precision por grupos de capas: las proyecciones MLP (gate, up y down) se cuantizan a 3 bits affine con grupo 64; la atencion y las capas sensibles tempranas y tardias usan una mezcla de 4 y 3 bits; los embeddings de tokens y la cabeza LM se mantienen a 6 bits; y los RMSNorm permanecen en BF16. El modelo esta fijado al commit 1cfa9a720891 de Qwen/Qwen3-4B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo sin pensamiento.
- Razonamiento complejo, matematicas y generacion de codigo en modo de pensamiento (etiquetas think).
- Conmutacion entre modo de pensamiento y modo directo dentro del mismo modelo.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso con integracion de herramientas externas.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion con preferencias humanas orientada a escritura creativa, role-playing y dialogos multi-turno.
- Contexto largo de hasta 32.768 tokens nativos y 131.072 con YaRN.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: el peso de 2,039 GB permite cargar el modelo en equipos Apple Silicon de 8 GB o 16 GB junto con el contexto, usando mlx-lm para generacion interactiva sin conexion.
- Generacion de codigo asistida en el portatil: el modelo soporta tool calling y modo de pensamiento, por lo que puede integrarse en editores o scripts locales para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube.
- Atencion al cliente automatizada: con 32.768 tokens de contexto nativo puede gestionar conversaciones multi-turno largas y mantener el historial de la sesion; el modo sin pensamiento reduce la latencia en respuestas rutinarias.
- Agentes locales con herramientas: la capacidad de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos o recuperen informacion de ficheros locales en un entorno privado.
- Traduccion y procesamiento multilingue en el dispositivo: el soporte de mas de 100 idiomas lo hace adecuado para traducir documentos o atender consultas en varios idiomas sin depender de servicios externos.
- Prototipado e investigacion en Apple Silicon: al ser una cuantizacion MLX con evaluacion de KL y coincidencia top-1 publicada, sirve para medir el impacto de la cuantizacion de 3 bits en tareas propias antes de decidir entre las variantes de 4, 6 u 8 bits.
- Clasificacion y extraccion de informacion sobre textos largos: el contexto de 32.768 tokens permite procesar documentos completos en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo Qwen/Qwen3-4B en BF16 (step=1024), con divergencia KL (menor es mejor) y coincidencia top-1:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 2,1 GB para los pesos en 3 bits, mas la memoria del contexto y de las estructuras de atencion; en la practica, entre 3 y 5 GB segun la longitud de contexto.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4) con memoria unificada de 8 GB o superior; el formato MLX esta pensado para este hardware.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 8 GB o mas; no es un formato ejecutable en GPU NVIDIA o AMD con las herramientas estandar.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX), con el comando mlx_lm.generate o la API de Python; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos de pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-3bit | 4,0B | 32.768 nativos; 131.072 con YaRN | MLX 3 bits, 2,039 GB | Apache 2.0 | Hugging Face, 326 descargas |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B | 32.768 nativos; 131.072 con YaRN | MLX 4 bits, 2,318 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B | 32.768 nativos; 131.072 con YaRN | MLX 6 bits, 3,366 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-MLX-8bit | 4,0B | 32.768 nativos; 131.072 con YaRN | MLX 8 bits, 4,274 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32.768 nativos; 131.072 con YaRN | safetensors BF16 | Apache 2.0 | Hugging Face |

Frente a la variante de 4 bits, la de 3 bits ahorra alrededor de 0,28 GB pero empeora la KL de 0,060 a 0,157 y la coincidencia top-1 de 89,18 % a 84,89 % en WikiText-2. Frente a la de 6 u 8 bits, la diferencia de calidad es mucho mayor, a cambio de un ahorro de 1,3 a 2,2 GB. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada de forma notable la fidelidad: KL de 0,157 y coincidencia top-1 de 84,89 % en WikiText-2 frente al BF16, muy superior a la de las variantes de 4, 6 y 8 bits.
- La model card recomienda esta variante solo para escenarios con memoria muy limitada; para uso general es preferible la de 4 bits o superior.
- Riesgo de alucinacion y de repeticiones sin fin: la model card del modelo base advierte de repeticiones y recomienda ajustar los parametros de muestreo y fijar presence_penalty en 1,5.
- El modelo base requiere transformers 4.51.0 o superior; versiones anteriores fallan con KeyError: 'qwen3'.
- El formato MLX limita el despliegue a Apple Silicon; no se puede ejecutar con vLLM, llama.cpp, Ollama o TGI sin reconvertir los pesos.
- La informacion sobre idiomas no esta detallada en la ficha de este repositorio; el dato de mas de 100 idiomas procede de la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo cuantizado no incluye evaluacion de sesgos ni de seguridad especifica.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la memoria necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit
- Variante de 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
