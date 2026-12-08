# textclf/Qwen3.5-397B-A17B-TQ-4bit

## Resumen

Qwen3.5-397B-A17B-TQ-4bit es una cuantizacion a 4 bits del modelo multimodal Qwen3.5-397B-A17B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantizacion la firma el usuario textclf y utiliza CQ, el esquema de cuantizacion de ThousandML, que no requiere datos de calibracion. El modelo base es un mixture of experts (MoE) multimodal con 397.000 millones de parametros totales y 17.000 millones activos por token, capaz de procesar entradas de imagen y texto.

La relevancia de esta version radica en que reduce el peso del modelo base hasta un repositorio de 216,6 GB, lo que permite servirlo con vLLM usando paralelismo de pipeline en varias GPU en lugar de requerir un nodo unico de memoria agregada. Ademas, incorpora soporte para fine-tuning con adaptadores GCMP (alternativa a LoRA de ThousandML) sobre la base congelada en 4 bits, y permite servir multiples adaptadores desde un unico servidor vLLM.

Nota importante: la cifra de parametros que muestra el Hub (7.808.206.832) corresponde a los tensores empaquetados de 4 bits, no al numero real de parametros del modelo. El modelo base tiene 397B totales y 17B activos. La licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal transformer (qwen3_5_moe) |
| Parametros totales | 397B (modelo base); 7.808.206.832 en safetensors del repo (tensores empaquetados 4-bit) |
| Parametros activos | 17B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit (sin calibracion); capas lineales y expertos enrutados en 4-bit; embeddings, norms, routers, capa de salida y encoder de vision en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, plugin CQ para vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 397B parametros totales y 17B activos por token, con un encoder de vision integrado que procesa entradas image-text-to-text. Esta version cuantizada mantiene en 16 bits los componentes sensibles (embeddings, capas de normalizacion, routers, capa de salida y encoder de vision) y aplica cuantizacion CQ de 4 bits a las capas lineales, incluidos todos los expertos enrutados. Tras la cuantizacion, cada matriz se verifica y aquellas cuyo error supera -22 dB (error cuadratico medio normalizado) se mantienen automaticamente en 16 bits.

CQ es un esquema de cuantizacion de ThousandML que no necesita datos de calibracion, lo que simplifica el proceso de conversion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El fine-tuning se realiza mediante adaptadores GCMP, que entrenan muchos menos parametros que LoRA manteniendo la base congelada en 4 bits; la herramienta Training Factory permite repartir las capas entre varias GPU con `--split-model` cuando el modelo no cabe en una sola.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text indica soporte de entrada de imagenes junto con texto.
- Procesamiento de lenguaje natural: generacion, resumen, respuesta a preguntas y conversacion multi-turno.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque son habituales en la familia Qwen; tratar como no verificado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub no esta relleno.
- Fine-tuning con adaptadores GCMP sobre la base cuantizada, con servicio de multiples adaptadores concurrentes desde un unico servidor vLLM.
- API compatible con OpenAI para integracion en aplicaciones existentes.

## Casos de uso

- Servicio de inferencia multimodal en produccion: el modelo puede recibir imagenes y texto y generar respuestas, adecuado para tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis de capturas. La cuantizacion 4-bit reduce el coste de memoria frente al modelo original.
- Despliegue en cluster multi-GPU: gracias al paralelismo de pipeline en vLLM (`--pipeline-parallel-size`), se puede repartir el modelo entre varias GPU, lo que permite servir un MoE de 397B en infraestructura con GPUs de 80 GB en lugar de requerir un nodo de memoria unificada.
- Personalizacion por dominio con GCMP: entrenar adaptadores sobre la base congelada en 4 bits para dominios concretos (legal, sanitario, atencion al cliente) y servirlos simultaneamente desde un unico endpoint, seleccionando el adaptador por nombre en cada peticion.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de imagen y texto, con la ventaja de que multiples adaptadores GCMP permiten atender distintos productos o marcas desde la misma instancia.
- Procesamiento de documentos con vision: extraccion y resumen de contenido a partir de imagenes o PDF renderizados, integrable mediante la API compatible con OpenAI.
- Experimentacion e investigacion: el esquema CQ sin calibracion y el soporte de adaptadores facilitan prototipar fine-tuning sobre un MoE grande sin disponer de un nodo de memoria enorme.
- Fine-tuning distribuido: con `--split-model` se puede entrenar sobre varias GPU aunque el modelo no quepa en una sola, util para equipos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo no cabe en una sola GPU; requiere despliegue multi-GPU con paralelismo de pipeline.
- El repositorio ocupa 216,6 GB, por lo que se necesita al menos esa capacidad de almacenamiento (mas margen para cache y adaptadores).
- VRAM estimada: no disponible de forma exacta; el peso en 4 bits ronda los 200 GB, a lo que se suma el overhead de KV cache y componentes en 16 bits.
- GPU recomendadas: no hay lista oficial en la informacion; por tamano, se requieren varias GPU de 80 GB (A100, H100) en configuracion de pipeline parallelism.
- GPU de consumo (RTX 4090, etc.): no viable; el modelo no cabe en una GPU consumer.
- Opciones de despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory), con `--quantization cq` y `--pipeline-parallel-size N`.
- Limitacion relevante: CQ soporta paralelismo de pipeline en vLLM pero no paralelismo de tensor.
- En Windows con WSL2 se debe anadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| textclf/Qwen3.5-397B-A17B-TQ-4bit | 397B / 17B | no disponible | Apache 2.0 | Cuantizacion CQ 4-bit, multimodal, requiere plugin CQ y pipeline parallelism |
| Qwen/Qwen3.5-397B-A17B | 397B / 17B | no disponible | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Alternativas de la familia Qwen de menor tamano | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- La cifra de parametros del Hub (7.808.206.832) no refleja el tamano real del modelo; corresponde a los tensores empaquetados en 4 bits. No confundir con un modelo de 7B.
- La cuantizacion 4-bit introduce perdida de precision; el autor mitiga las matrices con error superior a -22 dB manteniendolas en 16 bits, pero no se han publicado evaluaciones de degradacion.
- El modelo base es un MoE de 397B: el coste de despliegue es elevado y requiere varias GPU.
- CQ no soporta paralelismo de tensor en vLLM, solo de pipeline, lo que limita las estrategias de escalado.
- Los kernels nativos de ThousandML requieren una comprobacion de licencia (gratuita durante el acceso anticipado); Training Factory y sus componentes compilados tienen su propia licencia, distinta de Apache 2.0.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad.
- El modelo base y esta cuantizacion se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones del plugin y de los kernels de ThousandML para produccion.
- La fecha de creacion del repositorio (2026-08-26) y la de actualizacion (2026-12-06) indican un modelo reciente con pocas descargas (530) y un solo like; la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/textclf/Qwen3.5-397B-A17B-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de Training Factory: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
