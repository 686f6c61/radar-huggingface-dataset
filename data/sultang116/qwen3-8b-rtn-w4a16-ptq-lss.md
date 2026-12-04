# Sultang116/Qwen3-8B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion weight-only de 4 bits con activaciones en 16 bits (W4A16) aplicada mediante RTN (round-to-nearest, sin calibracion) sobre los pesos originales en bfloat16 del modelo base de Alibaba Qwen. El resultado es un artefacto de 6,1 GB que reduce aproximadamente a la mitad el espacio de almacenamiento respecto a los pesos en bf16, manteniendo la salida de activaciones en bfloat16.

El modelo no introduce ninguna innovacion arquitectonica propia: hereda integramente la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parametros totales. Su proposito declarado es servir como objeto de estudio en una investigacion sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM, comparando RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo base en bfloat16 en tareas de prediccion de respuestas a encuestas y efectos de tratamiento.

Es relevante ahora porque ejemplifica el ecosistema de checkpoints cuantizados listos para vLLM con el formato compressed-tensors, y porque publica metricas de degradacion medibles (perplejidad en WikiText-2 y precision MMLU 5-shot) junto con hashes de integridad verificables. No obstante, es un checkpoint de investigacion, no un modelo afinado ni evaluado para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, group size 128, observer memoryless_minmax; activaciones bf16; lm_head excluido en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors pack-quantized; libreria vllm |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3-8B (revision b968826d9c46dd6066d109eabc6255188de91218), un transformer denso de aproximadamente 8.190 millones de parametros. Este checkpoint no ha sido reentrenado ni afinado: es una derivacion puramente post-entrenamiento obtenida aplicando cuantizacion RTN weight-only sobre los pesos del modelo base. Los pesos se almacenan como enteros de 4 bits con cuantizacion simetrica por grupos de 128 elementos, usando un observer memoryless_minmax para determinar los rangos, y las activaciones permanecen en bfloat16. La capa lm_head se excluye de la cuantizacion y se conserva en bfloat16 para preservar la calidad de la distribucion de logits.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0. El autor publica la receta exacta (recipe.yaml) y metadatos de construccion (agent30_build.json), ademas de un fingerprint del checkpoint (ckpt_sha) y hashes SHA-256 por fichero en SHA256SUMS, lo que permite reproducibilidad y verificacion de integridad. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO porque el modelo no se entreno: hereda todo ello del modelo base.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-8B.
- Razonamiento y matematicas: capacidades del modelo base, sin evaluacion especifica en este checkpoint.
- Generacion de codigo: capacidades del modelo base, sin evaluacion especifica en este checkpoint.
- Tool calling / function calling: no documentado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no documentadas en la informacion proporcionada; el checkpoint es solo de texto segun los tags.
- Inferencia optimizada en vLLM con pesos int4 y activaciones bf16.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: comparar el comportamiento de RTN W4A16 frente a GPTQ, AWQ y el modelo bf16 en tareas controladas, usando las metricas de perplejidad y MMLU ya publicadas como linea base.
- Simulacion social basada en LLM: el proposito declarado del checkpoint es medir como la cuantizacion altera la prediccion de respuestas a encuestas y de efectos de tratamiento, por lo que encaja en pipelines de investigacion que replican estudios de ciencias sociales con LLM.
- Despliegue de bajo coste en vLLM: al ocupar 6,1 GB y cargarse directamente con `vllm serve`, permite servir un modelo de 8B en GPUs con menos VRAM que la version bf16, util para entornos de pruebas y prototipado.
- Evaluacion de degradacion en produccion: sirve para medir empiricamente la perdida de calidad (PPL +5,81 %, MMLU 96,29 % de recuperacion) antes de decidir si una cuantizacion de 4 bits es aceptable para un caso concreto.
- Reproducibilidad de experimentos: los hashes SHA-256 y el fingerprint del checkpoint permiten verificar que los resultados de un estudio se obtuvieron con exactamente estos pesos.
- Docencia y formacion: ilustra de forma practica el flujo llm-compressor → compressed-tensors → vLLM y las diferencias entre cuantizacion weight-only y weight-and-activation.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, relativos al modelo base en bfloat16 en la misma revision:

| Modelo | Perplejidad de token (WikiText-2 raw, ventanas de 2048) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (RTN W4A16) | 10,287 | +5,81 % | 0,7216 | 96,29 % |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,1 GB en pesos int4; con overhead de activaciones bf16, cache KV y contexto, se estima un uso practico de 8 a 12 GB segun longitud de contexto (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para contextos moderados; A100, H100 o L40S para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 8 GB el margen es ajustado y depende del contexto.
- Opciones de despliegue: vLLM 0.25.0 es el soporte verificado por el autor (`vllm serve Sultang116/Qwen3-8B-RTN-W4A16-PTQ-LSS`); llama.cpp, Ollama y TGI no estan documentados para este checkpoint en formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-RTN-W4A16-PTQ-LSS | 8,19 B | no disponible | int4 W4A16 (compressed-tensors) | Apache-2.0 | Checkpoint de investigacion; PPL +5,81 %, MMLU 0,7216 |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | bf16 safetensors | Apache-2.0 | Modelo base; PPL 9,722, MMLU 0,7494 |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ) | 8,19 B | no disponible | int4/int8 | Apache-2.0 | Mencionadas en el estudio del autor, sin resultados publicados en esta ficha |

## Limitaciones y advertencias

- Perdida de calidad medible: incremento de perplejidad del 5,81 % y recuperacion de MMLU del 96,29 % frente al modelo base; no es equivalente al bf16.
- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para otros usos distintos de la simulacion social; no debe asumirse comportamiento de produccion.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen3-8B, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado para este checkpoint; la cuantizacion puede ampliar la degradacion en tareas de razonamiento largo.
- Contexto e idiomas: no documentados en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; conviene revisar la licencia del modelo base.
- Compatibilidad: formato compressed-tensors verificado solo con vLLM 0.25.0; otras herramientas pueden no cargarlo.
- Integridad: verificar los hashes SHA-256 y el ckpt_sha antes de usar el checkpoint en experimentos reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
