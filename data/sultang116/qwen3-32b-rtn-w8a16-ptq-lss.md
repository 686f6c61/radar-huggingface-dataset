# Sultang116/Qwen3-32B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion de solo pesos (weight-only) en 8 bits con activaciones en 16 bits (W8A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion) sobre los pesos originales en bfloat16. El resultado se almacena en el formato `pack-quantized` de la libreria compressed-tensors y esta pensado para cargarse con vLLM.

El modelo no busca ser una version "mejorada" del original, sino una celda dentro de un conjunto controlado de checkpoints (la coleccion PTQ-LSS) construido para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulacion social. Todos los checkpoints de la coleccion se generaron con la misma receta, los mismos datos de calibracion y las mismas versiones de herramientas, variando unicamente el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

La relevancia practica es doble: por un lado, ofrece una version de 8 bits de Qwen3-32B con una degradacion de perplejidad practicamente nula (+0,03 % frente al bf16), lo que lo hace util como sustituto casi exacto del modelo original con menor huella de almacenamiento; por otro, documenta de forma rigurosa la receta, la huella criptografica del checkpoint y las herramientas empleadas, algo poco habitual en checkpoints cuantizados de la comunidad. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivado de Qwen/Qwen3-32B |
| Parametros totales | 9.601.701.760 (segun safetensors; el modelo base Qwen3-32B declara 32B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-32B) |
| Tipos de cuantizacion | W8A16: pesos int8, grupo de 128, simetrico, observer `memoryless_minmax`; activaciones en bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-32B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3-32B en su revision `9216db5781bf21249d130ec9da846c4624c16137`. La arquitectura subyacente es la de Qwen3-32B (transformer decoder-only con atencion y capas densas), pero este repositorio no aporta informacion adicional sobre la arquitectura interna, los datos de preentrenamiento ni el proceso de alineacion del modelo base.

La innovacion tecnica de este checkpoint esta en el procedimiento de cuantizacion: RTN (round-to-nearest) sin calibracion, aplicado capa a capa con cuantizacion de grupo de tamano 128, simetrica y con observer `memoryless_minmax`. Los pesos se almacenan como enteros de 8 bits y las activaciones permanecen en bfloat16, de modo que el ahorro es fundamentalmente de memoria de pesos. La capa `lm_head` se excluye de la cuantizacion y se mantiene en bfloat16. El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifica que el modelo carga y genera con vLLM 0.25.0 usando el kernel Marlin. El repositorio incluye la receta exacta (`recipe.yaml`), metadatos de construccion (`agent30_build.json`), hashes SHA-256 por fichero (`SHA256SUMS`) y una huella global del checkpoint (`ckpt_sha`).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-32B original, incluyendo el modo de razonamiento con etiquetas think que caracteriza a la familia Qwen3.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no reevaluadas en este checkpoint.
- Soporte multilingue: heredado del modelo base; el repositorio no documenta la lista concreta de idiomas.
- Tool calling y function calling: presumiblemente disponible por herencia de Qwen3-32B, aunque no se verifica en la model card.
- Uso en simulacion social: el checkpoint esta disenado y evaluado especificamente para tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Estudio de robustez frente a cuantizacion: servir como celda de control en experimentos que comparan RTN, GPTQ y AWQ a 8 y 4 bits sobre el mismo modelo base, midiendo el impacto en tareas de simulacion social.
- Simulacion social basada en LLM: usar el checkpoint para generar respuestas sinteticas a encuestas o predecir efectos de tratamiento en cohortes simuladas, aprovechando que la degradacion de perplejidad es minima (+0,03 %) y por tanto el sesgo introducido por la cuantizacion es despreciable.
- Servicio de inferencia economico de Qwen3-32B: desplegar una version de 8 bits con vLLM y kernel Marlin para reducir el uso de memoria de pesos manteniendo practicamente el comportamiento del bf16.
- Sustitucion directa en pipelines existentes: al cargarse con `vllm serve` y mantener el mismo tokenizador y la misma interfaz que Qwen3-32B, puede reemplazar al modelo original en pipelines ya construidos sobre vLLM.
- Reproducibilidad de experimentos: el repositorio incluye receta, hashes y metadatos de construccion, lo que permite reconstruir el checkpoint y verificar su integridad en estudios academicos.
- Evaluacion de sesgos inducidos por cuantizacion: comparar las distribuciones de respuesta del modelo cuantizado frente al bf16 en tareas sensibles (por ejemplo, opinion o actitudes) para detectar si la cuantizacion altera sistematicamente las salidas.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Perplejidad de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (W8A16 RTN) | 7,610 | +0,03 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,8 GB, por lo que se necesita al menos ese espacio para los pesos, mas el espacio para el KV cache y las activaciones en bfloat16.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 48 GB de memoria para ejecutar con comodidad y contexto amplio; una RTX 6000 Ada (48 GB) o A6000 (48 GB) podria alojar los pesos, aunque el margen para KV cache sera limitado.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) sin tecnicas adicionales de offloading, ya que los pesos solos superan los 34 GB.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); el formato compressed-tensors `pack-quantized` no es compatible directamente con llama.cpp u Ollama sin conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-RTN-W8A16-PTQ-LSS | 9,6 B declarados en safetensors (base 32B) | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32B | no disponible | ninguna | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (GPTQ, AWQ) | mismo base | no disponible | W8/W4 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas; la unica comparacion cuantitativa publicada es la perplejidad frente al bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse un rendimiento equivalente al original en otras tareas sin validacion.
- Discrepancia en el numero de parametros: los safetensors declaran 9.601.701.760 parametros frente a los 32B del modelo base, lo que sugiere un posible problema de recuento o de empaquetado en el repositorio; conviene verificar la integridad con `SHA256SUMS` y `ckpt_sha` antes de usarlo en produccion.
- Riesgo de alucinacion: heredado de Qwen3-32B; la cuantizacion no corrige ni agrava este comportamiento de forma documentada.
- Sesgos: no se documentan sesgos especificos, pero al ser una cuantizacion de un modelo entrenado con datos web, conserva los sesgos del original; el estudio para el que se creo sugiere que la cuantizacion puede alterar sutilmente las distribuciones de salida en tareas sociales.
- Idiomas y contexto: no se documentan en la model card; deben consultarse en la ficha de Qwen3-32B.
- Compatibilidad: el formato compressed-tensors `pack-quantized` limita el despliegue a vLLM y herramientas compatibles; no es directamente utilizable en llama.cpp.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen3-32B se heredan las condiciones y avisos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
