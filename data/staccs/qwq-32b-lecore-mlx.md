# staccs/QwQ-32B-lecore-mlx

## Resumen

QwQ-32B-lecore-mlx es una cuantizacion mixta en formato MLX del modelo Qwen/QwQ-32B, un transformer denso de 32.763.876.352 parametros desarrollado originalmente por el equipo Qwen y publicado bajo licencia Apache 2.0. El autor de esta version es el usuario de Hugging Face staccs, que la distribuye como parte de su flota "QwenCoin" y la genera con una herramienta propia de cuantizacion llamada leCore Unicron `requantize`, integrada en el motor TensorFold.

El modelo resuelve el problema de ejecutar un LLM de 32B en hardware Apple Silicon con memoria unificada limitada: los pesos cuantizados ocupan aproximadamente 12,99 GB (frente a los ~65 GB en bf16 del modelo original), con un ancho de bits por capa elegido mediante medicion de divergencia KL. No se ha reentrenado ni modificado el modelo base: solo se ha aplicado cuantizacion post-entrenamiento con precision mixta (157 tensores lineales a 2 bits, 218 a 3 bits, 73 a 4 bits, embeddings a 4 bits y lm_head a 6 bits, grupo 64).

Es relevante ahora porque demuestra una estrategia de cuantizacion guiada por metricas (perplejidad y KL sobre un mix de calibracion) en lugar de un esquema uniforme, y porque su ecosistema (TensorFold, QwenCoin) esta en desarrollo activo con soporte para ROCm y MPS aun en pull requests abiertos. La model card advierte explicitamente de que todavia no se ha generado ningun token desde los checkpoints mediante TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia de la model card (KV en fp16 de 2,00 GiB); no se documenta una ventana nativa distinta |
| Tipos de cuantizacion | MLX affine de precision mixta, grupo 64: 2, 3 y 4 bits por tensor lineal, embeddings 4 bits, lm_head 6 bits; bpw efectivo 3,172 |
| Idiomas soportados | en (segun metadatos del repo); el modelo base Qwen/QwQ-32B soporta multilingue, pero esta ficha no dispone de datos verificados para esta build |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), 3 shards: 5,37 GB + 5,34 GB + 2,28 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen/QwQ-32B original: un transformer decoder-only denso de aproximadamente 32,8 mil millones de parametros, etiquetado como `qwen2` en los metadatos del repo. Esta build no introduce cambios estructurales ni reentrenamiento; es una conversion de pesos con `mlx_lm.convert` y un `quant_predicate` por capa. La model card indica que el modelo base no esta "abliterated" (es decir, no se ha aplicado ninguna modificacion para eliminar rechazos de seguridad).

El proceso de cuantizacion es el elemento tecnico diferencial. Cada tensor lineal del decoder se cuantizo de forma aislada (MLX affine, grupo 64 durante la medicion) a 2, 3 y 4 bits, y el dano se midio como divergencia KL entre la distribucion fp16 y la cuantizada sobre un mix de calibracion de 3.066 tokens de entrenamiento de WikiText-2, 1.022 tokens de codigo Python y una sonda estructurada de leCore (prosa, codigo, SQL, markdown). La asignacion de bits es codiciosa: se parte de 4 bits en todas las capas y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. No se documenta en la informacion disponible ningun detalle sobre el dataset de preentrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y resolucion de problemas matematicos, heredados del modelo base QwQ-32B (la model card reporta MMLU en subconjunto, pero no resultados de GSM8K en esta build).
- Generacion de codigo: la calibracion incluye codigo Python y la evaluacion de perplejidad se hace sobre un slice de codigo Python distinto del de calibracion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta build.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible para esta build.
- Capacidades multilingues: los metadatos declaran solo `en`; no hay evaluacion multilingue en esta build.
- Capacidad especial: etiquetas think del modelo base QwQ para modos de razonamiento; la model card de esta build no las menciona explicitamente.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo encaja en un Mac de 24 GB o 36 GB con los pesos de 12,99 GB mas KV en fp16 de 2,00 GiB a 8.192 tokens; util para prototipado y desarrollo sin GPU dedicada, usando `mlx_lm.generate`.
- Razonamiento matematico asistido en estaciones de trabajo: el modelo base QwQ-32B esta orientado a problemas de matematicas y logica; esta build permite ejecutarlo en portatiles Mac con memoria unificada de 36 GB, aunque con la degradacion de calidad que refleja la perplejidad medida (12,98 frente a 7,63 en bf16 sobre WikiText-2).
- Generacion y revision de codigo en local: la perplejidad sobre codigo Python sube de 3,42 (bf16) a 4,70 en esta build, un incremento menor que el de prosa, lo que la hace relativamente mas adecuada para tareas de codigo que para texto general en el mismo presupuesto de memoria.
- Evaluacion de tecnicas de cuantizacion: el repo sirve como referencia reproducible de cuantizacion guiada por KL, con histograma de bits y comparacion contra MLX 3-bit uniforme; util para investigadores que estudien el impacto de la precision mixta por capa.
- Despliegue en entornos con restricciones de memoria y sin GPU NVIDIA: al ser formato MLX, se ejecuta en Apple Silicon mediante mlx-lm; el ecosistema TensorFold promete soporte ROCm y MPS, aunque en la fecha de la model card esos loaders siguen en pull requests abiertos.
- Base para experimentos de la flota QwenCoin: el autor publica variantes del mismo modelo base en otros formatos (GGUF de 32,96 GB y un fichero de compuertas gated-HRR de 2,8 MB), lo que permite comparar estrategias de compresion sobre el mismo checkpoint.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre los pesos enviados desquantizados a bf16 en GPU. La evaluacion MMLU usa 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias (subconjunto, con ruido de muestreo estimado de ±2 a ±4 puntos). No se reportan resultados de GSM8K para esta build.

| Modelo | Tamano pesos (GB) | bpw | WikiText-2 ppl (32.704 tok) | Python-code ppl (8.176 tok) | MMLU 5-shot |
|---|---|---|---|---|---|
| bf16 referencia | – | 16 | 7,6332 | 3,4185 | no disponible |
| leCore mix (este repo) | 12,99 | 3,172 | 12,9810 | 4,7021 | 77,2 % |
| MLX 3-bit uniforme, grupo 64 | 14,34 | 3,500 | 11,3413 | 4,3705 | no disponible |

Observacion: la build leCore ocupa menos espacio (12,99 GB frente a 14,34 GB) pero obtiene peor perplejidad que la cuantizacion MLX 3-bit uniforme en ambas metricas. La model card no incluye comparacion de MMLU contra el 3-bit uniforme ni contra el modelo base en bf16.

## Requisitos de hardware

- VRAM/memoria estimada: pesos de 12,99 GB; con KV en fp16 a 8.192 tokens, 14,10 GiB totales (sin contar el estado de atencion lineal, segun la model card).
- Encaje por tier de memoria: si en 24 GB, si en 36 GB y si en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (mlx-lm). En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU de consumo: cabe en equipos Apple con 24 GB o mas de memoria unificada. No hay soporte verificado para GPU NVIDIA consumer en esta build (el backend ROCm de TensorFold esta en pull requests abiertos y no se ha generado ningun token desde los checkpoints).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`). No se documenta soporte verificado para vLLM, llama.cpp, Ollama ni TGI en formato MLX; el autor publica una variante GGUF separada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QwQ-32B-lecore-mlx (este repo) | 32,76 B | 8.192 tok (config de referencia) | MLX safetensors, 12,99 GB | Apache 2.0 | Cuantizacion mixta guiada por KL; MMLU 77,2 % en subconjunto |
| Qwen/QwQ-32B (base) | 32,76 B | no disponible en esta ficha | safetensors bf16 | Apache 2.0 | Referencia de calidad: ppl WikiText-2 7,63 |
| QwQ-32B-lecore-GGUF (mismo autor) | 32,76 B | no disponible | GGUF, 32,96 GB | Apache 2.0 | Misma base, formato llama.cpp |
| MLX 3-bit uniforme (referencia de la model card) | 32,76 B | no disponible | MLX safetensors, 14,34 GB | Apache 2.0 | Mejor ppl que leCore (11,34 frente a 12,98) con mas tamano |

No se dispone de datos para comparar con alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: la perplejidad en WikiText-2 pasa de 7,63 (bf16) a 12,98, y en codigo Python de 3,42 a 4,70. La cuantizacion a 2 bits en 157 tensores lineales es agresiva y afecta especialmente a prosa general.
- Peor relacion calidad/tamano que el 3-bit uniforme de MLX en las metricas publicadas: ocupa 1,35 GB menos pero pierde 1,64 puntos de perplejidad en WikiText-2.
- Evaluacion limitada: MMLU se midio sobre un subconjunto (10 preguntas por materia) con ruido de ±2 a ±4 puntos; no hay GSM8K, HumanEval ni evaluaciones de seguridad.
- Ecosistema inmaduro: TensorFold (ROCm, MLX, MPS) esta en pull requests abiertos y, segun la propia model card, no se ha generado ningun token desde los checkpoints con ese motor. El modo "circuits" esta pendiente de bake y el fichero `model-qwencoin-circuits.safetensors` no tiene manifiesto asociado.
- Idioma: los metadatos declaran solo ingles; no hay validacion multilingue de esta build.
- Licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen/QwQ-32B; conviene revisar los terminos del modelo original. No se ha aplicado "abliteration", por lo que persisten los sesgos y comportamientos del base.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion a 2 bits en parte de las capas.
- Sesgos: no documentados en la informacion disponible; se aplican los del modelo base.
- La model card advierte de que la perplejidad de contexto corto no captura toda la calidad y recomienda validar las salidas en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Licencia del modelo base: https://huggingface.co/Qwen/QwQ-32B/blob/main/LICENSE
- Variante GGUF: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Variante gated-HRR: https://huggingface.co/staccs/QwQ-32B-lecore-hrr
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Repositorio QwenCoin: https://github.com/staccDOTsol/qwencoin
- Servicio de inferencia del autor: https://aichat.fyi
- Perfil de Hugging Face del autor: https://huggingface.co/staccs
- Perfil de GitHub del autor: https://github.com/staccDOTsol
