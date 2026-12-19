# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0

## Resumen

`Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic (@Josephrp) en el marco de la White Circle Halo Competition (track `ft-hf`, fecha limite 10 de diciembre de 2026).

El adaptador esta especializado en tareas de escritura de kernels sobre el esquema `task.yml` de gpu-mode, cubriendo familias de carga de trabajo como softmax, layernorm, gelu, matmul, attention y reduce. Cada tarea se genera de forma procedural con una semilla fija (`competition/kernelgen2.py`, semilla 90417), y familias completas de workloads se excluyen del entrenamiento para medir generalizacion real mediante pass@1 sobre problemas no vistos.

Su relevancia es acotada pero clara: es un experimento de post-entrenamiento con RL (GRPO, 30 pasos, 2 generaciones por prompt, batch 2) enfocado en codigo de bajo nivel para GPU, con evaluacion reproducible mediante un juez externo compatible con OpenAI. El adaptador se distribuye bajo Apache-2.0, mientras que los pesos base de Qwen3-4B-Instruct-2507 mantienen sus propios terminos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; no se indica rango ni numero de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); los pesos base se rigen por la licencia de Qwen3-4B-Instruct-2507 |
| Formato de pesos | PEFT / LoRA (libreria `peft`); no se indica formato de fichero concreto |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |
| Dataset de entrenamiento | Tonic/halo-kernel-mt-data (generado proceduralmente, semilla 90417) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `Qwen3-4B-Instruct-2507`, un transformer de 4.000 millones de parametros de la familia Qwen3. El adaptador se entrena con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo que optimiza la politica del modelo comparando generaciones dentro de un grupo. En esta variante concreta ("VCV alpha 0"), la control variate a nivel de secuencia del verificador resta `alpha * (proxy_q - mean(proxy_q))` a la ventaja leave-one-out; con `alpha=0` el entrenamiento se reduce a GRPO plano.

Los datos de entrenamiento son instancias generadas proceduralmente por `competition/kernelgen2.py` con semilla 90417, sin uso de datasets de terceros como gpu-mode/reference-kernels, KernelBench o KernelBook (lo que evita obligaciones de licencias de reciprocidad). La configuracion del run es: 30 pasos, 2 generaciones por prompt, batch de 2. El commit del repositorio es `446fd58a09609c6891786f80dd7f2be333bdf24c` y el job de HF Jobs es `6b173a0bd4e4160c761d78b6`. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo de kernels de GPU en el esquema `task.yml` de gpu-mode.
- Cobertura de familias de workload: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento orientado a codigo de bajo nivel (optimizacion de kernels).
- Generacion de texto en ingles (unico idioma declarado).
- Evaluacion mediante pass@1 sobre familias de workload no vistas en entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de kernels de softmax para inferencia: el adaptador puede producir implementaciones de softmax en el esquema `task.yml` a partir de una especificacion de tarea, util para prototipar kernels rapidos antes de optimizacion manual.
- Sintesis de kernels de layernorm y gelu: permite generar variantes de estos operadores para experimentar con fusiones o reescrituras de bajo nivel en pipelines de entrenamiento.
- Benchmarking de generalizacion en escritura de kernels: sirve como referencia para medir pass@1 en familias de workload no vistas, comparando el adaptador frente al modelo base.
- Investigacion en RL para codigo: el run con GRPO y VCV permite estudiar el efecto de la control variate (`alpha=0` frente a otros valores) en tareas de generacion de kernels.
- Evaluacion reproducible via juez externo: el comando `competition.eval_kernel_api` con proveedor OpenRouter y `--holdout 8 --seed 90417` permite reproducir la evaluacion sin necesidad de GPU.
- Generacion de kernels de matmul y attention: aplicable a la exploracion de implementaciones alternativas de operadores de algebra lineal para acelerar cargas de trabajo de ML.
- Educacion y analisis de codigo GPU: util para generar ejemplos de kernels en el esquema gpu-mode y estudiar patrones de implementacion.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre familias de workload no vistas (holdout de `kernelgen2`, 8 casos, servido con SGLang), pero los valores no estan publicados: remiten a los run logs.

| Modelo | pass@1 (holdout) |
|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | ver run logs |
| este adaptador (seed 90417, alpha 0) | ver run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base Qwen3-4B y de la cuantizacion elegida).
- GPU recomendadas: no disponible; el modelo base de 4B puede ejecutarse en GPU consumer, pero no se especifican requisitos concretos.
- Despliegue: se menciona SGLang para servir el modelo en la evaluacion; tambien es compatible con proveedores OpenAI-compatible (OpenRouter) segun el comando de evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para generacion de kernels de GPU entrenados con RL).

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para tareas de generacion de kernels de GPU en el esquema `task.yml` de gpu-mode; su utilidad fuera de ese dominio no esta documentada.
- Idioma: solo se declara soporte de ingles.
- Resultados no publicados: los valores de pass@1 en holdout remiten a los run logs y no estan incluidos en la model card, por lo que no es posible verificar el rendimiento real a partir de la informacion disponible.
- Entrenamiento corto: 30 pasos con batch 2 y 2 generaciones por prompt; el alcance del ajuste es limitado.
- Licencia: el adaptador es Apache-2.0, pero los pesos base de Qwen3-4B-Instruct-2507 tienen sus propios terminos que deben respetarse en uso comercial.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo de codigo, puede producir kernels sintacticamente validos pero incorrectos; se recomienda verificacion con el juez (`competition.eval_kernel_api`) antes de usar en produccion.
- Estado del proyecto: la model card indica que el entrenamiento y la evaluacion estaban en curso en el momento de la actualizacion (2026-12-12), por lo que los resultados pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: Tonic/halo-kernel-mt-data (referenciado en la model card, sin URL directa proporcionada)
- Repositorio del proyecto: `Josephrp/halo-1` (rama `submission`), referenciado en la model card sin URL directa proporcionada
- Demo / resultados en vivo: `Tonic/halo-demo-v1` (referenciado en la model card, sin URL directa proporcionada)
