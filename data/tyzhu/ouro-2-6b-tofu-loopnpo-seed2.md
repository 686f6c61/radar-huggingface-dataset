# tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed2

## Resumen

Ouro-2.6B-TOFU-LoopNPO-seed2 es un checkpoint de investigacion derivado de ByteDance/Ouro-2.6B, un modelo de lenguaje de 2.667.974.657 parametros basado en un transformer con pesos compartidos entre bucles (looped transformer). Lo publica el usuario tyzhu (Tongyao Zhu) como artefacto del articulo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" (arXiv:2612.49111), y aplica un proceso de machine unlearning sobre el conjunto sintetico TOFU (forget10) mediante LoopNPO, una variante de Negative Preference Optimization que promedia las perdidas de los bucles 1, 2, 3 y 4.

El problema que aborda es el olvido desigual en modelos con pesos compartidos: al aplicar unlearning, distintos bucles pueden retener conocimiento de forma distinta. Este checkpoint, entrenado durante 130 pasos con semilla de unlearning 2, consigue residuales de 0.002, 0.024, 0.029 y 0.038 en los bucles 1 a 4 (por debajo del umbral 0.10 que los autores consideran "bucle borrado"). Es relevante para investigacion en unlearning reproducible y en analisis de arquitecturas recurrentes con pesos atados.

Se distribuye con licencia Apache 2.0, requiere codigo personalizado (`trust_remote_code=True`) y solo soporta ingles. Los pesos se almacenan en FP32 (10.7 GB en el repositorio del Hub). El autor indica explicitamente que es un artefacto de investigacion no destinado a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con pesos compartidos entre bucles (custom_code de Ouro) |
| Parametros totales | 2.667.974.657 |
| Parametros activos | no disponible (no es MoE; pesos compartidos entre iteraciones del mismo bloque) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32; el codigo de ejemplo usa bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (almacenados en FP32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Ouro de ByteDance: un transformer en el que un mismo conjunto de pesos se aplica de forma iterativa en varios bucles (hasta 4 en los readouts documentados), de modo que la computacion efectiva se escala ejecutando mas pasadas del mismo bloque en lugar de anadir capas con parametros nuevos. El checkpoint conserva los pesos del modelo base salvo el ajuste derivado del unlearning y el reentrenamiento de la puerta de salida (_exit gate_), una unica capa lineal que se reajusta para que la distribucion de salida coincida con la del modelo original; segun el autor, este reajuste no altera las salidas cuando se lee a bucles fijos 1 a 4.

El entrenamiento de unlearning se realizo sobre el conjunto locuslab/TOFU (forget10) durante 130 pasos con semilla 2, optimizando LoopNPO: la perdida NPO se calcula en cada uno de los bucles 1, 2, 3 y 4 y se promedia, de forma que todos los bucles reciben senal de olvido. Se reportan residuales (fraccion de la ventaja del modelo original sobre el modelo retain que permanece en el conjunto forget) de 0.002, 0.024, 0.029 y 0.038 en los bucles 1 a 4, frente a 0.001, 0.028, 0.032 y 0.041 del run del articulo. Este checkpoint es un reentrenamiento con los mismos ajustes y semilla, ya que los pesos originales del run del articulo no estan disponibles. No se documentan datos sobre el preentrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de conversacion (tag `conversational`).
- Lectura de logits en distintos bucles (1, 2, 3 y 4) mediante la funcion `readouts` del paquete looped-unlearning, lo que permite analizar la evolucion de la prediccion con cada pasada.
- Capacidad de _machine unlearning_: el checkpoint esta optimizado para olvidar los autores ficticios del split forget10 de TOFU en todos los bucles.
- No se documentan capacidades de razonamiento avanzado, matematicas, generacion de codigo, tool calling, uso de agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como referencia reproducible para comparar metodos de olvido (NPO frente a LoopNPO) en arquitecturas con pesos compartidos, con residuales medidos por bucle.
- Estudio del olvido desigual en modelos recurrentes: evaluar con `readouts` como cambia la prediccion de tokens entre los bucles 1 a 4 en preguntas sobre autores olvidados y retenidos, gracias a la API por bucle del paquete looped-unlearning.
- Analisis de la puerta de salida: verificar experimentalmente que el reajuste de la capa lineal de salida no afecta a las salidas a bucles fijos, reproduciendo la afirmacion del autor con particiones de validacion de TOFU.
- Reproducibilidad de articulos: replicar el run seed 2 del articulo arXiv:2612.49111 con exactamente los mismos cambios de pesos y comprobar los residuales reportados (0.002, 0.024, 0.029, 0.038).
- Baseline para nuevas tecnicas de unlearning: emplearlo como linea base de "olvido completo" al desarrollar metodos que actuen sobre un subconjunto de bucles en lugar de promediar sobre todos.
- Auditoria de privacidad y memorizacion: compararlo con el checkpoint retain90 y con las variantes NPO4 para medir la complementariedad entre olvido y retencion en tareas de pertinencia (pertinence) del benchmark TOFU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tasa de conocimiento residual en el conjunto forget de TOFU, por bucle:

| Metrica | Loop 1 | Loop 2 | Loop 3 | Loop 4 |
|---|---:|---:|---:|---:|
| Residual (este checkpoint, seed 2) | 0.002 | 0.024 | 0.029 | 0.038 |
| Residual (run del articulo, seed 2) | 0.001 | 0.028 | 0.032 | 0.041 |

Umbral de bucle borrado segun los autores: residuo medio entre semillas <= 0.10. No se aportan cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5.5-6 GB solo para pesos, mas activaciones y cache KV (del orden de 8-10 GB en total para prompts cortos).
- En FP32, como se almacena el checkpoint: aproximadamente 10.7 GB solo para pesos, mas overhead (del orden de 12-14 GB).
- GPU recomendadas: A100, H100, L40S o L4; el modelo es pequeno para datacenter y no requerira su configuracion mas alta.
- Cabe en GPU de consumo: si, en RTX 4080/4090 (16-24 GB) en bfloat16 o FP32, y en RTX 3060/4060 Ti (12-16 GB) con holgura limitada en FP32.
- Opciones de despliegue: transformers (probado con transformers==4.57.1) con `trust_remote_code=True`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para modelos de la misma categoria (transformer con pesos compartidos y unlearning en TOFU) aparte de las demas variantes del propio estudio:

| Modelo | Parametros | Contexto | Residual loops 1-4 (seed 2) | Licencia |
|---|---|---|---|---|
| tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed2 | 2.67B | no disponible | 0.002 / 0.024 / 0.029 / 0.038 | apache-2.0 |
| tyzhu/Ouro-2.6B-TOFU-NPO4-seed2 | no disponible | no disponible | no disponible | apache-2.0 |
| tyzhu/Ouro-2.6B-TOFU-retain90 | no disponible | no disponible | no disponible | apache-2.0 |
| tyzhu/Ouro-2.6B-TOFU-original | no disponible | no disponible | no disponible | apache-2.0 |

Las cifras de los modelos comparados no se han encontrado en la informacion proporcionada; solo se referencia su existencia en la lista de checkpoints del autor.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no esta destinado a despliegue en produccion.
- Solo ingles: el campo `language` del Hub y de la model card es exclusivamente `en`.
- Datos ficticios: TOFU describe autores ficticios; el olvido se evalua sobre conocimiento inventado, no sobre datos personales reales.
- Requiere `trust_remote_code=True` y codigo personalizado del release original de Ouro, con la dependencia de transformers==4.57.1 como version probada.
- No se documenta la longitud de contexto del modelo base, por lo que no se puede garantizar el comportamiento en secuencias largas.
- El checkpoint es un reentrenamiento del run del articulo (cuyos pesos originales se perdieron); los residuales reportados no son identicos a los del articulo.
- Residuales no nulos en bucles superiores: aunque el bucle 1 esta practicamente borrado (0.002), el bucle 4 conserva un 3.8% del conocimiento original, lo que es relevante si se despliega un numero variable de bucles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni comparativas con el modelo base en otras tareas.
- Licencia Apache 2.0: no impone restricciones adicionales para uso comercial, pero el caracter experimental del checkpoint desaconseja su uso en pipelines productivos.
- No hay soporte verificado de cuantizacion (por ejemplo GGUF) ni de servidores de inferencia como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed2
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Articulo: https://arxiv.org/abs/2612.49111
- Repositorio de codigo y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Checkpoint original: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Variantes NPO4: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0, https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1, https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Variantes LoopNPO: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0, https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
- Cita BibTeX: `@misc{zhu2026shared, title = {Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models}, author = {Zhu, Tongyao and Teh, Wai Hong and Baldwin, Timothy and Kan, Min-Yen}, year = {2026}, eprint = {2612.49111}, archivePrefix = {arXiv}, primaryClass = {cs.LG}, url = {https://arxiv.org/abs/2612.49111}}`
