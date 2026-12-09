# richardyoung/Qwen3.5-4B-ARA-heretic-MLX-4bit

## Resumen

Qwen3.5-4B-ARA-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo richardyoung/Qwen3.5-4B-ARA-heretic, a su vez un derivado afinado de la familia Qwen3.5 de 4 mil millones de parametros. El autor, richardyoung, publica esta variante orientada a ejecucion local en hardware Apple Silicon mediante el framework MLX de Apple. El modelo conserva la arquitectura transformer de la familia Qwen3.5 y anade un proceso de "abliteration" o decensurado, que elimina las capas de rechazo alineadas para permitir respuestas sin filtros editoriales.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo de 4B con contexto de la familia Qwen3.5, una cuantizacion 4-bit optimizada para MLX y una licencia Apache 2.0. El repositorio ocupa 2,4 GB y cuenta con 4.205.751.296 parametros totales segun los pesos safetensors, lo que confirma que la cuantizacion no reduce el numero de parametros sino la precision de almacenamiento.

No obstante, el acceso esta restringido (gated) y el modelo presenta riesgos evidentes para produccion: al ser un modelo decensurado, carece de las salvaguardas habituales de la familia Qwen, y su uso comercial requiere evaluacion juridica y de seguridad previa. Las descargas son muy bajas (25) y no hay likes, lo que sugiere una adopcion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con 4.205.751.296 parametros. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El prefijo "ARA" y la etiqueta "heretic" indican que el modelo base paso por un proceso de abliteration: una tecnica que identifica y neutraliza las direcciones de activacion responsables del rechazo a ciertas peticiones, eliminando el comportamiento de censura sin reentrenar desde cero.

La variante aqui descrita aplica cuantizacion de 4 bits mediante MLX, el framework de Apple para inferencia en chips de la serie M. Esta cuantizacion reduce el peso del repositorio a 2,4 GB, lo que permite ejecucion en equipos con memoria unificada de 8 GB o superior. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3.5.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3.5, aunque no verificadas en esta cuantizacion concreta.
- Modo "uncensored": responde sin las capas de rechazo habituales gracias al proceso de abliteration.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparandolo con el modelo base alineado para analizar diferencias en tasas de cumplimiento y tipos de respuesta.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o dialogos que requieran explorar temas sensibles sin filtros, en entornos controlados y con revision humana posterior.
- Prototipado local en Apple Silicon: desarrolladores que quieran probar un modelo de 4B en un Mac con 8-16 GB de memoria unificada usando MLX, sin depender de GPU dedicada ni de servicios en la nube.
- Evaluacion de tecnicas de abliteration: comparar la calidad y coherencia de las respuestas del modelo decensurado frente al original para medir el coste de la eliminacion de salvaguardas.
- Experimentos de red teaming: generar respuestas adversarias para entrenar clasificadores de seguridad o probar sistemas de moderacion en pipelines de investigacion.
- Educacion e investigacion academica: estudiar el efecto de la cuantizacion 4-bit en MLX sobre la calidad de un modelo de 4B, midiendo degradacion en tareas de razonamiento y generacion.
- Generacion de datos sinteticos en dominios sensibles: crear datasets de entrenamiento para filtros de contenido, siempre con supervision y cumplimiento normativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,4 GB en 4-bit; la inferencia requiere aproximadamente 3-4 GB de memoria unificada o VRAM, segun la longitud de contexto.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. En GPU NVIDIA no es directamente compatible sin conversion a otro formato.
- Cabe en GPU consumer: si, en equipos Apple con 8 GB o mas de memoria unificada. En NVIDIA, una RTX 3060 de 12 GB o superior seria suficiente tras conversion.
- Opciones de despliegue: MLX (mlx-lm) es el runtime nativo. Para otros entornos habria que convertir los pesos a GGUF (llama.cpp, Ollama) o a safetensors estandar (vLLM, TGI), proceso no documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-ARA-heretic-MLX-4bit | 4.205.751.296 | no disponible | apache-2.0 | Gated, MLX | Cuantizado 4-bit, decensurado |
| Qwen3.5-4B (base) | ~4B | no disponible | apache-2.0 | Publico | Alineado, con salvaguardas |
| richardyoung/Qwen3.5-4B-ARA-heretic | ~4B | no disponible | apache-2.0 | Publico | Version sin cuantizar del mismo modelo |
| Llama 3.2 3B Instruct | 3.2B | 128K | Llama 3.2 | Publico | Alternativa alineada de tamano similar |

La comparativa con Llama 3.2 3B se ofrece como referencia de categoria (modelo denso de ~3-4B), aunque no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensurado: la abliteration elimina las capas de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal sin advertir. No apto para produccion sin moderacion externa.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion y el uso automatizado.
- Riesgo elevado de alucinacion: los modelos de 4B tienen menor fiabilidad factual que modelos mayores, y la cuantizacion 4-bit puede agravar este problema.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas distintos del ingles.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el caracter decensurado puede incumplir normativas de servicios digitales o de proteccion de menores en la UE; se requiere evaluacion legal.
- Compatibilidad limitada: al estar en formato MLX, no es directamente usable en vLLM, TGI o llama.cpp sin conversion.
- Adopcion muy baja (25 descargas, 0 likes): escasa validacion comunitaria y sin garantias de mantenimiento.
- Sin datos de benchmarks: no se puede comparar objetivamente su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-ARA-heretic-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/richardyoung/Qwen3.5-4B-ARA-heretic
- Paper de referencia (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
- Framework MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
