# Sultang116/Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS es un checkpoint de investigación publicado por el usuario Sultang116 en Hugging Face: una cuantización post-entrenamiento (PTQ) del modelo meta-llama/Llama-3.1-8B-Instruct de Meta, aplicando AWQ (Activation-aware Weight Quantization) en modo weight-only con pesos de 3 bits y activaciones en 16 bits (W3A16). No es un modelo nuevo ni un fine-tune: es una variante comprimida del Llama 3.1 8B Instruct original, con 8.030.261.248 parámetros almacenados y un repositorio de 4,8 GB.

El checkpoint forma parte de un estudio sobre cómo la cuantización post-entrenamiento afecta al comportamiento de LLMs empleados en simulación social (predicción de respuestas a encuestas y de efectos de tratamiento), comparando RTN, GPTQ y AWQ a 8, 6, 4, 3 y 2 bits frente al modelo base en bfloat16. Este W3A16 es una de las extensiones de bit-width de los checkpoints principales W8A16 y W4A16, y está pensado exclusivamente como artefacto de investigación reproducible, no como modelo de producción.

Su interés práctico es doble: por un lado, documenta con precisión el pipeline de cuantización (llm-compressor 0.14.0.1, compressed-tensors 0.19.0, calibración con C4 inglés) y las métricas de degradación; por otro, sirve como caso de estudio de los límites de la cuantización a 3 bits, donde la perplejidad sube un 57,48 % y la precisión en MMLU 5-shot cae de 0,6827 a 0,5109. El modelo se ejecuta con vLLM 0.25.0, que para este bit-width selecciona el kernel HummingLinearKernel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado con AWQ weight-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct, 128k tokens, aunque no se verifica en la model card) |
| Tipos de cuantizacion | AWQ W3A16: pesos int3, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16; formato compressed-tensors pack-quantized |
| Idiomas soportados | No disponible (la calibracion uso C4 en ingles; el base soporta multilingue, sin evaluacion en esta ficha) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compressed-tensors pack-quantized), libreria vllm |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.1 8B Instruct de Meta (transformer decoder-only denso con atención por grupos, GQA, y RoPE), sin modificaciones estructurales. La única transformación es la cuantización de pesos: AWQ con pesos enteros de 3 bits, tamaño de grupo 128, esquema simétrico y observer memoryless_minmax, manteniendo las activaciones en bfloat16 y excluyendo lm_head de la cuantización. La receta AWQ usa duo_scaling activado y n_grid de 20, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), tal como se recoge en recipe.yaml.

La calibración se realizó con 128 secuencias de 2048 tokens extraídas de C4 en inglés (allenai/c4, en/c4-train.00000-of-01024.json.gz), usando ventanas aleatorias de 2048 tokens como en el cargador C4 del paper de GPTQ. Durante la calibración se aplicó un cambio en memoria (AWQModifier._run_samples conserva solo output[0]), documentado en agent38_build.json. El build se hizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la ejecución prevista es con vLLM 0.25.0, que para WNA16 de 3 bits emplea HummingLinearKernel (el kernel Marlin de los checkpoints W8A16/W4A16 solo soporta 4 y 8 bits). No hubo entrenamiento adicional ni RLHF/DPO: es un proceso puramente post-entrenamiento sobre el checkpoint base en la revisión 0e9e39f249a16976918f6564b8830bc894c89659.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.1 8B Instruct base, aunque degradados por la cuantización a 3 bits.
- Respuesta a instrucciones en formato chat (modelo Instruct), con soporte de system prompt según el template de Llama 3.1.
- Generación de código y matemáticas a nivel del base, con calidad reducida por la pérdida de precisión de pesos (no evaluado específicamente en la model card).
- Soporte multilingüe teórico heredado del base, sin evaluación publicada para este checkpoint.
- Tool calling y function calling: capacidad del base Llama 3.1 8B Instruct, no verificada ni evaluada en esta variante cuantizada.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint; la degradación medida en MMLU (74,84 % de recuperación) sugiere cautela en tareas de razonamiento.
- Capacidad específica de investigación: servir como punto de medida del efecto de la cuantización W3A16 en tareas de simulación social (predicción de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de robustez de la cuantización: usar este checkpoint junto a los W8A16, W4A16 y W2A16 del mismo autor para medir cómo varía la fidelidad de las predicciones de simulación social al reducir el bit-width, con la perplejidad y MMLU como controles de calidad.
- Reproducción de resultados de investigación: el repositorio incluye recipe.yaml, agent38_build.json y SHA256SUMS, lo que permite reconstruir el checkpoint y verificar su integridad mediante ckpt_sha antes de incorporarlo a un experimento.
- Simulación social a bajo coste de memoria: para experimentos donde el objetivo es comparar tendencias agregadas de respuestas (encuestas sintéticas) y no la calidad lingüística fina, el modelo ocupa 4,8 GB y puede ejecutarse en vLLM con menos VRAM que el base en bfloat16.
- Evaluación de kernels de cuantización: sirve para probar HummingLinearKernel de vLLM en WNA16 de 3 bits y comparar su rendimiento y estabilidad frente a Marlin con 4 y 8 bits.
- Docencia y formación: ejemplo didáctico completo de un pipeline AWQ con llm-compressor, incluyendo calibración, exclusión de lm_head y verificación de hashes.
- Pruebas de despliegue en vLLM: validar el flujo `vllm serve` con un checkpoint compressed-tensors pack-quantized antes de adoptar variantes de mayor bit-width en entornos controlados.
- No se recomienda su uso en atención al cliente, generación de código en producción ni agentes autónomos: la caída de MMLU a 0,5109 y el aumento de perplejidad del 57,48 % lo desaconsejan para tareas sensibles a la precisión.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | Perplejidad de tokens | Aumento de perplejidad | MMLU | Recuperación de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W3A16) | 11,364 | +57,48 % | 0,5109 | 74,84 % |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks, ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 4,8 GB, por lo que los pesos caben en aproximadamente 5-6 GB de VRAM; el runtime de vLLM y la caché KV añaden overhead adicional según la longitud de contexto y el batch.
- GPU recomendadas: A100, H100 o L40S para despliegues con vLLM y concurrencia; el checkpoint está pensado para el kernel HummingLinearKernel de vLLM 0.25.0.
- GPU de consumo: cabe en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070/4070), siempre que se use vLLM con soporte de compressed-tensors WNA16 de 3 bits; no se garantiza compatibilidad con llama.cpp u Ollama, ya que el formato es pack-quantized de compressed-tensors y no GGUF.
- Opciones de despliegue: vLLM 0.25.0 (soporte documentado); otros motores como TGI, llama.cpp u Ollama no están indicados en la model card y su compatibilidad con W3A16 pack-quantized no está verificada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W3A16) | 8,03 B | No disponible | PPL 11,364; MMLU 0,5109 | Llama 3.1 Community License | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128k (según model card de Meta) | PPL 7,216; MMLU 0,6827 | Llama 3.1 Community License | Hugging Face (oficial) |
| Variantes W8A16/W4A16 del mismo autor | 8,03 B | No disponible | No disponible en esta ficha | Llama 3.1 Community License | Hugging Face |
| Variante W2A16 del mismo autor | 8,03 B | No disponible | No disponible en esta ficha | Llama 3.1 Community License | Hugging Face |

La comparación directa con el base en bfloat16 muestra la degradación cuantitativa de W3A16; las variantes W8A16 y W4A16 del mismo estudio permiten trazar la curva de calidad frente a bit-width, aunque sus métricas no se detallan en la información disponible.

## Limitaciones y advertencias

- Degradación de calidad severa: +57,48 % de perplejidad y MMLU de 0,5109 frente a 0,6827 del base, con solo 74,84 % de recuperación. No es apto para tareas que exijan precisión de razonamiento.
- Checkpoint de investigación: la model card indica explícitamente que se produjo para medir el efecto de la PTQ en simulación social y que no está ajustado ni evaluado para otros usos.
- Riesgo de alucinación: la pérdida de precisión a 3 bits puede aumentar la generación de contenido incorrecto; no hay evaluación específica de factualidad en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo para este checkpoint; hereda los del Llama 3.1 8B Instruct base, sin mitigación adicional.
- Idiomas: la calibración se hizo solo con C4 en inglés; el rendimiento en castellano u otros idiomas no está evaluado y puede ser inferior al del base.
- Licencia: Llama 3.1 Community License, con obligaciones de atribución ("Built with Llama") y sujeción a la Acceptable Use Policy de Llama 3.1; revisar LICENSE, USE_POLICY.md y NOTICE antes de cualquier uso, incluido el comercial.
- Compatibilidad: requiere vLLM 0.25.0 con compressed-tensors 0.19.0 para el kernel HummingLinearKernel; no hay soporte documentado en llama.cpp, Ollama ni TGI.
- Integridad: verificar ckpt_sha (6fcf5f23f30ef3288672363cabab7805c79da7e52f9dc5f223463d6b56e3c530) y SHA256SUMS antes de usar el checkpoint en experimentos.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio (anonimizado, en revisión): https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
