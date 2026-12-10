# richardyoung/Qwen3.5-4B-JSpace-heretic-MLX-4bit

## Resumen

Qwen3.5-4B-JSpace-heretic-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo richardyoung/Qwen3.5-4B-JSpace-heretic, a su vez una variante "heretic" (abliterated/decensored) del Qwen3.5-4B. Lo publica el usuario richardyoung en Hugging Face y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX. El modelo conserva la arquitectura del Qwen3.5-4B original (familia qwen3_5) con aproximadamente 4.200 millones de parametros totales, empaquetados en un repositorio de 2,4 GB gracias a la cuantizacion de 4 bits.

La relevancia de esta ficha es doble: por un lado, demuestra el flujo de trabajo tipico de cuantizacion MLX para llevar modelos de ~4B a equipos consumer con memoria unificada; por otro, la variante "heretic" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo base, lo que cambia radicalmente el perfil de seguridad y las consideraciones de uso en produccion.

La informacion publica disponible es muy limitada: la model card no aporta especificaciones de contexto, idiomas, datos de entrenamiento ni benchmarks. Esta ficha refleja exclusivamente lo que consta en los metadatos de Hugging Face y en la naturaleza conocida de la familia Qwen3.5, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia qwen3_5), cuantizado a 4 bits para MLX |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 2,4 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-11-05 |
| Ultima actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 4 bits en formato MLX del checkpoint richardyoung/Qwen3.5-4B-JSpace-heretic, que a su vez deriva del Qwen3.5-4B. La arquitectura subyacente es un transformer decoder-only de la familia qwen3_5, con aproximadamente 4,2 mil millones de parametros. La cuantizacion MLX agrupa pesos en bloques de 4 bits para reducir el uso de memoria y acelerar la inferencia en chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante memoria unificada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni las tecnicas de entrenamiento del modelo base. La etiqueta "heretic" indica que se ha aplicado un proceso de abliteration o decensoring sobre el modelo alineado, orientado a eliminar direcciones de activacion asociadas al rechazo de peticiones; no se documenta la metodologia exacta ni el impacto cuantificado sobre capacidades. La etiqueta "JSpace" no viene explicada en los metadatos disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredadas del Qwen3.5-4B base.
- Generacion de codigo y matematicas, segun las capacidades tipicas de la familia Qwen3.5 (no verificadas en esta variante).
- Modo "uncensored"/"decensored": el proceso heretic reduce o elimina los rechazos del modelo alineado, ampliando el rango de peticiones que atiende.
- Soporte de tool calling / function calling: no disponible (no documentado para esta variante).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon via MLX, con pesos ya cuantizados a 4 bits.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo conversacional de ~4B en un MacBook con memoria unificada usando MLX, sin depender de GPU dedicada ni de servicios en la nube, gracias a los 2,4 GB de pesos cuantizados.
- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo heretic frente al Qwen3.5-4B original para estudiar que tipo de peticiones deja de rechazar y con que calidad responde, en un entorno controlado.
- Generacion de texto creativo sin filtros: redaccion de ficcion, dialogos o guiones donde los rechazos del modelo alineado resultan un obstaculo, asumiendo la responsabilidad editorial del contenido.
- Experimentos de cuantizacion MLX: usar este checkpoint como referencia para medir la perdida de calidad de 4 bits frente al modelo en precision completa en tareas de generacion y razonamiento.
- Asistente personal offline: desplegar un chatbot local en un Mac para tareas de redaccion, resumen o lluvia de ideas sin enviar datos a terceros, aprovechando la inferencia en el dispositivo.
- Evaluacion de pipelines de inferencia Apple: probar integraciones con mlx-lm, herramientas de servidor local o apps nativas para medir latencia y throughput en hardware consumer de Apple.
- Base para fine-tuning ligero: partir de un modelo de 4B ya cuantizado como punto de comparacion en experimentos de adaptacion (LoRA/QLoRA) sobre hardware Apple, teniendo en cuenta que el acceso esta restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de perplexity, y tampoco se documenta la degradacion introducida por la cuantizacion de 4 bits ni por el proceso heretic.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan aproximadamente 2,4 GB en 4 bits; con overhead de contexto y KV cache, un uso realista se situa en torno a 3-4 GB de memoria unificada para contextos moderados.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En equipos con 8 GB de memoria unificada deberia caber con margen limitado; 16 GB o mas ofrece holgura.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada. No es directamente utilizable en GPUs NVIDIA/AMD sin reconvertir los pesos a otro formato.
- Opciones de despliegue: mlx-lm (libreria de referencia), mlx-community tools, servidores locales compatibles con MLX y apps nativas de macOS. Para GPUs no Apple habria que reconvertir a GGUF (llama.cpp/Ollama) o a safetensors estandar (vLLM/TGI), lo que no se distribuye en este repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen3.5-4B-JSpace-heretic-MLX-4bit (este) | ~4,2B | no disponible | 4-bit MLX | Apache 2.0 | Restringido (gated) |
| Qwen3.5-4B (base original) | ~4B | no disponible | completa / multiples | Apache 2.0 (segun familia) | no disponible |
| richardyoung/Qwen3.5-4B-JSpace-heretic (sin cuantizar) | ~4,2B | no disponible | completa | Apache 2.0 | no disponible |
| Otras variantes MLX 4-bit de la familia Qwen3.5 | ~4B | no disponible | 4-bit MLX | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes. La diferencia principal frente al modelo base es el proceso heretic (comportamiento sin rechazos) y la cuantizacion MLX (menor memoria, posible perdida de calidad).

## Limitaciones y advertencias

- Modelo "heretic"/abliterated: se ha eliminado o atenuado el comportamiento de rechazo, por lo que puede generar contenido que el modelo original bloquearia. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: inherente a un modelo de ~4B; la cuantizacion de 4 bits puede incrementar ligeramente los errores frente al modelo en precision completa.
- Perdida de calidad por cuantizacion: no se documenta la degradacion exacta de 4 bits MLX frente al checkpoint original.
- Idiomas y contexto no declarados: no se puede garantizar el soporte multilingue ni la ventana de contexto sin consultar el modelo base.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar; esto limita la reproducibilidad y el uso automatizado en pipelines.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el usuario.
- Formato exclusivo MLX: no es portable directamente a ecosistemas CUDA/ROCm sin conversion.
- Sin benchmarks ni model card detallada: no hay evidencia publicada de rendimiento, lo que desaconseja su uso en produccion sin evaluacion propia.
- Trazabilidad limitada: el proceso heretic y la etiqueta "JSpace" no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-JSpace-heretic-MLX-4bit
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Qwen3.5-4B-JSpace-heretic
- Referencia citada en tags (arXiv): arXiv:2611.17846
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm (inferencia y conversion): https://github.com/ml-explore/mlx-lm
