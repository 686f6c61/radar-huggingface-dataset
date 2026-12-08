# Sultang116/Qwen3-4B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-GPTQ-W8A16-PTQ-LSS es una versión cuantizada del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario Sultang116 en Hugging Face. Se trata de un checkpoint derivado que aplica cuantización de solo pesos GPTQ a 8 bits (W8A16) sobre el modelo base, manteniendo las activaciones en bfloat16. El objetivo declarado no es un uso general, sino servir como material de investigación para medir cómo la cuantización post-entrenamiento afecta al comportamiento de modelos usados en simulación social, comparando RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo en bfloat16.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización reproducible (llm-compressor 0.14.0.1, compressed-tensors 0.19.0) con verificación de integridad mediante hashes; por otro, ilustra el ecosistema de derivados cuantizados que rodea a la familia Qwen3. El modelo conserva la arquitectura y el contexto del Qwen3-4B original (4.022 millones de parámetros, contexto de 32.768 tokens en el modelo base), pero su autor lo etiqueta explícitamente como checkpoint de investigación, no evaluado para otros fines.

Al estar pensado para vLLM, el formato de pesos es safetensors con empaquetado compressed-tensors, lo que limita su uso directo a ese runtime (verificado con vLLM 0.25.0 y kernel Marlin). No hay datos publicados de benchmarks de tareas aguas abajo en la información disponible; la única métrica reportada es la perplejidad de tokens en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); cuantizacion GPTQ weight-only |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-4B soporta 32.768 tokens |
| Tipos de cuantizacion | GPTQ W8A16: pesos int8, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles; el modelo base es multilingue) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con empaquetado compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parámetros. La cuantización se aplica únicamente a los pesos con GPTQ a 8 bits, con tamaño de grupo 128, esquema simétrico y observer memoryless_minmax; las activaciones permanecen en bfloat16, por lo que se trata de un esquema weight-only (A16). La capa lm_head se excluye de la cuantización y se conserva en bfloat16. La receta completa es `recipe.yaml` y los metadatos de construcción están en `agent30_build.json`.

Los datos de calibración son 128 secuencias de 2048 tokens extraídas de C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador C4 del paper de GPTQ. Los ajustes de GPTQ son actorder estático, block_size 128 y dampening_frac 0.01. El modelo se construyó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verificó su carga y generación con vLLM 0.25.0 usando el kernel Marlin. No se realizó ningún entrenamiento adicional ni ajuste fino: es una transformación post-entrenamiento del checkpoint base en la revisión `1cfa9a7208912126459214e8b04321603b3df60c`.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-4B base, incluyendo modo de razonamiento con etiquetas think, aunque la model card no las evalúa en este derivado.
- Generación de código y matemáticas: capacidades del modelo base, no verificadas específicamente en esta versión cuantizada.
- Tool calling y function calling: soportado por el modelo base Qwen3-4B; no se documenta en la model card de este derivado.
- Razonamiento multi-paso y uso como agente: potencialmente disponible por herencia del base, sin evaluación publicada en esta versión.
- Multilingüismo: el modelo base es multilingüe, pero la calibración se hizo solo con C4 en inglés, lo que puede degradar la fidelidad de la cuantización en otros idiomas.
- Capacidad especial: no dispone de visión ni audio; es un modelo de texto.

## Casos de uso

- Investigación en cuantización post-entrenamiento: el caso de uso declarado por el autor. Sirve para medir el impacto de GPTQ W8A16 frente a RTN y AWQ en tareas de simulación social, como predicción de respuestas a encuestas y de efectos de tratamiento.
- Reproducción de experimentos de cuantización: la receta `recipe.yaml`, los metadatos de construcción y los hashes SHA-256 permiten reproducir la cuantización con llm-compressor y verificar la integridad del checkpoint.
- Despliegue de bajo coste en vLLM: al ser W8A16, reduce el peso de los pesos a la mitad respecto a bfloat16, lo que permite servir un modelo de 4B en GPUs con menos VRAM usando el kernel Marlin.
- Prototipado de asistentes conversacionales: con el contexto del Qwen3-4B base, puede gestionar conversaciones multi-turno en entornos de desarrollo, aunque sin garantías de calidad fuera del ámbito de investigación.
- Evaluación comparativa de derivados cuantizados: útil como punto de referencia de 8 bits frente a variantes de 4 bits del mismo modelo base en estudios de degradación.
- Generación de texto en pipelines experimentales: para tareas de generación de texto donde se priorice el ahorro de memoria sobre la máxima calidad, siempre con validación previa en el dominio concreto.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13.645 | — |
| Este modelo | 13.642 | -0.02% |

La única métrica publicada es la perplejidad de tokens en WikiText-2 raw, con ventanas no solapadas de 2048 tokens. El incremento de -0.02% es prácticamente nulo y ligeramente favorable, lo que sugiere que la cuantización W8A16 preserva bien la distribución de probabilidad en texto general. No se han publicado resultados de benchmarks de tareas aguas abajo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,5 GB; en W8A16 los pesos rondan los 4 GB, más overhead de activaciones y caché KV. Con contexto largo la caché KV puede añadir varios GB.
- GPU recomendadas: A100, H100 o L40S para producción con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para contexto moderado.
- Cabe en GPU de consumo: sí, en GPUs con 8-12 GB o más para contexto corto, y en 24 GB con holgura para contexto largo.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin). El formato compressed-tensors pack-quantized no es directamente compatible con llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B GPTQ W8A16) | 4.022 M | no disponible (base: 32.768) | GPTQ W8A16 | Apache-2.0 | safetensors compressed-tensors |
| Qwen/Qwen3-4B (bf16) | 4.022 M | 32.768 | ninguna | Apache-2.0 | safetensors |
| Derivados AWQ/RTN de Qwen3-4B | 4.022 M | 32.768 | AWQ / RTN 8 y 4 bits | Apache-2.0 | safetensors / GGUF |

La comparación directa más relevante es con el Qwen3-4B en bfloat16: misma arquitectura y parámetros, pero este derivado reduce el peso a la mitad con una perplejidad prácticamente idéntica en WikiText-2. Frente a variantes de 4 bits (AWQ o GPTQ), este checkpoint de 8 bits ofrece mayor fidelidad a costa de más memoria. No se dispone de datos de rendimiento en tareas aguas abajo para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado ni evaluado para usos distintos del estudio de cuantización en simulación social.
- Sin benchmarks de tareas: solo hay perplejidad en WikiText-2; no hay evidencia publicada sobre MMLU, código, matemáticas o tool calling en esta versión.
- Calibración solo en inglés: el conjunto de calibración es C4 en inglés, lo que puede degradar la fidelidad de la cuantización en otros idiomas del modelo base.
- Riesgo de alucinación: inherente al modelo base Qwen3-4B; la cuantización no lo corrige y podría amplificarlo en dominios no representados en la calibración.
- Sesgos: heredados de los datos de entrenamiento del Qwen3-4B; no documentados específicamente para este derivado.
- Compatibilidad limitada: el formato compressed-tensors pack-quantized está pensado para vLLM; no es directamente usable en llama.cpp, Ollama u otros runtimes sin conversión.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado conviene conservar los avisos de licencia y atribución del modelo base.
- Sin garantías de producción: al no haber evaluación aguas abajo, cualquier uso en producción requiere validación propia en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
