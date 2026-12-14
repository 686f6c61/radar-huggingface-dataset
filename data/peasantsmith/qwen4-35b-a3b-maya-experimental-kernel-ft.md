# peasantsmith/Qwen4-35B-A3B-Maya-Experimental-Kernel-FT

## Resumen

Qwen4-35B-A3B-Maya-Experimental-Kernel-FT es un fine-tune experimental publicado por el usuario peasantsmith sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye como un adaptador LoRA sin fusionar en formato safetensors y como un tronco GGUF cuantizado en UD-Q4_K_XL. El autor lo describe explicitamente como un volcado de respaldo temprano, sin evaluacion de benchmarks ni de tareas de programacion completada.

El modelo hereda la arquitectura MoE del base (35B parametros totales, aproximadamente 3B activos segun la nomenclatura A3B) y la licencia Apache 2.0. Su relevancia es limitada: se trata de un artefacto de investigacion no validado, orientado a experimentacion con kernels y no a despliegue en produccion. La distribucion GGUF no es autocontenida: requiere emparejar el shard 1 fine-tuneado con el shard 2 sin cambios del cuantizado UD-Q4_K_XL de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura A3B del modelo base; detalles no disponibles) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL; LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 2), safetensors (adaptador LoRA sin fusionar) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del fine-tune. Por la nomenclatura del modelo base (Qwen4-35B-A3B) se infiere una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, pero no se proporcionan datos sobre numero de capas, dimensiones, atencion ni composicion del dataset de entrenamiento.

El fine-tune se presenta como "experimental-kernel", lo que sugiere una especializacion en tareas relacionadas con kernels (probablemente CUDA/GPU), pero no se documenta el dataset, el metodo (SFT, RLHF, DPO) ni hiperparametros. Se publica un adaptador LoRA sin fusionar (3,72 GB) y un tronco GGUF derivado del layout per-tensor de Unsloth UD-Q4_K_XL. El autor menciona un drafter MTP opcional del modelo base para decodificacion especulativa, aunque no se especifica si el fine-tune lo modifica.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin evaluacion publicada en este fine-tune.
- Programacion y tareas de kernel: supuesta especializacion segun el nombre, pero el autor indica que no se han completado evaluaciones de coding.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion experimental sobre fine-tuning de kernels: el adaptador LoRA permite reproducir o continuar el entrenamiento sobre el base Qwen4-35B-A3B en entornos de investigacion, siempre que se disponga del modelo base completo.
- Evaluacion comparativa de tecnicas de cuantizacion: el par GGUF + LoRA permite estudiar el impacto de UD-Q4_K_XL frente a otras cuantizaciones en un modelo MoE de 35B.
- Pruebas de decodificacion especulativa con MTP: al incluir la opcion de emparejar el drafter MTP del base, sirve para experimentar con aceleracion de inferencia en arquitecturas MoE.
- Prototipado interno de pipelines de generacion de codigo: solo en entornos de desarrollo controlados y con verificacion manual, dado que no hay benchmarks.
- Benchmarking de infraestructura de inferencia (vLLM, llama.cpp): util como carga de trabajo MoE de 35B para medir throughput y latencia en distintas GPUs.
- Estudio de artefactos no autocontenidos: caso didactico sobre distribucion fragmentada de pesos GGUF y verificacion con SHA256SUMS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pesas no han completado evaluacion de benchmarks ni de tareas de programacion.

## Requisitos de hardware

- VRAM estimada para inferencia en UD-Q4_K_XL: aproximadamente 24,72 GB (shard 1) + 11,52 GB (shard 2 base) + 2,01 GB (drafter MTP opcional) = ~38 GB en disco; en VRAM depende de offload de capas y del runtime, pero el peso cuantizado total ronda los 36 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB o configuraciones multi-GPU consumer.
- GPU consumer: no cabe en una RTX 4090 (24 GB) sin offload parcial a CPU o cuantizaciones mas agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (soporte GGUF), Ollama (con importacion manual del GGUF), vLLM (requiere pesos en safetensors o conversion), TGI (requiere conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-35B-A3B-Maya-Experimental-Kernel-FT | 35B (~3B activos) | no disponible | Apache 2.0 | Fine-tune experimental sin evaluar |
| Qwen/Qwen4-35B-A3B (base) | 35B (~3B activos) | no disponible | Apache 2.0 | Modelo base oficial |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (~3B activos) | no disponible | Apache 2.0 | Cuantizaciones GGUF del base |

La comparativa se limita al ecosistema del propio modelo base, ya que no se dispone de datos de rendimiento del fine-tune ni de alternativas evaluadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no validado: el autor advierte que las pesas no han pasado benchmarks ni evaluacion de tareas de coding.
- Distribucion no autocontenida: el GGUF requiere el shard 2 del cuantizado UD-Q4_K_XL de Unsloth; no funciona de forma aislada.
- Riesgo de alucinacion y errores: sin evaluacion, no hay garantia de calidad en generacion de codigo ni en tareas de kernel.
- Idioma y contexto: no se documentan idiomas soportados ni longitud de contexto.
- Sesgos: no disponibles; se heredan los del modelo base, no documentados aqui.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental desaconseja su uso en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- Verificar integridad con SHA256SUMS.txt antes de usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-Maya-Experimental-Kernel-FT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard 2 base requerido: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00002-of-00002.gguf
- Drafter MTP opcional: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf
