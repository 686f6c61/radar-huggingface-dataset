# Pilcothink/Qwen4-35B-A3B-int4-AutoRound

## Resumen

Qwen4-35B-A3B-int4-AutoRound es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion la ha realizado el usuario Pilcothink sobre una unica GPU Intel Arc Pro B70 de 32 GB usando el framework Intel AutoRound, con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) simetrico y tamano de grupo 128.

El checkpoint pesa 62,8 GB en el repositorio y contiene 26.942.564.755 parametros reales en safetensors, cifra que diverge del nombre comercial "35B" del modelo base (probablemente por como se contabilizan los parametros del enrutador y los expertos compartidos en la arquitectura MoE). El modelo esta pensado para servir con vLLM sobre hardware Intel XPU o NVIDIA CUDA, con soporte de KV cache en FP8, prefix caching y chunked prefill.

La relevancia de esta ficha es doble: por un lado documenta una via practica de cuantizacion de un MoE grande en una GPU de consumo profesional Intel; por otro, permite evaluar el coste de la cuantizacion int4 frente al modelo original. No obstante, la model card no incluye resultados de evaluacion (las tablas de benchmarks estan vacias y marcadas como "pending"), por lo que el impacto real de la cuantizacion en calidad y velocidad no puede verificarse con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, tipo qwen4_moe |
| Parametros totales | 26.942.564.755 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio (configurable) |
| Tipos de cuantizacion | W4A16, simetrica, group size 128, empaquetado AutoRound GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT4 empaquetado AutoRound) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada image-text-to-text. La model card de la cuantizacion no detalla la arquitectura interna (numero de expertos, dimension oculta, mecanismo de atencion) ni los datos de entrenamiento del modelo base; esa informacion corresponde a la model card original de Qwen/Qwen4-35B-A3B, que no forma parte de la informacion proporcionada en esta busqueda. La referencia al tag `qwen4_moe` y a la pipeline `image-text-to-text` confirma que se trata de un MoE con torre de vision.

La innovacion tecnica documentada en esta ficha es la propia cuantizacion. Se ha aplicado Intel AutoRound, un metodo de cuantizacion post-entrenamiento basado en ajuste de redondeo (rounding) que minimiza el error de reconstruccion capa a capa. El resultado es un checkpoint W4A16 con group size 128 y empaquetado compatible con GPTQ, generado en una sola Intel Arc Pro B70 con PyTorch XPU. La model card menciona ademas dos mecanismos de serving relevantes: una tabla n-gram (engram) que puede mantenerse mapeada en disco y de la que el motor recoge solo las filas solicitadas, y soporte de decodificacion especulativa MTP (multi-token prediction) con 3 tokens especulativos, aunque este ultimo esta pendiente de validacion sobre B70. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Razonamiento multi-paso mediante decodificacion especulativa MTP (soporte declarado, pendiente de validacion en B70).
- Serving con vLLM: prefix caching, chunked prefill, KV cache en FP8 y carga lazy de safetensors.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (la ficha no lista idiomas).

## Casos de uso

- Servicio de inferencia multimodal en hardware Intel: el modelo puede desplegarse con vLLM sobre una unica Intel Arc Pro B70 de 32 GB, lo que permite montar un endpoint image-text-to-text en estaciones de trabajo con GPUs Intel profesionales sin depender de NVIDIA.
- Procesamiento de documentos con imagenes: al aceptar entradas image-text-to-text, puede usarse para extraer informacion de capturas, formularios escaneados o diagramas combinados con instrucciones textuales, aprovechando la ventana de 32.768 tokens para incluir varias imagenes y contexto en una misma peticion.
- Prototipado de asistentes multimodales en local: con cuantizacion int4 y 62,8 GB de pesos, el checkpoint es viable en entornos con una sola GPU de 32 GB, lo que facilita pruebas de concepto de asistentes que describen o razonan sobre imagenes sin infraestructura en la nube.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir la degradacion de un MoE multimodal al pasar de BF16 a W4A16 con AutoRound, replicando el conjunto de tareas MMLU, GSM8K, ARC-Challenge, BoolQ, HellaSwag, PIQA y WinoGrande propuesto en la model card.
- Serving de alto contexto con KV cache FP8: el ejemplo de despliegue configura 32.768 tokens de contexto y 2 GB de KV cache en FP8, adecuado para conversaciones multi-turno largas o analisis de documentos extensos en produccion.
- Despliegue en clústeres CUDA con tensor parallelism: la model card contempla una configuracion de 2 x NVIDIA GeForce RTX 3090 Ti en TP2, lo que permite reutilizar GPUs de consumo para servir el modelo cuantizado.
- Investigacion sobre decodificacion especulativa: el soporte MTP con 3 tokens especulativos permite experimentar con aceleracion de generacion en modelos MoE cuantizados, una vez validado en el hardware objetivo.

## Benchmarks y rendimiento

La model card incluye tablas de evaluacion para MMLU (con desglose por categorias Humanities, Other, Social Sciences y STEM), GSM8K (exact match flexible y estricto), ARC-Challenge, BoolQ, HellaSwag, PIQA y WinoGrande, comparando el modelo original con el cuantizado. Sin embargo, todas las celdas de resultados estan vacias y la propia ficha indica que "Evaluation results are pending". Tampoco hay datos de velocidad de inferencia: la tabla de prefill y generacion para Intel Arc Pro B70 (TP1) y 2 x RTX 3090 Ti (TP2) esta igualmente sin rellenar.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en int4 ocupan aproximadamente 13,5 GB (26,94 mil millones de parametros a 4 bits), aunque el repositorio completo pesa 62,8 GB, probablemente por incluir pesos sin cuantizar o metadatos adicionales. En la practica, el ejemplo de servicio reserva 2 GB para KV cache en FP8 con 32.768 tokens de contexto, por lo que el consumo total ronda los 16-20 GB segun configuracion.
- GPU validadas por el autor: 1 x Intel Arc Pro B70 (32 GB) para la cuantizacion y el serving XPU; 2 x NVIDIA GeForce RTX 3090 Ti en TP2 como configuracion CUDA prevista.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 3090, 3090 Ti, 4090) usando tensor parallelism o reduciendo el contexto; en una sola RTX 4090 de 24 GB el margen es ajustado con 32.768 tokens de contexto.
- Opciones de despliegue: vLLM con soporte de Qwen4 MoE y pesos AutoRound; en XPU requiere carga lazy de safetensors; en CUDA requiere soporte de disk offload para la tabla engram. No se mencionan llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles; la model card deja pendiente la comparativa de velocidad con entradas de 2.048 tokens, profundidades de contexto de 0, 1.024 y 4.096 tokens y salidas de 128 y 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-int4-AutoRound (esta ficha) | 26,94 B (segun safetensors) | 32.768 en ejemplo | W4A16, group 128 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35 B nominales | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-MixedInt4-AutoRound (mismo autor) | 27 B nominales | no disponible | int4 mixta AutoRound | no disponible | Hugging Face |

La comparativa se limita al modelo base y a una cuantizacion previa del mismo autor, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de la misma categoria. No hay resultados de benchmarks que permitan comparar calidad entre el modelo original y el cuantizado, ni frente a otros MoE multimodales de tamano similar.

## Limitaciones y advertencias

- La cuantizacion int4 W4A16 puede degradar la calidad respecto al modelo base; la model card no publica resultados que cuantifiquen esa perdida (evaluacion pendiente).
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (4 de diciembre de 2026); no hay evidencia de validacion por terceros.
- El soporte de decodificacion especulativa MTP en Intel Arc Pro B70 esta pendiente de validacion para este checkpoint concreto.
- El despliegue en CUDA requiere soporte de disk offload para la tabla engram; sin el, el serving puede fallar o degradarse.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificar la model card del modelo base.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones especificas del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Qwen4-35B-A3B, a la que la ficha remite.
- El tamano real de parametros (26,94 B) difiere del nombre comercial (35B); verificar la configuracion exacta antes de dimensionar infraestructura.
- El ejemplo de serving usa `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-int4-AutoRound
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada para cuantizar: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Framework Intel AutoRound: https://github.com/intel/auto-round
- Evaluacion previa del mismo autor (Qwen3.8-27B MixedInt4 AutoRound): https://huggingface.co/Pilcothink/Qwen3.8-27B-MixedInt4-AutoRound#evaluation
