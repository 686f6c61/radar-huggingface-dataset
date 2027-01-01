# netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-8bit es una cuantizacion a 8 bits, empaquetada para Apple Silicon con la libreria MLX, del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Group). Se trata de un modelo vision-lenguaje de arquitectura mixta de expertos (MoE) con 35.000 millones de parametros totales, 3.000 millones activos por token, una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) nativa. El repositorio lo publica netprojects y ocupa 62,1 GB repartidos en 13 shards.

El problema que resuelve es doble: por un lado, permite ejecutar en Macs con chip Apple Silicon un modelo de 35B en MoE con vision y tool calling sin depender de CUDA; por otro, la cuantizacion LayerFit 8-bit aplica redondeo guiado por matriz de importancia (1.024 muestras de calibracion de 512 tokens sobre los pesos BF16 originales, capa a capa) y mantiene todos los pesos a 8 bits, incluyendo la tabla n-gram de 23,0 GB, que se cuantiza en affine de 8 bits con grupo 32 y puede mapearse en memoria.

Es relevante ahora porque el autor reporta una fidelidad medida frente al modelo BF16 original del 92,9 % de acuerdo top-1 en texto y codigo (7.488 posiciones, KL medio 0,020) y del 94,9 % en respuestas de chat (12 prompts, 451 posiciones, KL medio 0,037), lo que situa a esta build como la variante LayerFit mas cercana al original dentro de la familia de cuantizaciones del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) vision-lenguaje con atencion y atencion lineal, mezcladores de hiperconexion, tabla de embeddings n-gram y cabeza MTP nativa |
| Parametros totales | 35B en el modelo principal, mas 20B de la tabla n-gram y la cabeza MTP |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en todos los pesos (grupo 64 en expertos enrutados; grupo 32 y affine 8-bit en la tabla n-gram), con redondeo guiado por matriz de importancia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 62,1 GB en 13 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion clasica y atencion lineal, mezcladores de hiperconexion, una tabla de embeddings n-gram de 20B parametros (referida en la model card como PLE, n-gram key/value projections) y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa nativa. Al tratarse de un MoE, solo 3B parametros estan activos por token sobre un total de 35B, lo que reduce el coste de inferencia por paso. El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta texto e imagen como entrada.

La model card no detalla el corpus de entrenamiento ni si hubo fases de RLHF o DPO: esos datos no estan disponibles en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: oMLX 0.8.5 con el comando `oq` en modo mejorado y calibracion por streaming, con 1.024 muestras de 512 tokens recogidas sobre los pesos BF16 originales, una capa cada vez. El tokenizer y el chat processor son los ficheros originales de Qwen4, cargados localmente. La build parte de la revision upstream `849378c8db0d4537b7c6731738147378729d8920` y la cabeza MTP se actualizo el 8 de diciembre de 2026 a los pesos nuevos publicados por Qwen el 7 de diciembre de 2026 (commit `e45bb95`); los pesos del modelo principal no cambiaron.

## Capacidades

- Generacion de texto conversacional en modo chat, con procesador de chat propio de Qwen4.
- Razonamiento y generacion de codigo: el autor publica metricas de fidelidad especificas sobre texto y codigo (7.488 posiciones, 24 ventanas).
- Entrada de imagen: el pipeline es image-text-to-text; la model card muestra un ejemplo de pregunta sobre una imagen ("Which shape is blue?") con la respuesta esperada.
- Tool calling / function calling estructurado: la model card indica que la build paso una prueba de llamada estructurada a herramienta y de uso del resultado de esa herramienta; xgrammar 0.2.9 aparece entre las dependencias para restriccion de decodificacion gramatical.
- Decodificacion especulativa mediante cabeza MTP nativa (multi-token prediction), actualizada a los pesos de diciembre de 2026.
- Capacidad n-gram (PLE) de 20B parametros con proyecciones key/value propias, que puede residir en memoria o mapearse a SSD.
- Soporte de offload selectivo de expertos enrutados (resident fraction configurable) mediante oMLX para Macs con menos memoria.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local en Mac Apple Silicon: el modelo se sirve con MLX-VLM (0.8.6 o superior) o con el runtime Qwen4 de oMLX y gestiona conversaciones con historial y respuestas de chat con una fidelidad medida del 94,9 % de acuerdo top-1 frente al modelo BF16, lo que lo hace adecuado para prototipos y uso personal sin depender de API externa.
- Preguntas sobre imagenes en escritorio: al declararse como image-text-to-text, puede responder consultas visuales concretas (por ejemplo, identificacion de forma o color en una imagen) desde la linea de comandos con `--image` o desde el runner offline `run_qwen4.py`.
- Generacion de codigo asistida con llamada a herramientas: al pasar una prueba de tool calling estructurado y uso del resultado, puede integrarse en flujos donde el modelo decide invocar una funcion (busqueda, ejecucion, consulta) y continua la respuesta con la salida de esa funcion.
- Agentes en un solo paso de prediccion multi-token: la cabeza MTP permite decodificacion especulativa que reduce el numero de pasos de decodificacion, util en agentes donde la latencia por iteracion importa.
- Despliegue con restricciones de memoria en equipos Apple: con `qwen4_ple_ssd_offload`, `moe_expert_offload_enabled` y una fracion residente de 0,25, la tabla n-gram reside en SSD y solo parte de los expertos enrutados esta en memoria; el enrutado no cambia y la calidad se mantiene dentro del margen de redondeo, a costa de velocidad. (La cifra de 6,8 GB de pico se midio en la variante de 3 bits con limite de memoria MLX de 10 GB, no en esta build de 8 bits.)
- Calibracion y evaluacion de cuantizaciones por capas: el propio proceso LayerFit (1.024 muestras x 512 tokens, importancia por capa, KL top-64) sirve como referencia metodologica para analizar perdidas de fidelidad de otras cuantizaciones del mismo modelo.
- Evaluacion comparativa de fidelidad: la publicacion de metricas de acuerdo top-1 y KL frente a BF16 sobre texto, codigo y chat hace que esta build sea un candidato controlado para estudios de cuantizacion en Apple Silicon frente a las variantes de 2,5, 3, 4, 5 y 6 bits y a la build GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 originales, con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 92,9 % | 0,020 |
| Respuestas de chat (12 prompts) | 451 | 94,9 % | 0,037 |

## Requisitos de hardware

- Tamano de pesos: 62,1 GB en 13 shards (8 bits en todos los pesos, incluida la tabla n-gram de 23,0 GB en affine 8-bit de grupo 32).
- VRAM/memoria unificada estimada: no disponible como cifra oficial; la model card indica que esta build necesita mas memoria que la variante de 3 bits, que con una residencia de expertos del 25 % en offload y limites de 10 GB de MLX consumo 6,8 GB de pico en un M5 Max.
- GPU/organizacion recomendada: Apple Silicon con suficiente memoria unificada para mantener los 62,1 GB de pesos y la tabla n-gram en memoria o con offload a SSD; MLX-VLM 0.8.6+ mantiene la tabla n-gram en memoria.
- Cabe en GPU de consumo: solo en el ecosistema Apple Silicon (Macs Apple); la model card recomienda oMLX con offload de n-gram y de expertos para Macs mas pequenas. No se documenta soporte CUDA en esta build.
- Opciones de despliegue: MLX-VLM 0.8.6 o superior (`python -m mlx_vlm.generate`), oMLX 0.8.5 (instalacion via Homebrew, runtime Qwen4, ajustes `qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`, `moe_expert_offload_resident_fraction`), runner offline `run_qwen4.py` incluido en el repo (decodificacion greedy, una peticion a la vez). Existe tambien una build GGUF del mismo autor para llama.cpp con proyector de imagen, en 9 tamanos de IQ2_M a Q8_0.
- Dependencias citadas para el runner offline: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2, con `HF_HUB_OFFLINE=1`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-8bit (este) | 35B totales, 3B activos, mas 20B n-gram | no disponible | Acuerdo top-1 92,9 % texto/codigo; 94,9 % chat frente a BF16 | Apache 2.0 | Hugging Face, MLX; 62,1 GB |
| Qwen4-35B-A3B (base, equipo Qwen) | 35B totales, 3B activos | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face, revision `849378c8db0d4537b7c6731738147378729d8920` |
| Qwen4-35B-A3B-LayerFit-MLX-4bit (mismo autor) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-LayerFit-MLX-2.5bit (mismo autor) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-GGUF (mismo autor) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp, 9 tamanos de IQ2_M a Q8_0 |

Comparacion con modelos de la misma categoria fuera de la familia Qwen4: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del modelo en la informacion proporcionada.
- Riesgo de alucinacion: no hay evaluaciones de veracidad o de alucinacion publicadas; el acuerdo top-1 del 92,9 %-94,9 % frente a BF16 mide fidelidad de la cuantizacion, no correctitud de las respuestas.
- La fidelidad de cuantizacion se midio con muestras limitadas (24 ventanas de texto y codigo, 12 prompts de chat, 451 posiciones de chat), por lo que puede no extrapolarse a contextos largos, tareas agenticas o vision.
- La tabla n-gram de 23,0 GB debe residir en memoria con MLX-VLM; en Macs con memoria insuficiente hay que usar oMLX con offload a SSD, lo que degrada la velocidad.
- El runner offline `run_qwen4.py` usa decodificacion greedy y atiende una peticion cada vez; no es un servidor de produccion.
- El recuento de parametros del repositorio figura como no verificado por la plataforma; no debe usarse para inferir el tamano de pesos ni la VRAM.
- La cabeza MTP se actualizo a los pesos de diciembre de 2026; los pesos del modelo principal no cambiaron, lo que conviene verificar si se compara con evaluaciones previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos son derivados de Qwen4-35B-A3B; el repositorio no esta afiliado a Alibaba Group ni al equipo Qwen y conserva `LICENSE`.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue concreta.
- Longitud de contexto: no disponible, por lo que no deben planificarse pipelines que dependan de ventanas largas sin verificarla en el modelo base.
- La model card advierte que los datos de offload citados (6,8 GB de pico con 25 % de residencia) corresponden a la variante de 3 bits, no a esta build de 8 bits.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build de 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build de 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
- Imagen de overview: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit/resolve/main/qwen4-layerfit-overview.png
