# Sultang116/Qwen3-8B-GPTQ-W2A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W2A16-PTQ-LSS es una cuantizacion GPTQ de solo pesos (W2A16) del modelo Qwen/Qwen3-8B, publicada por el usuario Sultang116. Se trata de un checkpoint de investigacion creado para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje utilizados en simulacion social, en concreto en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de los checkpoints principales W8A16 y W4A16.

El modelo conserva la arquitectura del Qwen3-8B original, con 8.190.735.360 parametros, pero comprime los pesos a enteros de 2 bits con grupo de 128 y simetria, manteniendo las activaciones en bfloat16 y la capa `lm_head` sin cuantizar. El repositorio ocupa 4,3 GB y se distribuye en formato safetensors con el esquema `compressed-tensors` en modo `pack-quantized`, pensado para ejecutarse con vLLM.

Su relevancia es fundamentalmente metodologica: el propio autor advierte de que es un registro de investigacion y no debe usarse en produccion. La degradacion es severa: la perplejidad de tokens en WikiText-2 sube a 117,934 frente a 9,722 del modelo base en bfloat16 (un incremento del 1113,02 %), y la precision MMLU 5-shot cae a 0,2355, practicamente el nivel de azar de una pregunta de cuatro opciones (0,25). Resulta util como referencia negativa sobre los limites de la cuantizacion a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3-8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GPTQ weight-only W2A16: pesos int2, grupo 128, simetrico, observador memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del Qwen3-8B, cuya arquitectura subyacente es un transformer de 8.190 millones de parametros. La cuantizacion se aplico con GPTQ en modo weight-only: los pesos se almacenan como enteros de 2 bits con estrategia de grupo de tamano 128, simetria activada y observador `memoryless_minmax`. Las activaciones permanecen en bfloat16 y la capa de salida `lm_head` se excluye de la cuantizacion y se conserva en bfloat16. Los ajustes de GPTQ empleados fueron `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

El conjunto de calibracion fue C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas utilizadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. No se menciona en la informacion disponible ningun proceso de RLHF, DPO ni ajuste fino adicional sobre este checkpoint; se trata exclusivamente de una transformacion de cuantizacion sobre el modelo base. La innovacion tecnica destacable es la extension a 2 bits, un ancho que obliga a vLLM a seleccionar `HummingLinearKernel` para WNA16 con compressed-tensors, ya que el kernel Marlin usado en W8A16 y W4A16 solo soporta pesos de 4 y 8 bits.

## Capacidades

- Generacion de texto: hereda la capacidad del Qwen3-8B, aunque gravemente degradada por la cuantizacion a 2 bits.
- Razonamiento y conocimiento general: la precision MMLU 5-shot de 0,2355 indica que esta practicamente destruida.
- Codigo y matematicas: no evaluadas en la informacion proporcionada; previsiblemente muy afectadas por la perdida de fidelidad de pesos.
- Tool calling / function calling: no disponible de forma verificada en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor lo desaconseja para uso practico.
- Capacidades multilingues: no disponibles; la calibracion se hizo solo con datos en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Uso previsto: registro de investigacion para medir el impacto de PTQ en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio del efecto de la cuantizacion en simulacion social: el modelo sirve como punto de la curva W2A16 para comparar con los checkpoints W8A16, W4A16, W6A16 y W3A16 en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento frente al base en bfloat16.
- Referencia negativa en articulos tecnicos: util para documentar el suelo de calidad alcanzable con GPTQ a 2 bits en un modelo de 8B, con perplejidad y MMLU medidos de forma reproducible.
- Validacion de pipelines de cuantizacion: permite comprobar que una receta GPTQ con llm-compressor y compressed-tensors produce checkpoints cargables en vLLM con `HummingLinearKernel`.
- Pruebas de integracion de vLLM con `compressed-tensors`: sirve para verificar el arranque, la carga de pesos `pack-quantized` y el despacho de kernels en entornos de investigacion.
- Analisis de robustez de kernels: al ser un caso extremo de 2 bits, ayuda a probar el comportamiento de kernels WNA16 en escenarios de baja precision.
- Reproducibilidad y auditoria: los hashes SHA-256 por fichero y el `ckpt_sha` permiten verificar la integridad del checkpoint en estudios replicables.
- No se recomienda ningun caso de uso en produccion, atencion al cliente, generacion de codigo ni agentes, dado el aviso explicito del autor.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2 raw) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Qwen3-8B-GPTQ-W2A16-PTQ-LSS | 117,934 | +1113,02 % | 0,2355 | 31,43 % |

Las metricas de perplejidad se calcularon sobre ventanas no solapadas de 2048 tokens del conjunto de test raw de WikiText-2, siguiendo el protocolo de los papers de GPTQ y AWQ. La recuperacion MMLU y el incremento de PPL son relativos al modelo base en bfloat16 en la revision `b968826d9c46dd6066d109eabc6255188de91218`. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB en disco; con pesos int2 empaquetados y activaciones bfloat16, la huella de pesos ronda los 2 GB, a lo que hay que sumar cache KV y overhead del runtime.
- GPU recomendadas: no disponibles de forma especifica; al requerir vLLM 0.25.0 y `HummingLinearKernel`, se necesita una GPU compatible con ese kernel, habitualmente de clase datacenter (A100, H100) o consumer reciente.
- Cabe en GPU consumer: previsiblemente si por tamano de pesos, pero la compatibilidad real depende del soporte de `HummingLinearKernel` en la GPU concreta, dato no disponible.
- Opciones de despliegue: vLLM 0.25.0 (unica opcion documentada). No se mencionan llama.cpp, Ollama ni TGI; el formato `compressed-tensors` `pack-quantized` esta orientado a vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad (WikiText-2) | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | 8,19B | ninguna | 9,722 | 0,7494 | apache-2.0 | Hugging Face |
| Qwen3-8B-GPTQ-W2A16-PTQ-LSS | 8,19B | GPTQ W2A16 | 117,934 | 0,2355 | apache-2.0 | Hugging Face |
| Checkpoints W8A16 / W4A16 del mismo estudio | 8,19B | GPTQ W8A16 / W4A16 | no disponible | no disponible | apache-2.0 (heredada) | referenciados en la model card |
| Checkpoints W6A16 / W3A16 del mismo estudio | 8,19B | GPTQ W6A16 / W3A16 | no disponible | no disponible | apache-2.0 (heredada) | referenciados en la model card |

La comparativa directa con alternativas de otros autores no esta disponible en la informacion proporcionada; los unicos puntos de comparacion documentados son el modelo base y los demas anchos de bit del mismo estudio.

## Limitaciones y advertencias

- Aviso explicito del autor: es un registro de investigacion, no apto para uso practico.
- Degradacion severa de calidad: perplejidad 12 veces superior al base y MMLU en el nivel de azar (0,2355 frente a 0,25 de una pregunta de cuatro opciones).
- Riesgo elevado de alucinacion y de texto incoherente derivado de la perdida de fidelidad de los pesos a 2 bits.
- Calibracion solo con C4 en ingles; el comportamiento multilingue no esta evaluado y probablemente sea peor que en el modelo base.
- No hay evaluacion de sesgos ni de seguridad especifica para este checkpoint; hereda los del Qwen3-8B sin mitigacion adicional.
- Licencia apache-2.0 heredada del modelo base, que permite uso comercial, pero la calidad del checkpoint hace inviable ese uso en la practica.
- Dependencia estricta de vLLM 0.25.0 y del kernel `HummingLinearKernel`; no se documenta compatibilidad con otros runtimes.
- No dispone de datos de contexto, idiomas ni pipeline declarados en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W2A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
