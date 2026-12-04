# rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-3bit

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-3bit es una conversion cuantizada del modelo multimodal Nemotron 3.5 Super VL de NVIDIA, publicada por el usuario rapid-mlx para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un transformer de tipo Mixture of Experts (arquitectura `nemotron_h`) con 120.668.692.480 parametros totales y 12B parametros activos por token, disenado para generacion de texto, razonamiento y tool calling. Esta version concreta es solo texto: se han eliminado el torre de vision, el proyector de imagenes y la cabeza MTP no utilizada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 120B parametros en un Mac con 64 GB de memoria unificada gracias a una cuantizacion mixta agresiva (2, 3, 4 y 8 bits segun el modulo), con un pico medido del allocator MLX de 45,903 GB para 1.024 tokens de prompt mas 64 tokens generados. Es, por tanto, una opcion practica para desarrolladores que trabajan en Apple Silicon y necesitan un modelo grande de razonamiento sin acceso a GPUs de datacenter.

El modelo declara una longitud de contexto de 1.048.576 tokens, aunque el propio autor advierte que la ventana completa no cabe en la memoria recomendada. La licencia es OpenMDW 1.1, heredada del modelo original de NVIDIA. El repo ocupa 42,8 GB y acumula 469 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (`nemotron_h`) |
| Parametros totales | 120.668.692.480 (120,7B) |
| Parametros activos | 12B (A12B) |
| Longitud de contexto | 1.048.576 tokens declarados (no garantizado que quepa en memoria recomendada) |
| Tipos de cuantizacion | Mixta afín: 26 capas MoE interiores a 2-bit/group-128, 14 capas MoE de frontera a 3-bit/group-128, proyecciones elegibles a 4-bit/group-64, embeddings a 8-bit/group-64; cabeza de salida, routers y proyecciones latentes en precision del checkpoint |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con arquitectura `nemotron_h`, 120,7B parametros totales y 12B activos por token, lo que implica un ratio de activacion de aproximadamente el 10%. La conversion mantiene la configuracion `nemotron_h` y activa un adaptador de precision revisado por Rapid-MLX, de modo que los cargadores estandar de MLX no aplican ese adaptador y solo Rapid-MLX 0.16.2 o superior esta validado para esta conversion.

La cuantizacion es mixta y por modulo: las 26 capas MoE interiores usan 2 bits con grupo de 128, las 14 capas MoE de frontera usan 3 bits con grupo de 128, las proyecciones elegibles restantes usan 4 bits con grupo de 64 y los embeddings usan 8 bits con grupo de 64. La cabeza de salida, los routers y las proyecciones latentes conservan la precision del checkpoint original. El autor indica que la configuracion por modulo es la fuente autoritativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el modelo conserva el tokenizador y la plantilla de chat originales, incluyendo el modo de razonamiento con etiquetas think.
- Tool calling en formato XML: segun la model card, el razonamiento y el tool calling XML usan el tokenizador y la plantilla de chat originales.
- Conversaciones multi-turno: soporta el formato conversacional del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no disponible en esta conversion; la torre de vision y el proyector de imagenes se han omitido deliberadamente.
- Decodificacion especulativa MTP: no habilitada en esta conversion.
- Razonamiento multi-paso y uso como agente: heredado del modelo base, aunque no se detalla en la model card de la conversion.

## Casos de uso

- Asistente de razonamiento local en Mac: un desarrollador con un Mac de 64 GB de memoria unificada puede servir el modelo con Rapid-MLX y usarlo para tareas de razonamiento complejo sin depender de la nube, empezando con contextos de 1K tokens para no agotar la memoria.
- Tool calling en pipelines de automatizacion: gracias al soporte de tool calling en XML con la plantilla original, el modelo puede integrarse en flujos que requieran invocar funciones externas, como consultas a APIs o ejecucion de comandos, en un entorno local.
- Prototipado de agentes multi-paso: el modelo puede usarse para experimentar con cadenas de razonamiento y llamadas a herramientas en un portatil o estacion de trabajo Apple, reduciendo el coste frente a instancias GPU en cloud.
- Generacion y revision de codigo en local: aunque no se detallan benchmarks de codigo, el modelo base esta orientado a generacion de texto y razonamiento; puede emplearse para explicar fragmentos, redactar documentacion tecnica o proponer refactorizaciones en un entorno sin conexion.
- Procesamiento de documentos largos con contexto extendido: para casos donde el prompt no supere la memoria disponible, el modelo puede manejar ventanas de contexto amplias (hasta 1M tokens declarados) en tareas de resumen o extraccion de informacion, siempre ajustando el tamano del prompt al presupuesto de memoria.
- Evaluacion e investigacion de cuantizacion: el artefacto es util para investigadores que quieran medir el impacto de una cuantizacion mixta agresiva (2-8 bits) en un MoE de 120B sobre calidad de razonamiento y tool calling en Apple Silicon.
- Chat conversacional con memoria de contexto: para asistentes que necesiten recordar conversaciones largas, el modelo puede mantener contexto multi-turno, aunque el autor recomienda empezar con 1K tokens y dejar memoria libre para macOS y otras aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido es de memoria: pico del allocator MLX de 45,903 GB para 1.024 tokens de prompt mas 64 tokens generados, con fragmentos de prefill de 256 tokens, medido en un M3 Ultra con 256 GiB. No se han publicado datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 42,764 GB de artefacto; pico medido de 45,903 GB para contextos cortos. El autor recomienda 64 GB de memoria unificada para contextos cortos.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se hicieron en un M3 Ultra con 256 GiB. No se ha probado en un Mac fisico de 64 GB.
- Cabe en consumer GPU: si, en Mac con 64 GB de memoria unificada, segun el autor, aunque no se ha validado en hardware fisico de 64 GB.
- Opciones de despliegue: Rapid-MLX 0.16.2 o superior (unico cargador validado); los cargadores estandar de MLX no aplican el adaptador de precision necesario. Instalacion mediante `curl -fsSL https://rapidmlx.com/install.sh | bash` y servicio con `rapid-mlx serve rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-3bit`.
- Latencia y throughput: no disponibles.
- Recomendacion de uso: empezar con contexto de 1K tokens y dejar memoria libre para macOS y otras aplicaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-3bit (este) | 120,7B totales / 12B activos | 1.048.576 declarados | Mixta 2-8 bits | OpenMDW 1.1 | Hugging Face, MLX |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120,7B totales / 12B activos | no disponible | BF16 | OpenMDW 1.1 | Hugging Face |
| Otros modelos de 120B-A12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Esta conversion es solo texto: no procesa imagenes, a pesar de que el modelo base es multimodal (VL).
- La decodificacion especulativa MTP no esta habilitada.
- Solo Rapid-MLX 0.16.2 o superior esta validado; los cargadores estandar de MLX no aplican el adaptador de precision y pueden producir resultados incorrectos.
- El contexto declarado de 1.048.576 tokens no garantiza que la ventana completa quepa en la memoria recomendada de 64 GB.
- Las mediciones de memoria se realizaron en un M3 Ultra de 256 GiB; no se ha probado en un Mac fisico de 64 GB, por lo que el rendimiento en ese hardware es incierto.
- La cuantizacion agresiva (2 bits en 26 capas MoE) puede degradar la calidad de razonamiento y tool calling respecto al modelo BF16; no se han publicado evaluaciones comparativas.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- La licencia OpenMDW 1.1 es una licencia "other"; se debe revisar el texto completo en el enlace proporcionado antes de uso comercial.
- El modelo tiene 0 likes y 469 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Instalador Rapid-MLX: https://rapidmlx.com/install.sh
