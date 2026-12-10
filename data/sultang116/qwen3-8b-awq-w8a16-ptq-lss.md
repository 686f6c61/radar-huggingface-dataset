# Sultang116/Qwen3-8B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantización de solo pesos (weight-only) en formato AWQ de 8 bits con activaciones en bfloat16 (W8A16), generada con la librería llm-compressor 0.14.0.1 y almacenada en el formato `pack-quantized` de compressed-tensors. El objetivo declarado no es ofrecer un modelo listo para producción, sino servir como una celda dentro de un experimento controlado sobre cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje empleados en simulación social.

El modelo hereda la arquitectura y las capacidades del Qwen3-8B original: un transformer denso de 8.190.735.360 parámetros (8,19 mil millones) con ventana de contexto nativa de 32.768 tokens ampliable, capacidades de razonamiento, generación de código y soporte multilingüe. La cuantización reduce el tamaño del repositorio a 9,6 GB frente a los aproximadamente 16 GB del checkpoint bf16, manteniendo una degradación mínima según las métricas reportadas por el autor.

La relevancia de esta ficha radica en su valor como referencia metodológica: el autor documenta de forma exhaustiva la receta de cuantización, los datos de calibración, las versiones de herramientas y una huella de integridad del checkpoint, lo que permite reproducir el experimento y auditar los artefactos. No obstante, es importante subrayar que se trata de un checkpoint de investigación, no evaluado para usos generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la informacion disponible para este checkpoint; el modelo base Qwen3-8B soporta 32.768 tokens nativos (ampliable) |
| Tipos de cuantizacion | AWQ weight-only, pesos int8, grupo de tamano 128, simetrico, observador memoryless_minmax; activaciones en bfloat16 (W8A16); lm_head excluido en bfloat16 |
| Idiomas soportados | No disponible en la model card de este checkpoint (heredados del modelo base Qwen3-8B) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del Qwen3-8B en su revision `b968826d9c46dd6066d109eabc6255188de91218`. La arquitectura subyacente es la del Qwen3-8B: un transformer denso decoder-only con atención y capas feed-forward estándar, sin mezcla de expertos. La cuantización aplica AWQ (Activation-aware Weight Quantization) únicamente a los pesos, manteniendo las activaciones en bfloat16, con `duo_scaling: true` y `n_grid: 20`. Se excluye la capa `lm_head`, que permanece en bfloat16.

El proceso de calibración utilizó 128 secuencias de 2048 tokens extraídas de C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. El autor documenta un cambio en memoria durante la calibración (`AWQModifier._run_samples` conserva solo `output[0]`, sin alterar los valores de retorno), registrado en `agent30_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verificó con vLLM 0.25.0. No se realizó ningún ajuste fino adicional ni RLHF/DPO sobre esta versión cuantizada; se trata exclusivamente de una transformación de pesos.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-8B, incluyendo modos de razonamiento explícito (etiquetas think) y respuestas directas.
- Generación de código y matemáticas: el modelo base está entrenado para tareas de programación y resolución de problemas matemáticos.
- Soporte multilingüe: el modelo base Qwen3 cubre un amplio conjunto de idiomas, aunque la model card de este checkpoint no detalla la lista.
- Tool calling / function calling: capacidad heredada del modelo base, no verificada específicamente en esta versión cuantizada.
- Razonamiento multi-paso y uso como agente: soportado por el modelo base, aunque no evaluado en esta cuantización.
- Modo de pensamiento (thinking mode): disponible según las capacidades del Qwen3-8B original.
- No se documentan capacidades de visión ni audio en este checkpoint.

## Casos de uso

- Simulación social y estudios de ciencias sociales: el caso de uso declarado por el autor. El checkpoint sirve como variable independiente en experimentos que miden cómo la cuantización afecta a la predicción de respuestas de encuestas y efectos de tratamiento, comparando contra el modelo bf16.
- Investigación en cuantización: permite reproducir y auditar la receta AWQ documentada (calibración, grupo, simetría) y comparar con las variantes RTN y GPTQ de la misma colección.
- Despliegue con vLLM en entornos con VRAM limitada: al reducir el peso a ~9,6 GB, cabe en GPUs de 16 GB (por ejemplo RTX 4080/4090) con contexto moderado, frente a los ~16 GB del bf16.
- Evaluación de robustez de pipelines: útil para comprobar que un sistema de inferencia (vLLM 0.25.0 o superior) carga y genera correctamente con pesos `pack-quantized`.
- Generación de texto a escala con requisitos de memoria ajustados: para tareas de clasificación, extracción o resumen donde la pérdida de calidad de +0,09 % en perplejidad es aceptable.
- Referencia metodológica para equipos que diseñan sus propias cuantizaciones: la documentación de huellas SHA-256 y `ckpt_sha` sirve como plantilla de integridad de artefactos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (AWQ W8A16) | 9,731 | +0,09 % | 0,7492 | 99,97 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,6 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 11 y 14 GB según longitud de contexto y batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 4080 (16 GB) para uso en consumer.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 4080 y RTX 3090; en GPUs de 12 GB puede requerir contexto reducido o batch pequeño.
- Opciones de despliegue: vLLM (verificado con 0.25.0) es la vía documentada; el formato compressed-tensors `pack-quantized` no es directamente compatible con llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B-AWQ-W8A16-PTQ-LSS | 8,19 B | No disponible (base: 32.768) | 9,731 | 0,7492 | Apache-2.0 | Hugging Face (30 descargas) |
| Qwen/Qwen3-8B (bf16) | 8,19 B | 32.768 | 9,722 | 0,7494 | Apache-2.0 | Hugging Face (oficial) |
| Otras celdas de la coleccion PTQ-LSS (RTN/GPTQ, 8 y 4 bits) | 8,19 B | No disponible | No disponible | No disponible | Apache-2.0 | Coleccion PTQ-LSS |

No se dispone de datos de benchmarks de las otras celdas de la colección en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social; su uso en producción no está validado.
- Sesgos: los hereda del Qwen3-8B y de los datos de calibración C4 en inglés; no se han medido sesgos específicos en esta cuantización.
- Riesgo de alucinación: presente como en cualquier LLM; la cuantización no lo mitiga y podría agravarlo marginalmente en casos límite.
- Limitaciones de idioma: la calibración se realizó solo con datos en inglés, lo que puede afectar de forma desigual al rendimiento en otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-8B y citar adecuadamente.
- Integridad: el autor proporciona `ckpt_sha` y `SHA256SUMS`; conviene verificar los hashes antes de usar el checkpoint en experimentos reproducibles.
- Compatibilidad: el formato compressed-tensors `pack-quantized` limita las opciones de despliegue a vLLM y librerías compatibles; no es un GGUF listo para llama.cpp.
- Escasa adopción: 30 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
