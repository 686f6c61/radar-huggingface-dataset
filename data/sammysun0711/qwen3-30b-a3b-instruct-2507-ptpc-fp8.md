# sammysun0711/Qwen3-30B-A3B-Instruct-2507-PTPC-FP8

## Resumen

Qwen3-30B-A3B-Instruct-2507-PTPC-FP8 es una version cuantizada en FP8 del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicada por el usuario sammysun0711. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.532.122.624 parametros totales, de los cuales solo una fraccion se activa por token (arquitectura A3B, aproximadamente 3.000 millones de parametros activos). El checkpoint cuantizado ocupa 31,2 GB en el repositorio de Hugging Face y mantiene intactos el tokenizador, la plantilla de chat y la configuracion de generacion del modelo base.

La relevancia de esta ficha radica en que aplica cuantizacion FP8 mediante LLM Compressor 0.14.0.1 y compressed-tensors 0.19.0 con la receta data-free `FP8_DYNAMIC`, reduciendo el peso del modelo base en BF16 a la mitad aproximadamente y facilitando su despliegue en GPUs con soporte nativo de FP8 (como AMD Instinct MI308X o NVIDIA H100). El autor reporta un resultado de 96,06% en GSM8K (1.267 de 1.319 preguntas correctas), lo que indica que la cuantizacion preserva el rendimiento de razonamiento matematico del modelo original.

El modelo esta orientado a generacion de texto conversacional y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | ~3.000 millones (arquitectura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (pesos con escalas estaticas por canal de salida; activaciones con escalas dinamicas por token) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer de tipo Mixture-of-Experts con 30.532 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion aplicada en este checkpoint afecta a 18.432 proyecciones de expertos y 192 proyecciones de atencion, mientras que los 48 routers MoE, la cabeza del modelo de lenguaje, los embeddings y las capas de normalizacion conservan sus valores originales en BF16. Esta decision de diseno es habitual en cuantizacion FP8 porque los routers y las capas de normalizacion son sensibles a la precision y su coste computacional es bajo.

El proceso de cuantizacion se realizo con LLM Compressor 0.14.0.1 y compressed-tensors 0.19.0 usando la receta data-free `FP8_DYNAMIC`, que no requiere datos de calibracion: los pesos emplean escalas FP8 E4M3 estaticas por canal de salida y las activaciones usan escalas dinamicas por token. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento matematico: el autor reporta 96,06% de acierto en GSM8K con evaluacion few-shot de 5 ejemplos.
- Razonamiento general y resolucion de problemas de varios pasos, propio de la familia Qwen3-Instruct.
- Capacidad de ejecucion eficiente gracias a la arquitectura MoE (solo ~3B parametros activos por token).
- Compatibilidad con el tokenizador, la plantilla de chat y la configuracion de generacion del modelo base.
- Soporte de despliegue en SGLang con tensor parallelism (validado en 2 GPUs AMD Instinct MI308X con AITER attention y MoE).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en formato chat gracias a su plantilla de chat heredada del modelo base y a su tamano activo de ~3B parametros, que reduce la latencia frente a modelos densos de 30B.
- Razonamiento matematico en produccion: con un 96,06% en GSM8K, es adecuado para tareas de resolucion de problemas aritmeticos y explicacion paso a paso en asistentes educativos o herramientas de calculo asistido.
- Generacion de codigo y asistencia tecnica: la familia Qwen3-Instruct esta orientada a tareas de codigo y razonamiento; este checkpoint puede integrarse en entornos de desarrollo con transformers o SGLang.
- Despliegue en infraestructura con GPUs AMD Instinct: es uno de los pocos checkpoints con evaluacion publicada en MI308X con AITER, lo que lo hace directamente utilizable en entornos AMD sin necesidad de recalibrar.
- Servicio de inferencia de alto rendimiento con SGLang: el formato compressed-tensors FP8 y el soporte de tensor parallelism permiten servir el modelo con latencia reducida y menor huella de memoria que la version BF16.
- Prototipado de aplicaciones conversacionales: al estar bajo licencia Apache 2.0 y mantener la configuracion del modelo base, se puede usar como sustituto directo del Qwen3-30B-A3B-Instruct-2507 en pipelines existentes para reducir requisitos de VRAM.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de FP8_DYNAMIC en modelos MoE frente al checkpoint BF16 original.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GSM8K | 96,06% (1.267/1.319) | 5-shot del split de entrenamiento, chat API, temperature 0, top-p 1, limite de salida 16.384 tokens, 2x AMD Instinct MI308X, SGLang TP=2, AITER attention y MoE, `AITER_MOE_PADDING_SIZE=64`, radix cache activada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 31 GB solo para pesos en FP8; con overhead de KV cache y activaciones, se recomienda al menos 40-48 GB por instancia.
- GPU recomendadas: AMD Instinct MI308X (validada por el autor), NVIDIA H100/H200 con soporte nativo FP8, o GPUs con al menos 48 GB de memoria.
- Cabe en consumer GPU: no de forma holgada en una unica RTX 4090 (24 GB); requeriria tensor parallelism en 2 GPUs o cuantizacion adicional a 4 bits (no disponible en este checkpoint).
- Opciones de despliegue: SGLang (validado con TP=2 y AITER), transformers (libreria declarada), y en principio cualquier runtime compatible con compressed-tensors FP8. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no reporta metricas de velocidad, solo el resultado de GSM8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-PTPC-FP8 (este) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors FP8 | Cuantizacion data-free FP8_DYNAMIC; 96,06% GSM8K |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |
| Qwen3-30B-A3B (familia general) | 30,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Variantes instruct y thinking de la misma familia |

No se dispone de datos de benchmarks comparativos con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3-30B-A3B-Instruct-2507.
- Riesgo de alucinacion: presente, como en cualquier LLM; no se han publicado evaluaciones especificas de fidelidad factual para este checkpoint.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha del checkpoint; deben consultarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: el checkpoint es una cuantizacion FP8 que requiere hardware con soporte nativo FP8 para aprovechar el rendimiento; en GPUs sin FP8 nativo la inferencia puede degradarse o no ser compatible. La evaluacion se realizo unicamente en AMD MI308X con SGLang, por lo que el comportamiento en otras plataformas (NVIDIA, vLLM, TGI) no esta validado por el autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y poco probado por la comunidad.
- La cuantizacion afecta a proyecciones de expertos y atencion, pero no a routers ni normalizacion; aun asi, no se ha publicado una comparacion sistematica frente al modelo BF16 en benchmarks distintos de GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sammysun0711/Qwen3-30B-A3B-Instruct-2507-PTPC-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/tree/0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe
- Receta de cuantizacion: ./recipe.yaml (referenciada en la model card del checkpoint)
- Auditoria de pesos: ./ptpc_quantization_manifest.json (referenciada en la model card del checkpoint)
