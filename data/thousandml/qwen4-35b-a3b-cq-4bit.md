# thousandml/Qwen4-35B-A3B-CQ-4bit

## Resumen

Qwen4-35B-A3B-CQ-4bit es una cuantizacion a 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen y distribuido en este formato por thousandml mediante su tecnica propietaria CQ (quantization sin datos de calibracion). El modelo base es un mixture of experts (MoE) multimodal con 35B parametros nominales (3B activos por token) y una tabla de embeddings n-gram de 20B parametros adicionales. Esta version cuantizada ocupa aproximadamente 61 GB en disco y unos 22 GB de VRAM en inferencia, lo que la hace desplegable en una unica GPU de 48 GB como una A40.

La relevancia de esta ficha radica en que permite ejecutar y ajustar finamente un modelo MoE multimodal de gran tamano en hardware de gama profesional, sin necesidad de calibracion previa, gracias al esquema CQ de thousandml y a sus kernels nativos compilados. El checkpoint mantiene en 16 bits las capas de normalizacion, los routers, los embeddings principales, la capa de salida y el codificador de vision, mientras que las capas lineales y los expertos enrutados se cuantizan a 4 bits.

El modelo esta pensado para experimentacion, ajuste fino con adaptadores GCMP y despliegue en entornos controlados. La tabla n-gram de 20B permanece en 16 bits y reside en RAM del sistema (unos 38 GiB), por lo que se requieren al menos 64 GB de memoria del sistema. La licencia de los pesos es Apache 2.0, aunque las herramientas de thousandml (Training Factory, kernels CQ y GCMP) tienen su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal con tabla de embeddings n-gram |
| Parametros totales | 21.645.255.315 (segun safetensors del checkpoint cuantizado); el modelo base declara 35B nominales con 3B activos |
| Parametros activos | 3B por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (capas lineales y expertos enrutados); 16-bit para normas, routers, embeddings principales, capa de salida y codificador de vision; tabla n-gram en 16-bit en esta version |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); Training Factory y componentes CQ/GCMP bajo licencia propia de thousandml |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con capacidades multimodales (incluye un codificador de vision). Cuenta con 35B parametros nominales de los cuales 3B se activan por token, mas una tabla de embeddings n-gram de 20B parametros que, segun la model card, se mantiene en RAM del sistema igual que hace Transformers, y no en la GPU. Esta tabla aporta informacion de contexto estadistico de n-gramas al proceso de generacion.

La cuantizacion CQ de thousandml no requiere datos de calibracion. Tras cuantizar cada matriz, se verifica su error: cualquier matriz cuyo error normalizado de error cuadratico medio supere -22 dB se mantiene automaticamente en 16 bits y se carga asi. Esta verificacion por matriz es una innovacion destacable frente a esquemas de cuantizacion estaticos que aplican el mismo formato a todas las capas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo "piensa antes de responder" y la respuesta incluye el razonamiento previo a la respuesta final (etiquetas think), por lo que conviene reservar suficientes tokens de salida.
- Capacidades multimodales: incluye codificador de vision en 16 bits, lo que sugiere soporte de entrada de imagenes (no se detalla en la model card).
- Generacion de codigo: la model card muestra ejemplos de peticiones de funciones en Python.
- Ajuste fino con adaptadores GCMP sobre la base cuantizada a 4 bits, manteniendo la base congelada.
- Despliegue con endpoint compatible con OpenAI a traves de `serve_cq_hf.py`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos MoE multimodales en una sola GPU: gracias a los ~22 GB de VRAM en inferencia, se puede probar un MoE de 35B nominales en una A40 de 48 GB sin infraestructura multi-GPU.
- Ajuste fino de dominio con adaptadores GCMP: la base permanece congelada en CQ 4-bit y solo entrena el adaptador, lo que permite adaptar el modelo a un corpus JSONL propio (texto plano o mensajes de chat) en un unico equipo.
- Prototipado de asistentes conversacionales con razonamiento: el modelo genera razonamiento previo a la respuesta, util para tareas de analisis o explicacion donde interesa el proceso, no solo el resultado.
- Generacion de codigo asistida: la model card incluye ejemplos de generacion de funciones Python; el modelo puede integrarse en un endpoint OpenAI-compatible para pruebas de generacion de codigo.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran comparar el esquema CQ 4-bit frente a otras cuantizaciones sobre el mismo modelo base.
- Despliegue en entornos con RAM abundante y GPU unica: escenarios donde se dispone de 64 GB o mas de RAM del sistema y una GPU de 48 GB, como laboratorios o estaciones de trabajo de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB de GPU para el modelo (excluyendo la tabla n-gram).
- RAM del sistema: al menos 64 GB, ya que la tabla n-gram de 20B en 16 bits ocupa unos 38 GiB en RAM.
- GPU probada por el autor: una A40 de 48 GB, suficiente para cuantizar, servir, ajustar finamente y servir el adaptador resultante.
- GPU recomendadas: A40 (48 GB) validada por el autor; cualquier GPU con 24 GB o mas de VRAM podria ser suficiente para la parte del modelo en GPU, aunque no esta confirmado en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; con ~22 GB de VRAM para el modelo, una RTX 4090 de 24 GB podria ser justa y no esta validada por el autor.
- Opciones de despliegue: `serve_cq_hf.py` de Training Factory (endpoint compatible con OpenAI, una peticion a la vez, no para produccion); imagen Docker `thousandml/cq:4bit-hf`; vLLM no probado aun con el plugin CQ para Qwen4.
- Latencia y throughput: no disponibles; el autor indica que el ajuste fino tarda unos 15 segundos por ejemplo en una A40 por las consultas a la tabla n-gram en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CQ-4bit | 35B nominales (3B activos) + 20B n-gram; checkpoint de 21,6B en safetensors | no disponible | Apache 2.0 (pesos) | Hugging Face, requiere Training Factory y licencia de kernels |
| Qwen4-35B-A3B (base) | 35B nominales (3B activos) + 20B n-gram | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones 4-bit del mismo base | no disponible | no disponible | depende del autor | no disponible |

No se dispone de datos de rendimiento comparativo con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint cuantizado declara 21,6B parametros en safetensors, inferior a los 35B nominales del modelo base; conviene verificar la equivalencia funcional con el original.
- La tabla n-gram de 20B en 16 bits domina el tamano del checkpoint y exige al menos 64 GB de RAM del sistema; una version con esa tabla en CQ 4-bit esta planificada pero no disponible.
- El servidor `serve_cq_hf.py` procesa una peticion a la vez y no esta pensado para trafico de produccion.
- vLLM no esta probado con el plugin CQ para Qwen4; la version de Transformers requerida (5.26 o superior) entra en conflicto con la que fija el instalador de Training Factory para vLLM.
- Los kernels nativos compilados requieren una verificacion de licencia de ThousandML (gratuita durante el acceso anticipado); no es software completamente abierto.
- `--split-model` (reparto entre varias GPU) no soporta la tabla n-gram en RAM, por lo que de momento solo se puede usar una GPU.
- El ajuste fino es lento (~15 s por ejemplo en A40) por las consultas a la tabla n-gram en CPU.
- El tokenizer es codigo personalizado y requiere `tiktoken` y `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 cubre los pesos, pero Training Factory, los kernels CQ y GCMP tienen su propia licencia; revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen4-35B-A3B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
