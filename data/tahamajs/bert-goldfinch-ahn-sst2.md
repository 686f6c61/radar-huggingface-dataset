# tahamajs/bert-goldfinch-ahn-sst2

## Resumen

`tahamajs/bert-goldfinch-ahn-sst2` es un checkpoint experimental publicado por Taha Majlesi dentro del proyecto NeuralOps, una librería que explora mecanismos de atención subcuadrática. El modelo parte de `google-bert/bert-base-uncased` (110 millones de parámetros, encoder transformer de 12 capas) y sustituye los bloques de atención softmax cuadrática por el mecanismo denominado `goldfinch_ahn`, con complejidad efectiva O(N) u O(N log N). El objetivo declarado es servir como banco de pruebas reproducible para evaluar la viabilidad de mecanismos de atención alternativos mediante destilación de conocimiento sobre la tarea SST-2 del benchmark GLUE.

La relevancia del artefacto no reside en su calidad predictiva sino en su función como sonda diagnóstica: la model card documenta explícitamente que la precisión del estudiante se mantiene en el 49,08 % (prácticamente el azar en una clasificación binaria) frente al 91,63 % del profesor BERT-base, y que la entropía cruzada de validación converge a `nan`. El autor etiqueta este resultado como "Subquadratic Probe", es decir, un punto de partida que evidencia que el protocolo de destilación no transfiere capacidad al mecanismo de atención sustituido.

El repositorio no contiene los pesos completos del modelo base, sino únicamente las ponderaciones de atención y la cabeza de clasificación en FP16 (~55 MB, `attention_weights.safetensors`), que se recombinan en tiempo de carga con los pesos congelados de `bert-base-uncased` mediante código remoto (`trust_remote_code=True`). La licencia es MIT y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención sustituida por `goldfinch_ahn` (subcuadrática, O(N) u O(N log N)) |
| Parametros totales | ~110 M (base BERT-base-uncased) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atención publicados; cuantización adicional no documentada |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB), solo atención y cabeza de clasificación |
| Tarea | Clasificación de secuencias (SST-2, binaria: negativo / positivo) |
| Librería | `neuralops` (con compatibilidad declarada vía `transformers` con `trust_remote_code=True`) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE SST-2 (split de validación, 872 muestras) |
| Tamaño del repo | 0,5 GB |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder BERT-base de 12 capas y 110 millones de parámetros, en el que cada bloque de self-attention softmax cuadrática ha sido reemplazado por el mecanismo `goldfinch_ahn` del Attention Zoo de NeuralOps. La model card describe este mecanismo como de complejidad efectiva O(N) u O(N log N) frente al O(N²) de la atención multi-cabeza estándar, aunque no se detalla la formulación matemática concreta ni se enlaza un paper específico del mecanismo.

El entrenamiento siguió el "NeuralOps Cached Representation Distillation Protocol", un esquema de destilación en dos etapas: primero una alineación de representaciones ocultas en subespacio (Stage 1) y después una combinación de KL sobre logits y entropía cruzada de la tarea (Stage 2). El protocolo presume de cero asignación de VRAM para el profesor mediante caché offline de representaciones. La ejecución física se realizó en una RTX 3090 (Ampere, Tensor Cores activos) durante 48,2 segundos, con 268 pasos de optimización, un throughput efectivo de 45.517,8 tokens/s y un pico de VRAM de 23.021 MB. El resultado documentado es que la destilación no mejora la precisión del estudiante (delta +0,00 %) y la entropía cruzada de validación reportada es `nan`.

## Capacidades

- Clasificación binaria de sentimiento (negativo / positivo) sobre texto en inglés, correspondiente a la tarea SST-2 de GLUE.
- Generación de texto: no soportada (es un modelo encoder de clasificación, no un modelo causal).
- Razonamiento, matemáticas, código: no soportados por diseño.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: ninguna verificada; la precisión reportada (49,08 %) equivale a una clasificación aleatoria en una tarea binaria.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar por qué la sustitución del mecanismo de atención degrada la capacidad del modelo, comparando el comportamiento del estudiante frente al profesor BERT-base en el mismo split de validación.
- Reproducción de experimentos de destilación: el protocolo de dos etapas y su telemetría (268 pasos, 48,2 s, 23 GB de pico) permiten replicar el pipeline en hardware consumer y medir la transferencia de conocimiento con variantes del mecanismo.
- Desarrollo de la librería NeuralOps: útil como caso de prueba de la API `load_pretrained_bert` y del cargador modular de pesos `attention_weights.safetensors`, verificando la recombinación en tiempo de carga con el base congelado.
- Auditoría de artefactos publicados: ejemplo práctico de cómo documentar resultados negativos (precisión al azar, `nan` en la pérdida) y de los riesgos de publicar checkpoints con métricas que no superan la línea base.
- Docencia sobre evaluación de modelos: caso de estudio sobre la diferencia entre "entrenamiento completado" y "modelo funcional", y sobre la importancia de reportar deltas frente al profesor.
- Pruebas de integración de código remoto: permite validar flujos de `trust_remote_code=True` y de serialización modular de pesos en pipelines de CI de la propia librería.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`goldfinch_ahn`) | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Precisión SST-2 | 91,63 % | 49,08 % | 49,08 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | `nan` | — |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero la carga completa requiere inicializar los pesos congelados de `bert-base-uncased` (~440 MB en FP32), por lo que el consumo real de memoria ronda 1-2 GB incluyendo activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor entrenó en una RTX 3090 de 24 GB, pero el modelo en sí no necesita ese hardware.
- Cabe en GPU consumer: sí, en GTX 1650/1660, RTX 2060, RTX 3050, RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía documentada); la API `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación de 110 M no es el objetivo habitual de esos motores.
- Latencia y throughput: el autor reporta 45.517,8 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-goldfinch-ahn-sst2` | ~110 M | no disponible (heredado BERT, ~512) | 49,08 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 | ~91-92 % (profesor reportado: 91,63 %) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 | ~94-95 % | MIT | Hugging Face |

Los valores de los modelos comparables son referencias habituales de la literatura y de sus model cards; no se han extraído de la información proporcionada en esta búsqueda y deben verificarse en cada repositorio antes de citarlos.

## Limitaciones y advertencias

- Precisión al nivel del azar (49,08 % en clasificación binaria): el modelo no es funcional para uso práctico en su estado actual.
- Entropía cruzada de validación reportada como `nan`: indica un problema de calibración o de estabilidad numérica en el protocolo de destilación que no se ha resuelto.
- La destilación no aporta mejora medible (delta +0,00 %), por lo que el checkpoint no demuestra la viabilidad del mecanismo `goldfinch_ahn` en esta configuración.
- Solo inglés; no hay soporte multilingüe ni evaluación en otras tareas de GLUE más allá de SST-2.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código remoto del autor y añade dependencias no estándar.
- El repositorio no incluye los pesos completos: depende de la disponibilidad futura de `bert-base-uncased` para reconstruirse.
- No se documentan sesgos específicos, pero al derivar de BERT-base-uncased hereda los sesgos del corpus original (texto web en inglés) y no se ha realizado ninguna evaluación de sesgo o toxicidad.
- Riesgo de alucinación: no aplica en sentido estricto (es un clasificador), pero la salida es esencialmente no informativa.
- Licencia MIT permite uso comercial, pero el estado del modelo hace inviable cualquier despliegue en producción.
- La fecha de creación del repositorio (2026-11-09) es posterior a la fecha actual en el momento de redactar esta ficha; conviene verificar la integridad y procedencia del artefacto antes de confiar en él.
- El resultado de la búsqueda web proporcionado (comparativa de vehículos Tesla) no guarda relación con el modelo y no se ha utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-goldfinch-ahn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web proporcionada.
