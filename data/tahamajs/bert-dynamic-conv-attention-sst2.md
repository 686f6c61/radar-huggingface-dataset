# tahamajs/bert-dynamic-conv-attention-sst2

## Resumen

`tahamajs/bert-dynamic-conv-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés que parte de `bert-base-uncased` y sustituye los bloques de atención softmax cuadrática de sus 12 capas por un mecanismo denominado `dynamic_conv_attention`, perteneciente a la librería NeuralOps. Lo publica el autor individual Taha Majlesi (vinculado a Hoosha AI) bajo licencia MIT y está orientado a investigar alternativas subcuadráticas a la atención estándar en tareas GLUE.

El modelo se presenta como una sonda de destilación: se entrenó con un protocolo de destilación de representaciones en caché sobre SST-2, ejecutado en una RTX 3090, y solo se distribuyen los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo el resto de BERT desde el modelo base con código remoto. El resultado publicado es una accuracy de 50,92 % en la validación de SST-2, idéntica a la del estudiante antes de la destilación y muy por debajo del profesor (91,63 %), por lo que debe considerarse una prueba de concepto de arquitectura más que un modelo listo para producción.

Su relevancia actual es metodológica: documenta de forma transparente un intento de atención subcuadrática sobre BERT con serialización modular de pesos, útil para quienes investigan eficiencia en transformers y quieren reproducir o comparar mecanismos de atención alternativos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con atención `dynamic_conv_attention` (sustituye MHA softmax en las 12 capas) |
| Parametros totales | ~110 M (base BERT); solo se distribuyen los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos de atención); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parámetros) y reemplaza la atención multi-cabeza softmax cuadrática O(N²) por `dynamic_conv_attention`, que según la model card ofrece una complejidad efectiva O(N) u O(N log N). La serialización es modular: el repositorio solo contiene los pesos de atención destilados y la cabeza de clasificación en FP16 (~55 MB), y el shim de código remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT base y aplica los parámetros destilados al vuelo.

El entrenamiento siguió el protocolo NeuralOps Cached Representation Distillation en dos etapas (alineamiento de subespacio oculto y luego KL de logits más entropía cruzada de tarea), con 186 pasos de optimización, 48,4 s de duración, ~31.500 tokens/s de throughput y un pico de 13.512 MB de VRAM en una RTX 3090 de 24 GB. La evaluación se realizó sobre el split de validación de SST-2 (872 muestras binarias). No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular de solo los pesos de atención sobre el BERT base congelado.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe no disponible: solo inglés.
- Capacidad de clasificación limitada al dominio SST-2; no se documenta fine-tuning para otras tareas GLUE.

## Casos de uso

- Investigación en mecanismos de atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `dynamic_conv_attention` frente a MHA softmax en una tarea estándar (SST-2) con métricas y telemetría publicadas.
- Reproducción de protocolos de destilación en caché: permite validar el flujo de NeuralOps Cached Representation Distillation con bajo consumo de VRAM (pico de ~13,5 GB en RTX 3090) y sin asignar VRAM al profesor.
- Benchmarking de serialización modular de pesos: útil para evaluar el enfoque de distribuir solo los adaptadores de atención (~55 MB) y reconstruir el base en tiempo de carga.
- Educación y docencia sobre transformers: ejemplo práctico de cómo sustituir bloques de atención en BERT y evaluar el impacto en accuracy y entropía cruzada.
- Pruebas de integración de código remoto: escenario para validar pipelines de carga con `trust_remote_code=True` y dependencias de NeuralOps en entornos controlados.
- Línea base negativa en experimentos de eficiencia: su accuracy de 50,92 % (equivalente a azar en clasificación binaria) sirve como cota inferior para medir mejoras de futuras variantes de atención subcuadrática.

## Benchmarks y rendimiento

Evaluación publicada en el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,7108 | convergido |

Telemetría de entrenamiento (RTX 3090, 24 GB): 48,4 s, 186 pasos, 31.500,2 tokens/s, pico de 13.512 MB de VRAM.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio descarga ~55 MB de pesos de atención, pero al reconstruir el BERT base (~110 M de parámetros) se requiere cargar el modelo completo; en FP32 serían del orden de 0,4-0,5 GB, y en FP16 aproximadamente la mitad, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se ha ejecutado en RTX 3090 (24 GB) para el entrenamiento, pero la inferencia cabe en GPUs consumer modestas (GTX 1660, RTX 3060, etc.).
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; solo se publica throughput de entrenamiento (31.500 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-dynamic-conv-attention-sst2` | ~110 M (solo ~55 MB de atención distribuidas) | no disponible | 50,92 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia en la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual de la comunidad) | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo destilado está muy por debajo de los BERT-base fine-tuned estándar en SST-2; su interés es arquitectónico, no de rendimiento.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,92 % de accuracy en SST-2 equivale prácticamente a clasificación aleatoria en una tarea binaria; no es apto para uso en producción.
- La destilación no produjo mejora medible (delta +0,00 %) y la entropía cruzada de validación (0,7108) es muy superior a la del profesor (0,2428).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de usar en entornos sensibles.
- Dependencia de la librería NeuralOps (`neuralops.hub`), no estándar y con soporte limitado.
- Solo inglés y solo clasificación binaria de sentimiento; no cubre otras tareas GLUE ni dominios fuera de SST-2.
- Sesgos heredados de `bert-base-uncased` y de SST-2 (reseñas de películas), no evaluados en la model card.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero la calibración de probabilidades es deficiente (entropía cruzada elevada).
- Licencia MIT permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue.
- No se documentan longitudes de contexto máximas ni comportamiento con secuencias largas bajo la atención `dynamic_conv_attention`.
- La model card incluye dos bloques de citación distintos y referencias a una organización (Hoosha AI) con rutas de GitHub inconsistentes; conviene verificar la procedencia antes de citar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-dynamic-conv-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
