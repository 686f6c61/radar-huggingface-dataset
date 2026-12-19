# violetakastreva/nanochat-d26-ds1_ms1

## Resumen

`violetakastreva/nanochat-d26-ds1_ms1` es un checkpoint intermedio del proyecto nanochat, una implementación de entrenamiento de LLM a pequeña escala orientada a la experimentación reproducible. En concreto, este repositorio contiene la ejecución `ds1_ms1` (data_seed=1, model_seed=1) de la suite `d26` (`det2`), con los 27 checkpoints guardados en precisión nativa de entrenamiento: matrices del transformer y `lm_head` en float32, y embeddings de tokens en bfloat16.

El modelo es un transformer causal completo de 32.768 tokens de vocabulario, contexto de 2.048 tokens y sin value embeddings, entrenado con 1.048.576 tokens por actualización hasta el paso 10.510. La relevancia de este repositorio es fundamentalmente metodológica: forma parte de una rejilla de 3×3 semillas (243 checkpoints en total) diseñada para estudiar la variabilidad del entrenamiento según el orden de los shards de datos y la inicialización del modelo. No es un modelo listo para producción, sino un artefacto de investigación para análisis de dinámicas de entrenamiento, reproducibilidad y estudios de escalado a pequeña escala.

La licencia es MIT y el repositorio ocupa 15,1 GB, correspondiente a los pesos en precisión nativa de esta única ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal completo (full causal attention), sin value embeddings |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32 y bfloat16 nativos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) con precisión nativa; tokenizer en `.pkl` y `.pt` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estándar con atención causal completa, contexto de 2.048 tokens y sin value embeddings. El vocabulario tiene 32.768 tokens, compartido entre todas las ejecuciones de la suite mediante `tokenizer/tokenizer.pkl` y `token_bytes.pt`. El entrenamiento se realizó con el perfil `det2`, cómputo en BF16 y 1.048.576 tokens por actualización. El paso 0 corresponde a la inicialización, el decaimiento de la tasa de aprendizaje comienza en el paso 3.679 y el paso 10.510 es el modelo final.

Los checkpoints se guardan en 27 pasos concretos (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 1024, 2000, 2048, 3000, 3679, 4000, 4096, 5000, 6000, 7000, 8000, 8192, 9000, 10000 y 10510). La precisión en disco es mixta: matrices del transformer y `lm_head` en float32, embeddings de tokens en bfloat16, byte a byte idénticas a las listadas en `SHA256SUMS`. El cargador de CPU del trainer promociona los tensores BF16 a FP32 en memoria. Los shards del optimizador y el estado del data loader se omiten, por lo que reanudar el entrenamiento exactamente requiere el archivo original de entrenamiento.

La innovación principal del repositorio no es arquitectónica sino experimental: la rejilla 3×3 de semillas (`ds{d}_ms{m}` con `d, m ∈ {0,1,2}`) permite separar el efecto del orden de los shards de ClimbMix (`d`) del efecto de la inicialización (`m`). Como las ejecuciones se detienen durante la primera pasada, las semillas de datos cambian tanto qué documentos se ven como su orden. El valor de validación BPB final promediado sobre las nueve ejecuciones es 0,696914 bits por byte; para `ds0_ms0` en el paso 10.510 el valor registrado es 0,696687, calculado sobre 41.943.040 tokens de validación.

## Capacidades

- Generación de texto autoregresiva con contexto de 2.048 tokens y vocabulario de 32.768 tokens.
- Modelo base (no instruido): no se ha aplicado RLHF ni DPO según la información disponible, por lo que no cabe esperar seguimiento de instrucciones fiable.
- Capacidad multilingüe: no disponible; el dataset de entrenamiento (ClimbMix) no se detalla en la información proporcionada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Modo thinking, visión o audio: no disponible.
- Forward pass verificable en CPU: el ejemplo de la model card carga el checkpoint con `load_model` y comprueba que la forma de los logits es `(1, len(ids), 32768)` y que todos los valores son finitos.

## Casos de uso

- Estudio de reproducibilidad en entrenamiento de LLM: usar los 27 checkpoints de esta ejecución junto con los de las otras ocho para medir la varianza de la pérdida de validación (BPB) atribuible a la semilla de datos frente a la semilla de inicialización, con la métrica agregada de 0,696914 BPB como referencia.
- Análisis de dinámicas de entrenamiento por paso: comparar la evolución del BPB en los pasos 0, 512, 3.679, 8.192 y 10.510 para estudiar el efecto del decaimiento de la tasa de aprendizaje, que comienza en el paso 3.679.
- Investigación de escalado a pequeña escala: emplear el modelo como punto de datos en estudios de leyes de escalado con presupuesto de cómputo reducido, dado que el entrenamiento usa 1.048.576 tokens por actualización y un contexto de 2.048 tokens.
- Verificación de integridad de checkpoints: validar el pipeline de carga y los checksums (`SHA256SUMS`, unos 919 GB de pesos en la suite completa) como parte de infraestructura de experimentación reproducible.
- Desarrollo de herramientas de carga y evaluación en CPU: usar el checkpoint en float32/BF16 mixto para probar cargadores que promocionan BF16 a FP32 en memoria y ejecutan forward passes de comprobación sin GPU.
- Benchmarking interno de infraestructura de entrenamiento: medir throughput y estabilidad del perfil `det2` con cómputo BF16 y comparar el BPB final (0,696687 para `ds0_ms0`) con el de otras configuraciones de la suite.
- Docencia e investigación académica: servir como ejemplo abierto (licencia MIT) de un entrenamiento completo con checkpoints intermedios y metadatos (`model_config`, `step`, `data_seed`, `model_seed`, `val_bpb`) para ilustrar buenas prácticas de trazabilidad experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la pérdida de validación en bits por byte:

| Metrica | Valor | Contexto |
|---|---|---|
| Validation BPB (ds0_ms0, paso 10.510) | 0,696687 | Validación de entrenamiento sobre 41.943.040 tokens |
| Validation BPB (media de las 9 ejecuciones, paso final) | 0,696914 | Media sobre la rejilla 3×3 de semillas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 15,1 GB para los 27 checkpoints de una ejecución, por lo que un único checkpoint en precisión nativa (FP32/BF16 mixto) es del orden de varios cientos de MB a pocos GB, pero el número exacto de parámetros no se indica.
- GPU recomendadas: no disponible. El ejemplo de la model card ejecuta el forward pass en CPU con `CUDA_VISIBLE_DEVICES=""` y `NANOCHAT_DTYPE=float32`.
- Cabe en GPU consumer: previsiblemente sí dado el tamaño del proyecto nanochat y el contexto de 2.048 tokens, pero no se confirma en la información disponible.
- Opciones de despliegue: el cargador oficial es `nanochat.checkpoint_manager.load_model` del checkout del trainer en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`; también se puede usar `nanochat-checkpoints pull` para descargar pasos concretos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio proyecto nanochat define la categoría (LLM de entrenamiento a pequeña escala con checkpoints intermedios), pero no se ofrecen cifras de parámetros ni de rendimiento de alternativas para una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-d26-ds1_ms1 | no disponible | 2.048 tokens | BPB 0,696687 (ds0_ms0, paso 10.510) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no se ha aplicado RLHF ni DPO, por lo que no es adecuado para uso conversacional directo sin fine-tuning posterior.
- Contexto muy limitado: 2.048 tokens, insuficiente para la mayoría de casos de uso de producción con documentos largos o conversaciones multi-turno extensas.
- Checkpoint intermedio de investigación: el repositorio contiene 27 pasos de entrenamiento de una única ejecución de una rejilla de 3×3; no es un modelo final optimizado ni un release de producción.
- Sin datos de idiomas: no se especifica qué idiomas cubre el entrenamiento (dataset ClimbMix), por lo que el rendimiento multilingüe es desconocido.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos base de este tamaño el riesgo es alto y no está mitigado.
- Sesgos: no se documentan análisis de sesgo; el dataset de entrenamiento no se describe en detalle.
- Reproducción exacta del entrenamiento: los shards del optimizador y el estado del data loader se omiten, por lo que reanudar el entrenamiento requiere el archivo original.
- Licencia MIT: permisiva para uso comercial, pero el modelo no está pensado ni validado para producción.
- Tamaño del repositorio: 15,1 GB para una ejecución; la suite completa con 243 checkpoints ronda los 919 GB según `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds1_ms1
- Repositorio nanochat (checkout del trainer): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Cargador de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
