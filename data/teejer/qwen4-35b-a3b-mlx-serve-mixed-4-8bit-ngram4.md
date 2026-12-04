# teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4

## Resumen

Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4 es un reempaquetado de cuantizacion mixta del modelo Qwen4-35B-A3B, publicado por el usuario teejer en Hugging Face. Se trata de una variante optimizada para MLX (el framework de Apple para inferencia en silicio unificado) que reduce el peso del modelo base de 8 bits de ddalcu desde 59,9 GB hasta 34,8 GB, manteniendo el tronco de atencion, los expertos compartidos, los embeddings y el torre de vision a su precision original.

El modelo subyacente es un transformer de tipo MoE (mixture of experts) con 58.767.236.720 parametros totales y 3B de parametros activos por token, segun indica el nombre. La innovacion principal de este reempaquetado es la re-cuantizacion selectiva: los expertos enrutados (256 expertos por capa, 40 capas) pasan a 4 bits, y la tabla n-gram del PLE (product logit embedding) de la capa 1 se re-cuantiza de 8 bits a 4 bits con grupo 32, mientras el resto de tensores se copia byte a byte.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan ejecutar un modelo MoE de gran tamano con contexto largo en memoria unificada limitada. El autor reporta una mejora de velocidad de decodificacion de aproximadamente un 15% respecto al pack de 8 bits, y verificacion de que las tareas de recall critico producen salidas identicas byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla n-gram PLE y torre de vision |
| Parametros totales | 58.767.236.720 |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/8 bits: expertos enrutados 4-bit g64 affine, tabla n-gram 4-bit g32, resto 8-bit g64 o bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pack MLX, libreria mlx-serve) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas y 256 expertos enrutados por capa, mas expertos compartidos. Incluye un componente poco habitual: una tabla n-gram PLE en la capa 1 con 160.003.086 filas y 128 dimensiones, dividida en 16 partes por cabeza. Tambien incorpora hyper-connections y una torre de vision, lo que sugiere capacidades multimodales. El modelo base es Qwen4-35B-A3B, aunque no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El trabajo de teejer no entrena el modelo, sino que reempaqueta los pesos. Los expertos enrutados se re-cuantizan de 8 bits a 4 bits con grupo 64 y cuantizacion affine. La tabla n-gram se re-cuantiza de 8 bits g64 a 4 bits g32 usando `mx.quantize` simple, sin imatrix ni corpus de calibracion. El autor justifica la ausencia de imatrix con un analisis tecnico: los conteos de gather por fila se factorizan fuera de los ajustes affine por grupo, y la sensibilidad downstream por columna es plana dentro de los grupos de cuantizacion (p90/p10 ≈ 1,07), por lo que la cuantizacion affine min/max simple es el mejor ajuste posible en ese formato. El resto de tensores (atencion del tronco, expertos compartidos, hyper-connections, embeddings, torre de vision) se copian a la precision de origen, byte a byte.

## Capacidades

- Generacion de texto y razonamiento: modelo base Qwen4 con modo MoE que activa 3B parametros por token.
- Capacidades multimodales: incluye torre de vision, por lo que se espera soporte de entrada de imagenes (no confirmado en la informacion disponible).
- Contexto largo: el autor menciona que la rama de gather de la tabla n-gram es "gratis" en contexto largo, lo que sugiere uso con ventanas extensas.
- Recall de cadenas raras: validado con tareas de recall-heavy (cadenas verbatim, extraccion needle, identificadores inusuales, detalles de documentos largos).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el pack esta disenado para mlx-serve y ocupa 34,8 GB, lo que permite ejecutarlo en equipos con memoria unificada de 64 GB o superior. Adecuado para desarrolladores que quieren un MoE grande sin GPU dedicada.
- Procesamiento de documentos largos con recall critico: la validacion del autor demuestra salidas identicas byte a byte en extraccion needle y detalles de documentos largos, por lo que sirve para pipelines de extraccion de informacion donde la fidelidad literal importa.
- Prototipado de asistentes multimodales: la presencia de torre de vision permite experimentar con entrada de imagenes en local, aunque la informacion disponible no detalla el soporte exacto.
- Investigacion sobre cuantizacion mixta: el repo incluye `mixed-quant.json` con la procedencia y el script `build_mixed_pack.py`, lo que lo convierte en material de referencia para estudiar re-cuantizacion selectiva sin imatrix.
- Despliegue con contexto largo en memoria limitada: la tabla n-gram re-cuantizada a 4 bits reduce 8,4 GB respecto al pack hermano, lo que libera memoria para cache KV en ventanas extensas.
- Evaluacion comparativa de precisones: al existir un pack hermano con la tabla a 8 bits, permite comparar calidad y velocidad entre ambas configuraciones en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta dos metricas propias:

| Metrica | Resultado |
|---|---|
| Velocidad de decodificacion vs pack 8-bit | ~+15% en la misma maquina |
| Recall A/B vs pack 8-bit (10 tareas, temp 0) | Salidas identicas byte a byte en todas las tareas criticas de recall |
| Tamano del repo | 34,8 GB (fuente: 59,9 GB) |
| Tamano de tabla n-gram | 11,9 GB (fuente: 20,3 GB) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 34,8 GB solo para pesos, mas overhead de cache KV y buffers; se recomienda 64 GB de memoria unificada o mas en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max o superiores). No esta pensado para GPUs NVIDIA, ya que usa MLX.
- Cabe en consumer GPU: si, en equipos Apple con 64 GB o mas de memoria unificada. No aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-serve (verificado con version 26.12.1), incluyendo la rama `--ple-gpu` que repacka la tabla en un buffer GPU de 11,9 GB sin copia al cargar.
- Latencia y throughput: el autor reporta ~+15% de velocidad de decodificacion respecto al pack de 8 bits; no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4 | 58,7B totales, 3B activos | no disponible | Mixta 4/8 bits | no disponible | Hugging Face (0 descargas) |
| teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit | 58,7B totales, 3B activos | no disponible | Mixta 4/8 bits con tabla n-gram a 8 bits | no disponible | Hugging Face |
| ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit | 58,7B totales, 3B activos | no disponible | 8 bits | no disponible | Hugging Face |

El pack hermano mantiene la tabla n-gram a 8 bits y ocupa 8,4 GB mas. El pack de ddalcu es el origen en 8 bits con 59,9 GB. No se dispone de datos de benchmarks para comparar rendimiento entre ellos mas alla de la velocidad de decodificacion reportada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen4-35B-A3B y del pack de ddalcu.
- Idiomas no disponibles: no se especifica que lenguas soporta el modelo.
- Longitud de contexto no disponible: no se indica la ventana maxima, lo que dificulta planificar despliegues con contexto largo.
- Riesgo de alucinacion: inherente a los modelos generativos; la validacion del autor solo cubre tareas de recall, no razonamiento factual.
- Dependencia de MLX: el pack solo es utilizable con mlx-serve en Apple Silicon; no es portable a vLLM, llama.cpp ni TGI.
- Sin imatrix: la tabla n-gram se re-cuantiza con min/max affine simple, lo que puede degradar la calidad en distribuciones no uniformes, aunque el autor argumenta que la sensibilidad es plana.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria independiente.
- Fecha de creacion futura (2026-12-04): conviene verificar la integridad y procedencia del repo antes de usarlo en produccion.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit-ngram4
- Pack hermano: https://huggingface.co/teejer/Qwen4-35B-A3B-MLX-Serve-mixed-4-8bit
- Modelo base (8 bits): https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
