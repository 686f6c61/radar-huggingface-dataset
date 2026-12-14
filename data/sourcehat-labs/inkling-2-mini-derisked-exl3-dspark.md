# SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-DSpark

## Resumen

Inkling-2-Mini-Derisked-EXL3-DSpark es una conversión cuantizada en formato EXL3 del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, a su vez derivado de Inkling 2 Mini de Thinking Machines. El checkpoint resultante emplea una mezcla de expertos enrutados (MoE) cuantizados a 8,0 bits por peso (bpw) en las capas 0-19 y 22-23, y a 4,0 bpw en las capas 20-21, conservando la cabeza de salida original en BF16. El autor de la conversión es SourceHat-Labs, que publica el paquete bajo licencia Apache 2.0.

El modelo se distribuye como un checkpoint solo de pesos (weight-only) de 27,7 GB de repositorio, con un payload tensorial de 27.346.940.928 bytes a 8,291218 bpw efectivos, más 327.863.072 bytes correspondientes al borrador DSpark nativo en INT8. No se ha realizado entrenamiento adicional durante la conversión: el origen ya estaba empaquetado en NVFP4 y MXFP8 mixtos.

Su relevancia radica en que ofrece una versión compacta de un modelo MoE con capacidades de visión y decodificación especulativa nativa (DSpark), pensada para servir dos peticiones activas en GPUs de 48 GiB y cuatro en GPUs de 64 GiB. El principal caveat es que requiere un runtime específico consciente de Inkling; ni Transformers estándar ni ExLlamaV3 cargan este paquete directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con decodificador de tres pasadas fijo; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (8,0 bpw en expertos enrutados de capas 0-19 y 22-23; 4,0 bpw en capas 20-21); cabeza de salida en BF16; borrador DSpark en INT8 nativo; origen en NVFP4 y MXFP8 mixtos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy del modelo original) |
| Formato de pesos | safetensors (EXL3, weight-only) |

## Arquitectura y entrenamiento

El modelo es un MoE cuantizado en EXL3, derivado de un checkpoint original ya empaquetado en NVFP4 y MXFP8 mixtos. La conversión a EXL3 no implicó entrenamiento adicional: se trata exclusivamente de una recuantización de pesos con una asignación de bits por capa no uniforme (8,0 bpw en la mayoría de capas de expertos enrutados y 4,0 bpw en las capas 20-21), manteniendo la cabeza de salida en BF16. El paquete incluye además el borrador DSpark nativo en INT8, que habilita decodificación especulativa.

La arquitectura subyacente emplea un decodificador de tres pasadas fijo ("fixed three-pass decoder"), lo que exige un runtime consciente de Inkling para ejecutar correctamente el grafo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones adicionales más allá de la decodificación especulativa DSpark y el soporte de visión mencionado en la model card.

## Capacidades

- Generación de texto y razonamiento: el modelo es un derivado de Inkling 2 Mini, orientado a tareas de lenguaje general, aunque no se detallan capacidades específicas en la información disponible.
- Visión: la model card indica que el runtime debe soportar visión, por lo que el modelo incorpora capacidad multimodal de imagen.
- Decodificación especulativa: incluye el borrador DSpark nativo en INT8 para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio está vacío.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en producción: el modelo puede atender peticiones que combinen texto e imagen gracias a su soporte de visión, con un objetivo de servicio de dos peticiones activas en GPUs de 48 GiB o cuatro en GPUs de 64 GiB, lo que encaja en despliegues con presupuesto de memoria acotado.
- Aceleración de generación con decodificación especulativa: el borrador DSpark en INT8 incluido en el paquete permite reducir la latencia por token en cargas de generación autoregresiva, adecuado para aplicaciones interactivas donde el tiempo de respuesta es crítico.
- Evaluación comparativa de cuantizaciones: al ser una conversión EXL3 de un checkpoint NVFP4/MXFP8, resulta útil para medir la degradación de calidad frente al modelo base en tareas de razonamiento y visión.
- Despliegue en clústeres con GPUs de 48-64 GiB: el tamaño de pesos (27,7 GB de payload tensorial) permite servir el modelo en A100 80GB, H100 o GPUs de 48 GiB con margen para el contexto y el borrador, siempre que se use un runtime compatible con Inkling.
- Investigación sobre arquitecturas MoE con decodificador de tres pasadas: el checkpoint sirve como material de estudio para analizar el comportamiento de un MoE con asignación de bits no uniforme por capa.
- Integración en pipelines de evaluación de modelos cuantizados: permite validar herramientas de cuantización EXL3 y comparar métricas de perplejidad o exactitud frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload tensorial del modelo es de 27,7 GB (27.346.940.928 bytes) más 327.863.072 bytes del borrador DSpark; la VRAM real debe añadir el contexto KV y las activaciones, y no se han publicado mediciones de memoria CUDA.
- GPU recomendadas: el autor indica objetivos de servicio de dos peticiones activas en GPUs de 48 GiB y cuatro en GPUs de 64 GiB, lo que apunta a A100 80GB, H100 80GB o GPUs profesionales de 48 GiB.
- ¿Cabe en GPU de consumo? No disponible; con 27,7 GB de pesos, no cabe en GPUs de 24 GB sin offloading, y no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: requiere un runtime consciente de Inkling para el decodificador de tres pasadas, los expertos EXL3, la visión y el DSpark nativo. Transformers estándar y ExLlamaV3 no cargan este paquete directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que las mediciones de servicio y evaluación están separadas del lanzamiento de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-EXL3-DSpark | no disponible | no disponible | EXL3 (8,0/4,0 bpw) + DSpark INT8 | Apache 2.0 | Hugging Face (SourceHat-Labs) |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | NVFP4 y MXFP8 mixtos | Apache 2.0 (según origen) | Hugging Face |
| Inkling 2 Mini (thinkingmachines) | no disponible | no disponible | BF16 (original) | Apache 2.0 + AUP | Hugging Face |

La comparativa se limita a la familia Inkling, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. La diferencia principal entre las tres variantes es el formato de pesos y el nivel de cuantización, no la arquitectura.

## Limitaciones y advertencias

- Requiere un runtime específico consciente de Inkling; ni Transformers estándar ni ExLlamaV3 cargan el paquete directamente, lo que limita su portabilidad.
- Es un checkpoint weight-only: no incluye el runtime necesario para ejecutar el decodificador de tres pasadas, los expertos EXL3, la visión ni el DSpark nativo.
- Los datos de tamaño de pesos no equivalen a mediciones de memoria CUDA; la VRAM real en producción puede ser mayor.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- No se han publicado benchmarks ni mediciones de servicio, por lo que el rendimiento real frente al modelo base es desconocido.
- La licencia Apache 2.0 del paquete convive con la Model Acceptable Use Policy del modelo original de Thinking Machines, que puede imponer restricciones adicionales de uso.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-Derisked-EXL3-DSpark
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
