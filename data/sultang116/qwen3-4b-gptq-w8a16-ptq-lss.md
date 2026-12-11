# Sultang116/Qwen3-4B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion GPTQ weight-only en 8 bits (W8A16) generada con llm-compressor y compressed-tensors, pensada como una celda mas dentro de una rejilla experimental controlada sobre cuantizacion post-entrenamiento (PTQ) y su efecto en simulacion social basada en LLM. No es un modelo nuevo ni afinado: es una derivacion directa del Qwen3-4B en bfloat16, con licencia Apache-2.0 heredada.

El modelo base Qwen3-4B es un transformer denso de 4.022.468.096 parametros (segun los safetensors del repo), con capacidad de razonamiento, generacion de codigo y soporte multilingue. Esta version mantiene la misma arquitectura y pesos en 8 bits para las capas lineales, dejando `lm_head` en bfloat16 y las activaciones sin cuantizar. El repo ocupa 4,5 GB, lo que supone una reduccion sustancial frente a los aproximadamente 8 GB del base en bf16.

La relevancia de este checkpoint es metodologica: forma parte de la coleccion PTQ-LSS, donde todos los checkpoints se generan con la misma receta, datos de calibracion y versiones de herramientas, variando solo el metodo (RTN, GPTQ, AWQ), el bit-width y el modelo base. Esto permite aislar el efecto de la cuantizacion como variable independiente. La model card reporta una perplejidad de 13,642 en WikiText-2 frente a 13,645 del bf16, es decir, una variacion de -0,02 %. No obstante, el propio autor lo declara como checkpoint de investigacion, no evaluado para usos generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | GPTQ weight-only 8 bits (W8A16), grupo 128, simetrico, `memoryless_minmax`; activaciones en bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-4B original: un transformer denso de aproximadamente 4.000 millones de parametros. No se ha reentrenado ni afinado; el proceso aplicado es exclusivamente de cuantizacion post-entrenamiento. La cuantizacion GPTQ se aplico con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, usando `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Solo se cuantizan los pesos de las capas lineales a enteros de 8 bits con estrategia de grupo de tamano 128 y simetria; las activaciones permanecen en bfloat16 (weight-only, A16). La capa `lm_head` queda excluida y se conserva en bfloat16.

Los datos de calibracion son C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens tomadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. El checkpoint se ha verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. La model card incluye un fingerprint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS` para verificar la integridad de los archivos.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-4B base, incluyendo modos de razonamiento del modelo original.
- Generacion de codigo y matematicas: el modelo base esta entrenado para tareas de programacion y resolucion de problemas matematicos.
- Soporte multilingue: heredado del base, aunque la informacion disponible no detalla la lista de idiomas.
- Tool calling y function calling: capacidad del Qwen3-4B base, no reevaluada en esta version cuantizada.
- Razonamiento multi-paso y uso como agente: potencialmente disponible por herencia del base, sin evaluacion especifica en el checkpoint cuantizado.
- Inferencia eficiente: compatible con vLLM y el kernel Marlin para decodificacion de alto rendimiento con pesos de 8 bits.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la cuantizacion weight-only (RTN, GPTQ, AWQ a 8 y 4 bits) altera el comportamiento del LLM en tareas de simulacion social, como prediccion de respuestas a encuestas y de efectos de tratamiento, comparado con el base en bfloat16.
- Reproducibilidad de experimentos de PTQ: al formar parte de una rejilla controlada con receta, calibracion y herramientas identicas, permite reproducir y comparar resultados entre metodos de cuantizacion manteniendo el resto de variables fijas.
- Despliegue con vLLM en entornos con VRAM limitada: el checkpoint se sirve directamente con `vllm serve` y ocupa aproximadamente 4,5 GB en disco, lo que facilita su ejecucion en GPUs con menos memoria que las necesarias para el base en bf16.
- Evaluacion de degradacion por cuantizacion: util para medir perplejidad y calidad en tareas downstream frente al bf16 y decidir si el ahorro de memoria justifica el uso en produccion.
- Prototipado de pipelines de generacion de texto en investigacion: al ser un modelo de 4B con licencia Apache-2.0, sirve para experimentar con generacion, razonamiento y codigo en entornos academicos sin restricciones de licencia.
- Baseline en estudios de eficiencia: como celda W8A16 dentro de la coleccion PTQ-LSS, sirve de referencia intermedia entre el bf16 y las variantes de 4 bits para analizar el compromiso calidad/memoria.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Este modelo (W8A16) | 13,642 | -0,02 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 4,5 GB; con overhead de runtime y cache KV, se puede estimar un uso de VRAM en torno a 6-8 GB dependiendo de la longitud de contexto y del tamano de lote.
- GPU recomendadas: tarjetas con al menos 8-12 GB de VRAM para uso comodo; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090, siempre que el contexto y el lote no sean muy grandes.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); el formato compressed-tensors `pack-quantized` esta pensado para vLLM. No se menciona compatibilidad con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B W8A16) | 4,02 B | no disponible | GPTQ W8A16, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B (bf16) | 4,02 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS | 4,02 B (y otros bases) | no disponible | RTN / GPTQ / AWQ a 8 y 4 bits | Apache-2.0 | Hugging Face |

La comparacion principal es contra el base en bf16, del que solo difiere en la cuantizacion de pesos. Frente a las variantes de 4 bits de la misma coleccion, este checkpoint ofrece mayor fidelidad al base a costa de mayor uso de memoria. No se dispone de datos de benchmarks que permitan comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como no afinado ni evaluado para usos distintos del estudio de cuantizacion en simulacion social.
- Riesgo de alucinacion: inherente al Qwen3-4B base; la cuantizacion puede alterar ligeramente el comportamiento, aunque la perplejidad medida no muestra degradacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del base y los de los datos de calibracion C4 en ingles.
- Limitaciones de idioma: la calibracion se hizo solo con C4 en ingles, lo que puede afectar de forma desigual al rendimiento en otros idiomas; no se detalla la lista de idiomas soportados.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribucion; se hereda del Qwen3-4B.
- Compatibilidad: el formato compressed-tensors `pack-quantized` esta orientado a vLLM; no se garantiza su carga en otros runtimes.
- Verificacion de integridad: conviene comprobar los hashes de `SHA256SUMS` y el `ckpt_sha` antes de usar el checkpoint en produccion.
- Contexto: no se especifica en la informacion proporcionada la longitud de contexto efectiva de esta version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
