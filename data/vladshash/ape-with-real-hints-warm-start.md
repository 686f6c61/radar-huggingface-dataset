# VladShash/ape-with-real-hints-warm-start

## Resumen

ape-with-real-hints-warm-start es un ajuste fino completo (full fine-tuning) del modelo formalmathatepfl/qwen3-4b-cpt, que a su vez deriva de la familia Qwen3 de Alibaba. Lo publica el usuario VladShash en Hugging Face y esta orientado a generacion de texto conversacional. El modelo resuelve, segun la nomenclatura de sus datasets de entrenamiento (sft_abstractor, sft_planner y sft_executor), un flujo de trabajo por etapas tipico de sistemas de agentes: abstraccion de la tarea, planificacion y ejecucion.

Con 4.022.468.096 parametros (unos 4 mil millones) y pesos en safetensors que ocupan 8,8 GB en el repositorio, se trata de un modelo de tamano medio que cabe en GPUs de consumo con cuantizacion. La informacion publicada es muy escasa: la model card esta generada automaticamente por el Trainer de Hugging Face y no incluye descripcion, datos de evaluacion ni resultados de benchmarks. El model-index declara cero resultados.

Es relevante ahora porque ejemplifica el patron de ajuste fino de Qwen3-4B para tareas de razonamiento estructurado en pipelines de agentes, aunque su caracter experimental (cero descargas, cero likes, licencia "other" sin detallar) lo situa como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B, segun tags) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun el tamano) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Modelo base | formalmathatepfl/qwen3-4b-cpt |
| Libreria | transformers |
| Tamano del repositorio | 8,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only con atencion causal estandar, aunque la model card no detalla configuracion de capas, cabezas ni dimension oculta. El ajuste se realizo con Llama Factory en modalidad full (todos los pesos actualizados, no LoRA), sobre 8 dispositivos en entrenamiento distribuido, con un batch total de 8, learning rate de 1e-05, optimizador AdamW fused, scheduler coseno con warmup del 5 % y 2 epocas.

Los datos de entrenamiento son tres conjuntos SFT: sft_abstractor, sft_planner y sft_executor. No se especifica numero de tokens, composicion, ni si hubo RLHF o DPO posterior. El nombre del modelo ("ape-with-real-hints-warm-start") sugiere un experimento de warm start con pistas reales en un esquema de agentes, pero no hay documentacion tecnica que lo confirme. No se declaran innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline text-generation).
- Razonamiento estructurado por etapas, inferido de los datasets de entrenamiento: abstraccion, planificacion y ejecucion.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: plausible por el diseno de los datasets, pero no documentado formalmente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. Si el modelo base Qwen3 las incorpora, no se confirma su preservacion tras el ajuste.

## Casos de uso

- Prototipado de pipelines de agentes: el modelo puede emplearse como ejecutor de un bucle abstractor-planner-executor en un entorno controlado de investigacion, dado que fue entrenado especificamente sobre esos tres conjuntos.
- Generacion de planes de tareas: gracias al dataset sft_planner, puede producir descomposiciones de objetivos en pasos, util para orquestadores internos.
- Ejecucion de subtareas en cadenas de razonamiento: el dataset sft_executor sugiere que el modelo esta ajustado para resolver pasos concretos emitidos por un planificador.
- Experimentacion academica sobre ajuste fino completo: sirve como referencia para comparar full fine-tuning frente a LoRA sobre Qwen3-4B en tareas de agentes.
- Generacion de texto conversacional en entornos de bajo requisito: con 4 mil millones de parametros puede desplegarse en una sola GPU de consumo para pruebas internas.
- Evaluacion de tecnicas de warm start: el nombre del modelo indica que puede usarse como punto de partida en estudios sobre inicializacion de ajustes finos.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada vacia:

| Benchmark | Resultado |
|---|---|
| ape-with-real-hints | sin resultados declarados |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica unos 10-12 GB.
- VRAM estimada en cuantizacion 8 bits: unos 4-5 GB de pesos, total en torno a 6-8 GB.
- VRAM estimada en cuantizacion 4 bits: unos 2-3 GB de pesos, total en torno a 4-6 GB.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas segun cuantizacion (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers (formato nativo safetensors); vLLM y TGI son compatibles con la arquitectura Qwen3, aunque no se han validado para este checkpoint; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ape-with-real-hints-warm-start | 4,02 B | no disponible | other | Hugging Face, 0 descargas |
| Qwen3-4B (base de referencia) | 4 B aprox. | no disponible en esta ficha | Apache 2.0 (familia Qwen3) | Amplia, muy usado |
| formalmathatepfl/qwen3-4b-cpt | 4 B aprox. | no disponible | no disponible | Hugging Face, checkpoint intermedio |

La comparacion con alternativas de la misma categoria (por ejemplo Llama 3.2 3B o Gemma 3 4B) no es posible con rigor porque no hay benchmarks publicados para este checkpoint. El modelo base Qwen3-4B es la referencia natural y cuenta con amplia validacion externa, mientras que este ajuste no aporta datos de evaluacion.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos, limitaciones ni datos de evaluacion.
- Licencia "other" sin texto adjunto: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar el modelo base.
- Cero descargas y cero likes: sin validacion por parte de la comunidad, riesgo alto de comportamiento no probado.
- Riesgo de alucinacion inherente a un modelo de 4 mil millones de parametros sin evaluacion publicada.
- Idiomas soportados no declarados; el comportamiento fuera del ingles (si el ajuste fue en ingles) es incierto.
- Longitud de contexto no documentada: no se debe asumir la ventana nativa de Qwen3 sin verificacion empirica.
- El ajuste full sobre tres datasets SFT puede haber degradado capacidades generales del modelo base (olvido catastrofico), y no hay benchmarks que lo descarten.
- No se publican pesos cuantizados ni recetas de despliegue; el uso en produccion requeriria validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/ape-with-real-hints-warm-start
- Modelo base: https://huggingface.co/formalmathatepfl/qwen3-4b-cpt
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Familia Qwen3 (referencia del backbone): https://huggingface.co/Qwen
