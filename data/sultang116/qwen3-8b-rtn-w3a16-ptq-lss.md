# Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos, con pesos a 3 bits y activaciones en bfloat16 (esquema W3A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion). El resultado se almacena en formato compressed-tensors `pack-quantized` y esta pensado para ejecutarse con vLLM.

El proposito declarado del checkpoint es servir de material de investigacion para un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos LLM empleados en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento). Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de unos checkpoints principales W8A16 y W4A16. No es un modelo afinado ni evaluado para otros usos.

El modelo hereda la arquitectura y el conocimiento del Qwen3-8B original (8.190.735.360 parametros, licencia Apache-2.0), pero con una degradacion de calidad considerable: la perplejidad en WikiText-2 sube un 76,57 % y la precision MMLU 5-shot cae del 0,7494 al 0,4981. Es, por tanto, un artefacto de investigacion, no una opcion recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W3A16: pesos int3 group-wise (group size 128, simetrico, observer memoryless_minmax), activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos: es una derivacion cuantizada de Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`), un transformer decoder-only de 8.190.735.360 parametros. La cuantizacion se aplica exclusivamente a los pesos (weight-only), con enteros de 3 bits agrupados en bloques de 128 elementos, esquema simetrico y observador `memoryless_minmax`. Las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene en bfloat16 para preservar la proyeccion final.

No hay entrenamiento adicional ni calibracion: RTN redondea cada peso al nivel de cuantizacion mas cercano sin usar datos de calibracion, lo que explica la degradacion observada. El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la receta exacta esta en `recipe.yaml`. Para inferencia se requiere vLLM 0.25.0, que con este ancho de bit selecciona el kernel `HummingLinearKernel` (el kernel Marlin usado en los checkpoints W8A16 y W4A16 solo soporta pesos de 4 y 8 bits).

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-8B, aunque notablemente degradados por la cuantizacion a 3 bits.
- Respuesta a preguntas de conocimiento general (MMLU 5-shot: 0,4981 frente a 0,7494 del base).
- Soporte de etiquetas think de Qwen3 (modo de razonamiento), heredado del modelo base, si bien no se ha evaluado su calidad tras la cuantizacion.
- Capacidades multilingues del modelo base, no verificadas en este checkpoint.
- Tool calling y function calling: teoricamente heredados de Qwen3-8B, sin evaluacion especifica en esta version cuantizada.
- Uso en agentes y razonamiento multi-paso: no evaluado.
- Capacidad especial: ninguna propia; el checkpoint solo anade el esquema de cuantizacion.

## Casos de uso

- Investigacion sobre cuantizacion post-entrenamiento: medir el impacto de RTN a 3 bits en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento), que es el proposito declarado del checkpoint.
- Estudios de robustez de bit-width: comparar este W3A16 con los checkpoints W8A16, W4A16, W6A16 y W2A16 de la misma familia para trazar curvas de degradacion.
- Reproducibilidad de experimentos: el checkpoint incluye huella `ckpt_sha` y hashes SHA-256 por fichero, lo que permite verificar la integridad del artefacto en pipelines de evaluacion.
- Pruebas de despliegue con vLLM: validar el kernel `HummingLinearKernel` y el formato compressed-tensors `pack-quantized` en entornos vLLM 0.25.0.
- Benchmarking de perplejidad y MMLU: usar la receta documentada (WikiText-2 con ventanas de 2048 tokens, MMLU 5-shot) como referencia para comparar metodos de cuantizacion.
- Docencia y demostraciones sobre compromisos precision-memoria: ilustrar con datos concretos (PPL 9,722 frente a 17,167) el coste de bajar a 3 bits sin calibracion.

## Benchmarks y rendimiento

Datos publicados en la model card, relativos al modelo base bfloat16 en la misma revision:

| Modelo | Perplejidad (WikiText-2) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W3A16) | 17,167 | +76,57 % | 0,4981 | 66,47 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 5,2 GB en pesos cuantizados a 3 bits; con overhead de activaciones bfloat16, cache KV y el kernel de vLLM, se puede estimar un consumo de aproximadamente 6-8 GB para contextos moderados (estimacion propia, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para inferencia basica; para lotes grandes o contextos largos, A100, H100 o L40S.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090, siempre que se use vLLM con el kernel compatible.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado (`vllm serve Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS`). No se documenta soporte para llama.cpp, Ollama ni TGI con este formato compressed-tensors de 3 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B W3A16 RTN) | 8,19 B | no disponible | 0,4981 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | 0,7494 | Apache-2.0 | Hugging Face |
| Checkpoints W8A16/W4A16 de la misma familia | 8,19 B | no disponible | no disponible | Apache-2.0 | Hugging Face (segun el autor) |

No se dispone de datos de benchmarks de las variantes W8A16 y W4A16 en la informacion proporcionada, por lo que la comparacion cuantitativa con ellas no es posible.

## Limitaciones y advertencias

- Degradacion severa de calidad: +76,57 % de perplejidad y caida de MMLU de 0,7494 a 0,4981; el propio autor lo describe como checkpoint de investigacion.
- No apto para produccion: no esta afinado ni evaluado para usos distintos de la simulacion social; usarlo en aplicaciones reales conlleva riesgo alto de respuestas incorrectas.
- Mayor riesgo de alucinacion que el modelo base debido al redondeo RTN sin calibracion.
- Restriccion de runtime: requiere vLLM 0.25.0 y el kernel `HummingLinearKernel`; no es portable a otros motores de inferencia sin reconversion.
- Idiomas soportados no documentados; el comportamiento multilingue tras la cuantizacion no se ha verificado.
- Longitud de contexto no documentada en la model card de este checkpoint.
- Sesgos: no documentados especificamente; hereda los del modelo base Qwen3-8B, no evaluados tras la cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del checkpoint hace desaconsejable ese uso.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
