# Sultang116/Qwen3-8B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ en modo weight-only, es decir, pesos en enteros de 8 bits y activaciones en bfloat16 (W8A16). El modelo conserva la arquitectura y el conocimiento del base Qwen3-8B, que cuenta con 8.190.735.360 parametros y una ventana de contexto nativa de 32.768 tokens ampliable hasta 131.072 mediante YaRN.

El checkpoint no es un modelo nuevo ni afinado: es una celda de una malla experimental disenada para medir como la cuantizacion afecta al comportamiento de LLMs en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento). Todos los checkpoints de la coleccion PTQ-LSS se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas; solo cambian el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

Es relevante ahora porque demuestra que una cuantizacion W8A16 con GPTQ puede mantener practicamente intacta la calidad del base: la perplejidad en WikiText-2 apenas sube un 0,10 % y la precision MMLU 5-shot incluso mejora marginalmente. Para desarrolladores que necesitan servir Qwen3-8B en produccion con menor huella de VRAM sin perder calidad, este checkpoint es un candidato directo, siempre teniendo en cuenta que su proposito declarado es la investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con YaRN (segun Qwen3-8B) |
| Tipos de cuantizacion | GPTQ W8A16, pesos int8 group size 128, simetrico, activaciones bfloat16 |
| Idiomas soportados | no disponible (heredados del base Qwen3-8B, que soporta mas de 100 idiomas) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y mecanismo de atencion completa, entrenado por Alibaba Qwen. El checkpoint aqui descrito no modifica esa arquitectura; solo sustituye los pesos originales en bfloat16 por pesos enteros de 8 bits obtenidos mediante GPTQ.

El proceso de cuantizacion empleo llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Los detalles de la receta son: GPTQ con `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, observer `memoryless_minmax`, agrupacion simetrica de tamano 128 y `lm_head` excluida de la cuantizacion (se mantiene en bfloat16). La calibracion se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper original de GPTQ. El modelo base corresponde a la revision `b968826d9c46dd6066d109eabc6255188de91218` de Qwen/Qwen3-8B.

No se aplico ningun tipo de RLHF, DPO ni ajuste fino adicional sobre el checkpoint cuantizado; todas las capacidades proceden del base. La integridad de los ficheros esta garantizada mediante un fingerprint (`ckpt_sha`: `51f8e3c0244d816c078e5a1d2c60c8190ea8dbde131d195c6d54b313fb8c195b`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados de Qwen3-8B.
- Generacion de codigo y resolucion de problemas matematicos.
- Modo thinking nativo de la familia Qwen3 (etiquetas think), que permite alternar entre razonamiento extendido y respuestas directas.
- Soporte de tool calling y function calling, integrable en pipelines de agentes.
- Capacidades multilingues amplias (mas de 100 idiomas en el base, aunque la model card no las enumera para este checkpoint).
- Contexto largo de hasta 32.768 tokens nativos, ampliable a 131.072 con YaRN.
- No incluye vision ni audio; es un modelo exclusivamente de texto.

## Casos de uso

- Servicio de inferencia en produccion con vLLM: el checkpoint esta verificado con vLLM 0.25.0 y se sirve con `vllm serve`, reduciendo la VRAM necesaria frente al base en bfloat16 sin perdida medible de calidad.
- Simulacion social e investigacion de encuestas: es su proposito declarado; permite medir el efecto de la cuantizacion en la prediccion de respuestas y efectos de tratamiento comparando contra el base bf16.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion adjunta.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos de revision automatica y generacion de parches.
- Agentes con razonamiento multi-paso: el modo thinking y el function calling lo hacen adecuado para orquestacion de tareas con llamadas a herramientas.
- Analisis de documentos largos: resumen y extraccion de informacion en contratos, informes o articulos que quepan en el contexto extendido con YaRN.
- Despliegue en hardware limitado: al ser W8A16, ocupa aproximadamente la mitad que el base bf16, lo que facilita su ejecucion en GPUs de gama alta de consumo.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | Perplejidad | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (GPTQ W8A16) | 9,732 | +0,10 % | 0,7498 | 100,05 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,2 GB solo para pesos (8 bits) mas overhead de activaciones en bfloat16 y cache KV; en la practica, entre 10 y 14 GB para contextos moderados, y mas con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion con alto throughput; tambien valido en RTX 4090 (24 GB) y RTX 3090.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y previsiblemente en GPUs de 12-16 GB con contextos reducidos.
- Opciones de despliegue: vLLM (verificado con 0.25.0, opcion recomendada por el autor); el formato compressed-tensors limita el uso directo en llama.cpp u Ollama, que requeririan reconversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad | Licencia |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B GPTQ W8A16) | 8,19 B | 32.768 (131.072 YaRN) | GPTQ W8A16 | PPL 9,732; MMLU 0,7498 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19 B | 32.768 (131.072 YaRN) | ninguna | PPL 9,722; MMLU 0,7494 | Apache-2.0 |
| Otros checkpoints PTQ-LSS (RTN/AWQ, 8/4 bits) | 8,19 B y otros bases | segun base | RTN, AWQ, 4-8 bits | reportada en cada card | Apache-2.0 |

La comparativa con modelos de otros autores (Llama 3.1 8B, Mistral 7B, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion requiere validacion propia.
- Riesgo de alucinacion inherente al base Qwen3-8B; la cuantizacion no lo elimina y puede amplificarlo marginalmente en tareas sensibles.
- La calibracion se hizo solo con C4 en ingles; el comportamiento en otros idiomas, incluido el castellano, no ha sido medido y podria degradarse mas que en ingles.
- Sesgos: no documentados en la model card; se heredan los del base, no auditados aqui.
- Formato compressed-tensors `pack-quantized`: no es directamente compatible con llama.cpp, Ollama ni TGI; requiere vLLM u otro runtime con soporte de compressed-tensors.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado cuantizado conviene conservar los avisos de licencia del base Qwen3-8B.
- El modelo se creo en noviembre de 2026 y tiene muy pocas descargas (30); no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
