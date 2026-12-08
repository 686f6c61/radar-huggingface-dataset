# Sultang116/Qwen3-8B-GPTQ-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W3A16-PTQ-LSS es una cuantizacion GPTQ weight-only de 3 bits (W3A16) del modelo Qwen/Qwen3-8B, publicada por el usuario Sultang116. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado cuyo proposito es servir como material de estudio sobre como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de los checkpoints principales W8A16 y W4A16 de un articulo en revision.

El modelo hereda la arquitectura y las capacidades del Qwen3-8B original (8.190.735.360 parametros, transformer denso) y conserva la licencia Apache-2.0. La cuantizacion se aplica solo a los pesos (activaciones en bfloat16), con enteros de 3 bits, tamano de grupo 128 y esquema simetrico, dejando `lm_head` en bfloat16. El repositorio ocupa 5,2 GB y esta pensado para ejecutarse con vLLM.

Su relevancia es acotada y de caracter investigador: no es un modelo de proposito general ni ha sido evaluado fuera del escenario de simulacion social. La model card reporta una perplexity de 11,410 en WikiText-2 (frente a 9,722 del base bf16, un incremento del 17,36%) y una precision MMLU 5-shot de 0,6580 (frente a 0,7494 del base, una recuperacion del 87,81%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ weight-only W3A16 (pesos int3, activaciones bf16), grupo 128, simetrico, `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (datos de calibracion en ingles, C4) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized`; libreria vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original, un transformer denso de aproximadamente 8,19 mil millones de parametros. Sobre esa base no se realiza entrenamiento adicional: la unica transformacion es una cuantizacion post-entrenamiento GPTQ de los pesos a enteros de 3 bits. Las activaciones permanecen en bfloat16 (esquema A16), de modo que el ahorro de memoria se concentra en el almacenamiento de pesos. La capa `lm_head` se excluye de la cuantizacion y se mantiene en bfloat16.

Los detalles del proceso de cuantizacion son: GPTQ con `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, observador `memoryless_minmax` y estrategia de grupo de tamano 128 con simetria. El conjunto de calibracion es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del articulo original de GPTQ. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la ejecucion recomendada es vLLM 0.25.0, que para este ancho de bit selecciona `HummingLinearKernel` en lugar del kernel Marlin (que solo admite pesos de 4 y 8 bits).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B base, aunque degradadas por la cuantizacion a 3 bits.
- Codigo y matematicas: capacidades heredadas del base, sin evaluacion especifica en esta cuantizacion.
- Tool calling / function calling: no evaluado en este checkpoint; se asume el soporte del base, no verificado.
- Agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Capacidades multilingues: no documentadas para esta cuantizacion; la calibracion se hizo solo en ingles.
- Modo thinking: no documentado en la informacion proporcionada.
- Vision o audio: no soportado (el base es un modelo de texto).

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como una de las variantes de ancho de bit (W3A16) para medir el impacto de la PTQ en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparandolo con el base bf16 y con las variantes W8A16, W6A16, W4A16 y W2A16. Es el proposito declarado del modelo.
- Reproducibilidad de resultados de investigacion: el autor publica `recipe.yaml`, `agent38_build.json` y hashes SHA-256, lo que permite reconstruir la cuantizacion y verificar la integridad del checkpoint en un entorno de laboratorio.
- Analisis de degradacion por ancho de bit: comparar la perplexity en WikiText-2 y la precision MMLU 5-shot frente al base para trazar curvas de degradacion a 3 bits dentro de un estudio mas amplio.
- Despliegue de bajo coste en vLLM para pruebas internas: el repositorio de 5,2 GB permite servir el modelo con `vllm serve` en entornos con memoria limitada, siempre con la advertencia de que la calidad esta degradada.
- Evaluacion comparativa de kernels de cuantizacion: al forzar `HummingLinearKernel` en vLLM, sirve para medir latencia y throughput de ese kernel frente a Marlin en anchos de 4 y 8 bits.
- Docencia y formacion: ejemplo practico de pipeline GPTQ con llm-compressor y compressed-tensors para explicar el flujo completo de cuantizacion weight-only con calibracion C4.

## Benchmarks y rendimiento

Resultados reportados en la model card (perplexity de tokens en WikiText-2 raw test con ventanas de 2048 tokens sin solapamiento y precision MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W3A16) | 11,410 | +17,36% | 0,6580 | 87,81% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5,2 GB, por lo que los pesos cuantizados a 3 bits caben en torno a 5-6 GB de VRAM; a ello hay que sumar la cache KV y el overhead del runtime de vLLM, que dependen de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para lotes pequenos; para produccion con lotes mayores, A100, H100 o L40S.
- GPU de consumo: cabe en tarjetas consumer de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090), siempre que se ajuste el uso de memoria de la cache KV.
- Opciones de despliegue: vLLM 0.25.0 con `HummingLinearKernel` (opcion documentada por el autor). No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-8B W3A16) | 8,19 B | no disponible | GPTQ W3A16 | 0,6580 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna | 0,7494 | Apache-2.0 | Hugging Face |
| Variantes W8A16 / W4A16 del mismo estudio | 8,19 B | no disponible | GPTQ W8A16 / W4A16 | no disponible | Apache-2.0 | repositorio del autor (no enlazado en la informacion) |

No se dispone de datos de benchmarks de otras alternativas de 8 B cuantizadas a 3 bits en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible de calidad: perplexity un 17,36% superior y recuperacion de MMLU del 87,81% respecto al base bf16; no es equivalente al modelo original.
- Proposito exclusivamente investigador: el autor indica que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas no esta caracterizado y puede degradarse mas que en ingles.
- Riesgo de alucinacion: inherente al modelo base, potencialmente agravado por la cuantizacion a 3 bits.
- Sesgos: no documentados especificamente para esta cuantizacion; se heredan los del Qwen3-8B base.
- Dependencia de versiones concretas: requiere vLLM 0.25.0 y compressed-tensors 0.19.0; otras versiones pueden no cargar el checkpoint o seleccionar un kernel distinto.
- Licencia Apache-2.0: permite uso comercial, pero al ser un checkpoint de investigacion sin evaluacion fuera de su dominio, su uso en produccion no esta respaldado por el autor.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
