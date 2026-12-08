# Sultang116/Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-0.6B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits mediante GPTQ, con activaciones en bfloat16, generada con la libreria llm-compressor 0.14.0.1 y empaquetada en formato compressed-tensors. El modelo base es un transformer denso de 596.049.920 parametros (aproximadamente 0,6 mil millones) con licencia Apache-2.0.

El proposito declarado por el autor es estrictamente de investigacion: medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. No es un modelo afinado ni evaluado para otros usos.

Su relevancia actual es acotada y muy especifica: sirve como artefacto reproducible para estudiar el impacto de la cuantizacion en un modelo pequeno de la familia Qwen3, con receta, datos de calibracion y huellas de integridad publicadas. No debe confundirse con una release orientada a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo de 128, simetrico; activaciones bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen3-0.6B en la revision `c1899de289a04d12100db370d81485cdf75e47ca`, un transformer denso de 0,6 mil millones de parametros. No se ha reentrenado ni afinado: la unica transformacion es la cuantizacion post-entrenamiento de los pesos.

La receta GPTQ aplica cuantizacion de 4 bits enteros con estrategia de grupo de tamano 128, simetrica, con observador `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La capa `lm_head` queda excluida y se mantiene en bfloat16. La calibracion usa 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. El autor publica ademas una huella del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones en la medida en que lo soporte el modelo base.
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas ni evaluadas.
- Capacidades multilingues: no documentadas; la calibracion se hizo solo con datos en ingles.
- Modo thinking (etiquetas think): propio del modelo base Qwen3, no verificado en este checkpoint cuantizado.
- Vision y audio: no soportados.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso declarado por el autor. Permite comparar el comportamiento del modelo int4 frente al bfloat16 en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, aislando el efecto de la cuantizacion.
- Reproduccion de experimentos de PTQ: al publicarse receta, datos de calibracion y hashes, sirve para replicar resultados de GPTQ W4A16 sobre un modelo pequeno y verificar la degradacion medida en perplejidad.
- Pruebas de integracion con vLLM: el checkpoint esta verificado con vLLM 0.25.0 y kernel Marlin, por lo que es util para validar pipelines de despliegue de modelos cuantizados con compressed-tensors.
- Experimentos de bajo coste en hardware modesto: con 0,5 GB de repo y pesos int4, cabe en GPUs de consumo para pruebas de inferencia y generacion de texto a pequena escala.
- Comparativas de metodos de cuantizacion: al formar parte de un conjunto (RTN, GPTQ, AWQ a 8 y 4 bits) sobre el mismo modelo base, permite tablas comparativas controladas de perplejidad y comportamiento.
- Docencia y demostraciones: modelo pequeno y ligero para ilustrar el flujo llm-compressor a compressed-tensors a vLLM en entornos de aprendizaje.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (GPTQ W4A16) | 28,057 | +33,92 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB para los pesos int4 mas overhead de activaciones en bfloat16 y cache KV; el consumo real depende de la longitud de contexto y del batch.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin en vLLM (por ejemplo, A100, H100, L40S) para el maximo rendimiento; tambien funciona en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, dado el tamano reducido del modelo.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor, con kernel Marlin). El formato compressed-tensors `pack-quantized` limita el uso directo con llama.cpp u Ollama, que no estan verificados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo | 596 M | no disponible | GPTQ W4A16 | 28,057 | Apache-2.0 |
| Qwen/Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna | 20,950 | Apache-2.0 |
| Otras variantes RTN/AWQ del mismo estudio | 596 M | no disponible | RTN/AWQ 4 y 8 bits | no disponible | Apache-2.0 |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de calidad: la perplejidad sube un 33,92 % respecto al modelo base en bfloat16, un incremento considerable para un modelo ya de por si pequeno.
- Modelo de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe usarse en produccion sin validacion propia.
- Riesgo de alucinacion: elevado por el tamano reducido del modelo base y agravado por la cuantizacion; no hay evaluaciones de fidelidad publicadas.
- Sesgos: no documentados; la calibracion con C4 en ingles puede introducir sesgos de dominio e idioma.
- Limitaciones de idioma: sin datos de evaluacion multilingue; el uso principal previsto es en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y el autor no garantiza idoneidad para produccion.
- Compatibilidad de despliegue: el formato compressed-tensors `pack-quantized` esta verificado solo con vLLM 0.25.0; otros motores de inferencia no estan soportados de forma confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
