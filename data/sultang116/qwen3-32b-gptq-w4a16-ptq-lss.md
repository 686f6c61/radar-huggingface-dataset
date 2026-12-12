# Sultang116/Qwen3-32B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-GPTQ-W4A16-PTQ-LSS es una versión cuantizada del modelo Qwen/Qwen3-32B, publicada por el usuario Sultang116. Se trata de una cuantización de solo pesos (weight-only) en 4 bits mediante GPTQ, manteniendo las activaciones en bfloat16 (esquema W4A16). El checkpoint forma parte de una colección controlada de modelos cuantizados construida para estudiar cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulación social (por ejemplo, predicción de respuestas a encuestas y de efectos de tratamiento).

El modelo base Qwen3-32B es un transformer denso de 32.762 millones de parámetros desarrollado por Alibaba Qwen, con licencia Apache-2.0. Esta variante conserva esa licencia y está empaquetada en formato compressed-tensors `pack-quantized`, pensada para servirse con vLLM. El repositorio ocupa 19,2 GB, lo que refleja la reducción de huella frente al base en bfloat16.

Su relevancia es fundamentalmente investigadora: no es un modelo afinado ni evaluado para uso general, sino una celda de un grid experimental. Aun así, al ser una cuantización W4A16 de un modelo de 32B con licencia permisiva, resulta útil para despliegues con restricciones de VRAM que necesiten las capacidades del Qwen3-32B original. El autor reporta un aumento de perplejidad de solo +3,15 % respecto al base en bfloat16 sobre WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, group size 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` excluido en bfloat16 |
| Idiomas soportados | no disponibles en la model card (heredados del base Qwen3-32B) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del Qwen3-32B en su revisión `9216db5781bf21249d130ec9da846c4624c16137`. La arquitectura subyacente es la del Qwen3-32B, un transformer denso de 32.762 millones de parámetros; la model card no detalla la composición del dataset de preentrenamiento ni si el base usó RLHF o DPO, por lo que esos datos se consideran no disponibles en esta ficha.

La innovación técnica de esta variante está en el proceso de cuantización. Se aplicó GPTQ con pesos en enteros de 4 bits, agrupados de 128 en 128 y simétricos, usando el observer `memoryless_minmax`. Las activaciones no se cuantizan (permanecen en bfloat16), configurando un esquema weight-only A16. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyección de salida. Los ajustes de GPTQ incluyen `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La calibración se realizó con C4 en inglés (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens usando ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verificó con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-32B base, aunque la model card no las enumera explícitamente.
- Código y matemáticas: presumiblemente soportadas por el base, si bien no se documentan en esta ficha por falta de datos en la información proporcionada.
- Tool calling / function calling: no documentado en la model card; se desconoce si el proceso de cuantización lo preserva.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas no figuran en la información disponible.
- Modo thinking: no documentado en la model card de esta variante.
- Visión y audio: no disponibles (el base Qwen3-32B es un modelo de texto).

## Casos de uso

- Estudio de cuantización post-entrenamiento: el caso de uso principal declarado por el autor. Se emplea como una celda del grid PTQ-LSS para medir cómo la cuantización W4A16 altera las predicciones en tareas de simulación social, comparándolo con el base en bfloat16 y con otras variantes (RTN, AWQ, 8 bits y 4 bits).
- Predicción de respuestas a encuestas: el checkpoint se usó para evaluar si un modelo cuantizado reproduce las distribuciones de respuesta del base en escenarios de encuesta, lo que permite valorar la viabilidad de desplegar versiones reducidas en estudios de opinión.
- Predicción de efectos de tratamiento: dentro del mismo estudio, sirve para medir si la cuantización introduce sesgos en la estimación de efectos causales simulados, un caso concreto de validación metodológica.
- Despliegue con VRAM limitada: al reducir los pesos a 4 bits (repositorio de 19,2 GB), permite servir un modelo de 32B en GPUs donde el bfloat16 no cabría, usando vLLM con el kernel Marlin.
- Servicio de inferencia de texto general: con `vllm serve Sultang116/Qwen3-32B-GPTQ-W4A16-PTQ-LSS` se puede levantar un endpoint compatible con la API de vLLM para generación de texto, siempre que el caso no requiera garantías de calidad no evaluadas.
- Investigación reproducible en cuantización: los ficheros `SHA256SUMS`, `recipe.yaml` y `agent30_build.json` permiten reproducir exactamente el proceso y verificar la integridad del checkpoint, algo útil en experimentos que necesitan trazabilidad.

## Benchmarks y rendimiento

El autor solo reporta perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Perplejidad de tokens | Aumento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (GPTQ W4A16) | 7,848 | +3,15 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,2 GB en pesos cuantizados; en la práctica se necesita margen adicional para el KV cache y las activaciones en bfloat16, por lo que conviene prever al menos 24-32 GB de VRAM según longitud de contexto y lote.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegues cómodos; una RTX 4090 (24 GB) puede ser ajustada y dependerá del contexto y del tamaño de lote.
- ¿Cabe en GPU de consumo? Sí, en GPUs de 24 GB como la RTX 4090 o la RTX 3090, con contexto y lote moderados; en GPUs de 16 GB no cabría con holgura.
- Opciones de despliegue: vLLM (verificado con la versión 0.25.0 y kernel Marlin, según la model card); el formato compressed-tensors está pensado para vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B GPTQ W4A16) | 32,76B | no disponible | GPTQ W4A16, int4 grupo 128 | Apache-2.0 | Hugging Face, 27 descargas |
| Qwen/Qwen3-32B (bf16) | 32,76B | no disponible en esta ficha | bfloat16 | Apache-2.0 | Hugging Face (oficial) |
| Otras celdas de la coleccion PTQ-LSS (RTN / AWQ, 8 y 4 bits) | 32,76B (segun celda) | no disponible | RTN, AWQ, 8/4 bits | Apache-2.0 | Coleccion PTQ-LSS del autor |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. La referencia más directa es el propio base en bfloat16, frente al que este checkpoint pierde un 3,15 % de perplejidad a cambio de reducir el peso del repositorio a 19,2 GB.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor declara explícitamente que no está afinado ni evaluado para usos distintos del estudio de simulación social; no debe asumirse calidad en tareas generales sin validación propia.
- Degradación por cuantización: se documenta un aumento de perplejidad del +3,15 % frente al bfloat16; en tareas sensibles (razonamiento, matemáticas, código) la degradación puede ser mayor y no está medida.
- Sesgos: la model card no documenta sesgos conocidos; los heredados del Qwen3-32B base no se detallan en la información disponible.
- Riesgo de alucinación: no evaluado en esta variante; se desconoce el impacto de la cuantización en la tasa de alucinación.
- Idiomas: no se especifican los idiomas soportados; la calibración se hizo solo con C4 en inglés, lo que puede afectar más a idiomas distintos del inglés.
- Contexto: la longitud de contexto no figura en la model card; debe consultarse la del base Qwen3-32B antes de desplegar.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un derivado cuantizado conviene revisar también las condiciones del modelo base y citar correctamente.
- Compatibilidad: verificado con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia no están garantizados.
- Integridad: el autor publica `ckpt_sha` y `SHA256SUMS`; conviene verificar los hashes antes de usar el checkpoint en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración (C4): https://huggingface.co/datasets/allenai/c4
