# Sultang116/Qwen3-1.7B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) mediante AWQ en formato W4A16: pesos en enteros de 4 bits con grupos de 128 y esquema simetrico, mientras que las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene sin cuantizar. El resultado se almacena en el formato `pack-quantized` de la libreria compressed-tensors y esta pensado para cargarse con vLLM.

El modelo no es una version afinada ni mejorada de Qwen3-1.7B, sino un derivado experimental creado para un estudio sobre como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. El autor declara explicitamente que se trata de un checkpoint de investigacion, no evaluado para otros usos.

La relevancia practica es doble: por un lado ofrece una version de 4 bits de un modelo de 1.720.574.976 parametros que cabe holgadamente en GPUs de consumo; por otro, documenta con rigor el proceso (receta, datos de calibracion, hashes de integridad y perplejidad) de una cuantizacion AWQ reproducible sobre Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); pesos cuantizados con AWQ W4A16 |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | AWQ weight-only: pesos int4, group size 128, simetrico, observer `memoryless_minmax`; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (los datos de calibracion son C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1,7 mil millones de parametros. Este checkpoint no reentrena el modelo: aplica cuantizacion post-entrenamiento AWQ sobre el modelo base en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Los pesos se cuantizan a enteros de 4 bits con estrategia de grupo (tamano 128) y simetria, usando el observer `memoryless_minmax`; las activaciones no se cuantizan (A16, bfloat16) y la capa `lm_head` queda excluida de la cuantizacion.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. La calibracion empleo 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. Los ajustes AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar los valores de retorno), registrado en `agent30_build.json`. No se menciona RLHF, DPO ni datos de entrenamiento adicionales, ya que es un derivado cuantizado.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-1.7B original, si bien la cuantizacion a 4 bits puede degradar ligeramente tareas sensibles a precision numerica.
- Codigo y matematicas: disponibles como en el modelo base, no evaluadas especificamente en este checkpoint.
- Tool calling / function calling: no documentado en la informacion proporcionada para este derivado.
- Agentes y razonamiento multi-paso: no documentado; el modelo base Qwen3 soporta modos de razonamiento, pero este checkpoint no se ha evaluado para ello.
- Capacidades multilingues: no documentadas; los datos de calibracion son exclusivamente en ingles.
- Capacidad especial: ninguna propia; el interes esta en su comportamiento bajo cuantizacion para simulacion social.
- Inferencia eficiente: optimizado para vLLM con kernel Marlin, verificado con vLLM 0.25.0.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la PTQ weight-only (RTN, GPTQ, AWQ a 8 y 4 bits) altera el comportamiento en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento frente al modelo en bfloat16; se usaria como una de las condiciones experimentales del estudio.
- Despliegue de bajo coste en GPU de consumo: al ocupar aproximadamente 1,4 GB en el repositorio, permite servir un modelo de 1,7B en tarjetas con 6-8 GB de VRAM mediante vLLM, util para prototipos y demos.
- Generacion de texto a gran escala con requisitos de memoria reducidos: su formato W4A16 reduce el peso de los pesos en memoria frente al bfloat16, lo que facilita ejecutar muchas instancias en paralelo en un mismo nodo.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia AWQ 4 bits frente a variantes GPTQ o RTN del mismo modelo base en pipelines de evaluacion de perplejidad y calidad.
- Reproducibilidad de recetas: la publicacion de `recipe.yaml`, `agent30_build.json` y `SHA256SUMS` permite reproducir exactamente el proceso de cuantizacion en entornos de investigacion.
- Filtrado y clasificacion de texto ligera: para tareas de etiquetado o moderacion de baja complejidad donde el coste por token importa mas que la precision maxima, siempre validando la degradacion respecto al modelo base.

## Benchmarks y rendimiento

El unico dato cuantitativo publicado es la perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ).

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (AWQ W4A16) | 18,038 | +8,03 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4-1,8 GB para los pesos cuantizados, mas overhead de activaciones, cache KV y runtime de vLLM; en la practica, un despliegue en vLLM suele requerir del orden de 4-6 GB de VRAM dependiendo de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin para compressed-tensors en vLLM; tarjetas de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0 y kernel Marlin); no se documenta compatibilidad con llama.cpp, Ollama, TGI u otros motores, y el formato `pack-quantized` de compressed-tensors esta orientado a vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B AWQ W4A16) | 1,72B | no disponible | AWQ int4, W4A16 | 18,038 | Apache-2.0 |
| Qwen/Qwen3-1.7B (bf16) | 1,72B | no disponible | ninguna | 16,696 | Apache-2.0 |
| Otras variantes PTQ del estudio (RTN, GPTQ a 8 y 4 bits) | 1,72B | no disponible | RTN / GPTQ | no disponible | Apache-2.0 |

La comparativa se limita al modelo base y a las variantes del mismo estudio, ya que no se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor declara que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse su calidad para produccion general.
- Degradacion por cuantizacion: el incremento de perplejidad del +8,03 % frente al bfloat16 indica una perdida medible de calidad; tareas sensibles a precision (matematicas, codigo) pueden degradarse mas.
- Sesgos conocidos: no documentados; al heredar Qwen3-1.7B y calibrarse solo con C4 en ingles, los sesgos del modelo base y del corpus de calibracion persisten.
- Riesgo de alucinacion: no evaluado en este checkpoint; se mantiene el riesgo inherente al modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la informacion disponible y los datos de calibracion son exclusivamente en ingles, sin garantias sobre el comportamiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-1.7B y citar adecuadamente el origen.
- Compatibilidad de despliegue: el formato `pack-quantized` esta orientado a vLLM; otros motores pueden no cargarlo directamente.
- Integridad: verificar los hashes de `SHA256SUMS` y el `ckpt_sha` antes de usar el checkpoint en experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion (C4): https://huggingface.co/datasets/allenai/c4
