# Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, desarrollado por el usuario Sultang116 como parte de un estudio academico sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. El modelo aplica cuantizacion de solo pesos a 3 bits (W3A16) mediante el metodo RTN (round-to-nearest, sin calibracion), manteniendo las activaciones en bfloat16.

El checkpoint forma parte de una coleccion controlada (PTQ-LSS) en la que todos los modelos se generan desde los mismos pesos base en bfloat16, con la misma receta, datos de calibracion y versiones de herramientas; unicamente varian el metodo (RTN, GPTQ, AWQ), el numero de bits (8, 6, 4, 3 y 2) y el modelo base. Esto permite usar la cuantizacion como variable independiente en experimentos reproducibles.

El modelo tiene 8.190.735.360 parametros y un tamano de repositorio de 5,2 GB. Es relevante como material de investigacion para medir la degradacion de calidad a anchos de bits muy bajos, no como modelo de produccion: la perplejidad en WikiText-2 sube un 76,57 % y la precision en MMLU 5-shot cae del 0,7494 al 0,4981 respecto al modelo base en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B); cuantizacion de solo pesos W3A16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | W3A16: pesos int3, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |
| Revision del modelo base | `b968826d9c46dd6066d109eabc6255188de91218` |
| Herramientas | llm-compressor 0.14.0.1, compressed-tensors 0.19.0, vLLM 0.25.0 |
| Kernel en vLLM | HummingLinearKernel (Marlin solo soporta 4 y 8 bits) |
| Huella del checkpoint | `05bfae69bfc26d48a9f8e68c66da9bb8d35521798c2622159532288c504707dd` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. Sobre esos pesos en bfloat16 se aplica cuantizacion post-entrenamiento de solo pesos: cada peso se redondea al entero de 3 bits mas cercano (RTN, sin datos de calibracion), agrupado en bloques de 128 elementos, de forma simetrica y con observer `memoryless_minmax`. Las activaciones no se cuantizan y permanecen en bfloat16, y la capa `lm_head` se mantiene en bfloat16 para preservar la proyeccion final del vocabulario.

No hubo entrenamiento adicional ni ajuste fino: el checkpoint es una derivada directa del modelo base en la revision indicada. La innovacion metodologica no esta en el modelo sino en el diseno experimental: la coleccion PTQ-LSS construye una rejilla controlada donde solo cambian el metodo de cuantizacion y el ancho de bits, con metadatos de construccion (`agent38_build.json`, `recipe.yaml`) y hashes SHA-256 por fichero para verificar la integridad y reproducibilidad de los experimentos.

## Capacidades

- Generacion de texto y razonamiento basico, heredados de Qwen3-8B pero degradados por la cuantizacion a 3 bits.
- Respuesta a preguntas de conocimiento general (MMLU 5-shot: 0,4981, frente a 0,7494 del base).
- Generacion de codigo y matematicas: capacidades presentes en el modelo base, sin evaluacion publicada en este checkpoint.
- Soporte de tool calling y function calling: heredado teoricamente de Qwen3-8B, no verificado en este checkpoint.
- Razonamiento multi-paso y uso como agente: no evaluado; la degradacion de calidad hace desaconsejable su uso sin validacion previa.
- Capacidades multilingues: no documentadas para este checkpoint.
- Modo thinking (etiquetas think): presente en la familia Qwen3, no evaluado tras la cuantizacion.
- Uso principal: variable independiente en experimentos de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de robustez frente a cuantizacion: comparar este checkpoint con las variantes W8A16, W6A16, W4A16 y W2A16 de la misma coleccion para aislar el efecto del ancho de bits en tareas de simulacion social.
- Prediccion de respuestas a encuestas en entornos simulados: el modelo puede generar respuestas sinteticas de agentes para experimentos de opinion publica, midiendo como la cuantizacion altera la distribucion de respuestas respecto a bfloat16.
- Estimacion de efectos de tratamiento en simulaciones: usar el checkpoint como uno de los brazos del diseno experimental para cuantificar el sesgo introducido por la cuantizacion en la estimacion de efectos causales simulados.
- Validacion de pipelines de cuantizacion: servir el modelo con vLLM 0.25.0 y verificar que el kernel HummingLinearKernel produce las salidas esperadas, usando los hashes SHA-256 como control de integridad.
- Reproduccion de resultados academicos: el paper en revision y el codigo anonimo permiten replicar los experimentos con este checkpoint exacto, incluida la revision del modelo base.
- Pruebas de despliegue de bajo ancho de bits: evaluar el rendimiento y la latencia de un modelo de 8B en 3 bits en infraestructura limitada, aceptando la perdida de calidad como coste conocido.
- Docencia sobre cuantizacion: ejemplo didactico de como RTN sin calibracion degrada un modelo a 3 bits, con metricas de perplejidad y MMLU documentadas.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Perplejidad de tokens | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W3A16, RTN) | 17,167 | +76,57 % | 0,4981 | 66,47 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB para los pesos cuantizados a 3 bits, mas overhead de activaciones en bfloat16 y cache KV; en la practica, entre 6 y 8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para servir el modelo; A100, H100 o L40S para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: vLLM 0.25.0 es la via documentada (`vllm serve Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS`); el formato compressed-tensors `pack-quantized` limita la compatibilidad con otras herramientas como llama.cpp u Ollama, no verificadas.
- Kernel: vLLM selecciona HummingLinearKernel para WNA16 con compressed-tensors; el kernel Marlin no admite 3 bits.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad (WikiText-2) | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B RTN W3A16) | 8,19B | W3A16, RTN | 17,167 | 0,4981 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19B | sin cuantizar | 9,722 | 0,7494 | Apache-2.0 |
| Variantes W8A16 / W4A16 de la coleccion PTQ-LSS | 8,19B | W8A16 / W4A16 | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 |

La comparacion directa con otras familias de modelos del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad aumenta un 76,57 % y la precision en MMLU cae 25 puntos porcentuales respecto al modelo base en bfloat16.
- Metodo de cuantizacion sin calibracion: RTN con observer memoryless_minmax es el metodo mas simple y agresivo; los resultados no son representativos de metodos como GPTQ o AWQ a 3 bits.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Riesgo de alucinacion: elevado por la perdida de fidelidad de los pesos; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados para este checkpoint; hereda los del modelo base sin que se hayan medido los efectos de la cuantizacion sobre ellos.
- Idiomas y contexto: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen3-8B sin garantia tras la cuantizacion.
- Compatibilidad limitada: el formato compressed-tensors `pack-quantized` con pesos de 3 bits requiere vLLM 0.25.0 con HummingLinearKernel; otras herramientas pueden no cargarlo.
- Licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja implicitamente el uso en produccion al tratarse de un checkpoint experimental sin evaluacion fuera de su dominio.
- Paper en revision: los resultados pueden cambiar tras la revision por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
