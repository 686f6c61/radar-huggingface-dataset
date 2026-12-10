# Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantización de solo pesos (weight-only) mediante RTN (round-to-nearest, sin calibración) a 8 bits, manteniendo las activaciones en bfloat16. El resultado es un modelo de 8.030.261.248 parámetros con un peso en repositorio de 9,2 GB, pensado para cargarse con vLLM y el formato compressed-tensors.

El propósito declarado del checkpoint es servir como una celda dentro de una rejilla experimental controlada que estudia cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de los LLM en tareas de simulación social, como la predicción de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la colección PTQ-LSS se construyeron desde los modelos base en bfloat16 con la misma receta, datos de calibración y versiones de herramientas; solo varían el método (RTN, GPTQ, AWQ), el número de bits y el modelo base.

La relevancia de este checkpoint es metodológica: al mantener una degradación prácticamente nula frente al modelo bf16 (aumento de perplejidad del 0,02 % y recuperación de MMLU del 100,06 %), proporciona una referencia limpia de cuantización a 8 bits para aislar el efecto de métodos más agresivos o de menor precisión. No es un modelo afinado ni evaluado para usos distintos de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantización de solo pesos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | W8A16: pesos int8, activaciones bfloat16; grupo de 128, simétrico, observer memoryless_minmax; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized); biblioteca vLLM |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Llama-3.1-8B-Instruct: un transformer decoder-only de 8.030 millones de parámetros. Sobre esa base se aplica una cuantización post-entrenamiento de solo pesos RTN (round-to-nearest) a 8 bits enteros, con estrategia de grupo de tamaño 128, simetría activada y observer memoryless_minmax. Las activaciones no se cuantizan y permanecen en bfloat16, mientras que la capa lm_head se mantiene también en bfloat16. El almacenamiento usa el formato pack-quantized de compressed-tensors.

La receta de cuantización se aplicó desde el modelo base en bfloat16, revisión 0e9e39f249a16976918f6564b8830bc894c89659, con las herramientas llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verificó su carga y generación con vLLM 0.25.0. No se realizó calibración (RTN no la requiere) ni se aplicaron fases de RLHF o DPO adicionales más allá de las del modelo base. El autor publica un fingerprint de integridad (ckpt_sha: e5c6ec74d8d4920d92fda5118bf1f8a6b47989c85154212b0dfb8975d6adfee0) y hashes SHA-256 por fichero en SHA256SUMS.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.1-8B-Instruct, con la misma calidad que el modelo bf16 según las métricas publicadas.
- Respuesta a instrucciones y conversaciones multi-turno (modelo Instruct del base).
- Capacidad de código y matemáticas en el nivel del modelo base (no cuantificada específicamente ni evaluada en la model card).
- Soporte de tool calling y function calling: no se documenta explícitamente en la model card; se asume el del modelo base Llama 3.1 Instruct, no verificado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode); el modelo base es solo texto.
- Uso previsto: checkpoint de investigación para experimentos de simulación social con la cuantización como variable independiente.

## Casos de uso

- Estudio de robustez de la cuantización: servir como celda de referencia W8A16 en una rejilla experimental que compare RTN, GPTQ y AWQ a 8 y 4 bits, midiendo la variación de comportamiento frente al modelo bf16.
- Simulación social con encuestas: generar respuestas sintéticas a cuestionarios y comparar la distribución de respuestas con la del modelo sin cuantizar para aislar el efecto de la cuantización.
- Predicción de efectos de tratamiento: usar el modelo como generador de resultados contrafactuales en experimentos de simulación social, aprovechando que la degradación de perplejidad es del 0,02 %.
- Despliegue económico en vLLM: servir el modelo con `vllm serve` para reducir el peso de memoria de los pesos (9,2 GB de repositorio) frente al bf16, manteniendo activaciones en bfloat16.
- Evaluación comparativa de métodos de cuantización: usar la recuperación de MMLU (100,06 %) como punto de control para calibrar la pérdida atribuible a métodos más agresivos.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante ckpt_sha y SHA256SUMS antes de incluirlo en pipelines de investigación.
- Generación de texto conversacional en entornos con memoria limitada: al ser weight-only int8, permite ejecutar un modelo de 8B con menor huella de pesos que la versión bf16 en GPUs con VRAM ajustada.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens sobre WikiText-2 raw test, ventanas no solapadas de 2048 tokens, y precisión MMLU 5-shot):

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperación MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo | 7,218 | +0,02 % | 0,6831 | 100,06 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 8 GB en int8 (9,2 GB de repositorio incluyendo ficheros auxiliares); las activaciones en bfloat16 añaden overhead según la longitud de contexto y el tamaño de lote.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM; el modelo cabe en GPUs de consumo con al menos 12-16 GB de VRAM (RTX 4090, RTX 4080, etc.), aunque el autor solo verifica vLLM 0.25.0.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y RTX 4080 (16 GB); no confirmado en la model card.
- Opciones de despliegue: vLLM (verificado, `vllm serve Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS`); otros motores no documentados. Al ser weight-only int8 con compressed-tensors, la compatibilidad con llama.cpp u Ollama no está confirmada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo | 8,03B | no disponible | W8A16 RTN int8 | 0,6831 | llama3.1 |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | 128.000 (base) | ninguna | 0,6827 | llama3.1 |
| Otros checkpoints PTQ-LSS (GPTQ / AWQ) | 8,03B | no disponible | W8/W4 GPTQ o AWQ | no disponible | llama3.1 |

La comparativa directa con alternativas de cuantización de Llama 3.1 8B producidas por otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está afinado ni evaluado para usos distintos de la simulación social; no debe asumirse calidad en producción.
- Riesgo de alucinación: heredado del modelo base Llama 3.1 Instruct; la cuantización no lo corrige.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.
- Idiomas soportados: no disponibles; no se confirma el multilingüismo del base.
- Licencia: Llama 3.1 Community License, con obligaciones de la Acceptable Use Policy de Meta; el uso comercial está sujeto a los términos de dicha licencia y a sus restricciones.
- Compatibilidad: solo verificada con vLLM 0.25.0; otros motores pueden no cargar el formato pack-quantized de compressed-tensors.
- La cuantización RTN sin calibración puede degradar tareas no medidas (código, matemáticas, contextos largos) aunque la perplejidad y MMLU se mantengan.
- Longitud de contexto efectiva no verificada en el checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
