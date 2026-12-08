# Xananthium/OLMoE-1B-7B-0924-INT8-W8A8

## Resumen

OLMoE-1B-7B-0924-INT8-W8A8 es una cuantizacion de 8 bits del modelo OLMoE-1B-7B-0924 de AI2 (Allen Institute for AI), publicada por el usuario Xananthium. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de 6.919 millones de parametros totales, de los cuales aproximadamente 1.300 millones se activan por token, lo que le permite operar con un coste computacional cercano a un modelo denso de 1B. Esta version concreta aplica cuantizacion INT8 con esquema W8A8 (pesos y activaciones en 8 bits) mediante la libreria compressed-tensors, reduciendo el peso del checkpoint a 7,1 GB.

La relevancia de este artefacto es fundamentalmente practica: permite ejecutar localmente un modelo MoE con contexto largo y licencia Apache 2.0 en hardware mas modesto que el checkpoint original en bf16. El autor lo publica como checkpoint "completo para inferencia local" orientado a evaluacion, aunque advierte explicitamente que este artefacto concreto no fue evaluado en la comparacion de precision del 2026-10-06 y que el informe adjunto describe otros checkpoints, no este.

Conviene subrayar que se trata de una publicacion de terceros con 40 descargas y sin validacion independiente; el modelo de referencia y la documentacion solida siguen estando en el repositorio original de AI2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 6.919.161.856 (~6,92B) |
| Parametros activos | ~1,3B por token (segun el modelo base; no verificado en este artefacto) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base declara 4096 tokens) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones en 8 bits), formato compressed-tensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0924 emplea una arquitectura transformer con capas de mezcla de expertos: 64 expertos por capa con enrutamiento top-k, de modo que cada token activa solo una fraccion de los parametros. Esta diseno desacopla la capacidad total del coste de inferencia, lo que explica que un checkpoint de ~6,9B de parametros pueda ejecutarse con el coste de un modelo de ~1,3B activos. El modelo base fue entrenado por AI2 con un corpus predominantemente en ingles y publicado con licencia Apache 2.0, incluyendo datos de entrenamiento y recetas abiertas.

Sobre el entrenamiento del artefacto cuantizado no hay informacion en la model card: no se detalla el calibrado, el conjunto de datos usado para las escalas de cuantizacion ni la metodologia de redondeo. La unica referencia tecnica es que se usa compressed-tensors con esquema W8A8, que cuantiza tanto pesos como activaciones a 8 bits enteros. No se documentan fases de RLHF, DPO ni decodificacion especulativa para esta version.

## Capacidades

- Generacion de texto en ingles con calidad cercana al modelo base, sujeta a la perdida de precision propia de la cuantizacion INT8.
- Razonamiento y conocimiento general heredados del modelo base OLMoE-1B-7B-0924.
- Generacion de codigo basica, limitada por el entrenamiento original del modelo base.
- Inferencia local en CPU y GPU con transformers y compressed-tensors, sin necesidad de GPU de gran memoria.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling, agentes o razonamiento multi-paso verificado para este artefacto.
- Capacidades multilingues limitadas al ingles segun la metadata del repositorio.
- No se documentan modos especiales (thinking, vision, audio) en este artefacto.

## Casos de uso

- Prototipado local en estaciones de trabajo sin GPU dedicada: el checkpoint de 7,1 GB en INT8 puede cargarse en memoria RAM de 16 GB y ejecutarse en CPU con transformers, lo que permite probar un MoE abierto sin infraestructura cloud.
- Evaluacion de degradacion por cuantizacion: util para comparar la salida de este W8A8 frente al bf16 original en tareas de generacion y medir la perdida de calidad antes de adoptar cuantizacion en produccion.
- Generacion de texto en ingles para tareas de resumen y reescritura en entornos con requisitos de soberania de datos, al no requerir enviar texto a APIs externas.
- Fines educativos y de investigacion sobre enrutamiento MoE: al ser un checkpoint completo y abierto, permite inspeccionar el comportamiento de los expertos y las activaciones cuantizadas.
- Relleno y autocompletado en herramientas de documentacion interna en ingles, con latencia aceptable en GPU consumer de 8-12 GB.
- Base para experimentos de ajuste fino con QLoRA sobre un modelo cuantizado, aprovechando la licencia Apache 2.0 para derivados.
- Despliegue en entornos air-gapped donde no se permite descargar modelos en tiempo de ejecucion y se prefiere un artefacto unico de menos de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este checkpoint no fue evaluado en la comparacion de precision del 2026-10-06 y que el informe adjunto (`results/precision-comparison.json`) describe otros checkpoints. Cualquier cifra de MMLU, HumanEval o GSM8K correspondiente al modelo base no debe atribuirse a este artefacto sin medicion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para el checkpoint INT8 mas overhead de activaciones y cache KV; con contexto largo la cache KV incrementa el consumo.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB) y A100/H100 para despliegues con concurrencia.
- Cabe en GPU consumer de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB) con margen ajustado; en 8 GB exactos puede requerir reducir el contexto.
- Opciones de despliegue: transformers con compressed-tensors (soporte nativo declarado); vLLM y TGI no estan confirmados para este formato en la informacion disponible; llama.cpp y Ollama requeririan una conversion a GGUF que no se publica en este repositorio.
- Latencia y throughput: no disponibles; no se aportan mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-0924-INT8-W8A8 (este) | ~6,92B | ~1,3B | no disponible | Apache 2.0 | Hugging Face, 40 descargas |
| allenai/OLMoE-1B-7B-0924 (base bf16) | ~6,92B | ~1,3B | 4096 tokens | Apache 2.0 | Hugging Face, oficial de AI2 |
| Qwen1.5-MoE-A2.7B | ~14,3B | ~2,7B | 32K tokens | Apache 2.0 | Hugging Face |
| Mixtral-8x7B | ~46,7B | ~12,9B | 32K tokens | Apache 2.0 | Hugging Face |

La comparativa de rendimiento entre estos modelos no esta disponible para este artefacto; las cifras publicadas del modelo base no son trasladables sin medicion.

## Limitaciones y advertencias

- La model card advierte que este checkpoint no fue evaluado en la comparacion de precision y que el informe adjunto se refiere a otros artefactos; no hay garantia documentada de la calidad INT8 frente al bf16.
- Publicacion de terceros con 40 descargas y sin likes: no hay validacion independiente de la integridad del checkpoint ni de las escalas de cuantizacion.
- Idioma limitado al ingles segun la metadata; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y de degradacion adicional por cuantizacion W8A8, especialmente en tareas de matematicas y codigo sensible a la precision numerica.
- Sesgos heredados del corpus de entrenamiento del modelo base, no documentados en esta ficha.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de AI2 y citar correctamente la autoria original.
- Para produccion se recomienda partir del checkpoint oficial de AI2 y cuantizar con un pipeline propio y validado, en lugar de depender de un artefacto de terceros sin evaluacion.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/Xananthium/OLMoE-1B-7B-0924-INT8-W8A8
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Informe de comparacion de precision citado: `results/precision-comparison.json` dentro del repositorio del artefacto
- Paper y blog de OLMoE (AI2): no disponible en la informacion proporcionada
