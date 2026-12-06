# tahamajs/bert-phantom-sst2

## Resumen

`tahamajs/bert-phantom-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros) en el que las 12 capas de atención softmax cuadrática originales se han sustituido por el mecanismo `phantom` de la librería NeuralOps. El objetivo es demostrar que una atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²)) puede destilarse desde un profesor BERT estándar manteniendo una precisión razonable en una tarea concreta de GLUE, en este caso SST-2 (clasificación binaria de sentimiento).

El modelo lo desarrolla Taha Majlesi dentro del proyecto NeuralOps (Attention Zoo) y se publica bajo licencia MIT. La relevancia práctica es doble: por un lado, sirve como referencia reproducible de destilación de atención subcuadrática con un coste de cómputo muy bajo (51,8 segundos de entrenamiento en una RTX 3090, 276 pasos de optimización); por otro, su formato de pesos es deliberadamente modular y ligero (~55 MB en FP16, solo pesos de atención y cabeza de clasificación), lo que lo convierte en un ejemplo de serialización eficiente de parámetros.

No es un modelo generativo ni un modelo de propósito general: es un clasificador de secuencias entrenado y evaluado exclusivamente sobre SST-2, con una precisión del 78,78 % en el split de validación (872 muestras), frente al 91,63 % del profesor BERT-base. Es, por tanto, una pieza de investigación y experimentación más que un componente listo para producción en tareas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `phantom` (NeuralOps) en las 12 capas |
| Parametros totales | 110 M (base BERT-base) + cabeza de clasificación; solo se publican ~55 MB de pesos de atención y cabeza |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de `bert-base-uncased`; no se especifica en la model card) |
| Tipos de cuantizacion | FP16 (formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (12 capas, 110 M de parámetros, encoder bidireccional) y reemplaza el bloque de atención multi-cabeza estándar por el mecanismo `phantom`, que según la model card ofrece una complejidad operativa efectiva O(N) u O(N log N) en lugar de O(N²). El resto del encoder (embeddings, FFN, normalizaciones) se mantiene congelado y se inicializa desde el checkpoint original de BERT-base; el repositorio solo almacena los pesos de atención entrenados y la cabeza de clasificación, que se aplican en tiempo de carga mediante un shim de código remoto.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, con dos etapas: una primera de alineamiento de subespacio oculto y una segunda de KL logits más entropía cruzada de la tarea. Se ejecutó en una única NVIDIA RTX 3090 (24 GB) durante 51,8 segundos, con 276 pasos de optimización, un throughput efectivo de 43.677,2 tokens/s y un pico de VRAM de 6.870 MB; el protocolo evita asignar VRAM al profesor mediante caché offline de representaciones. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre entradas de hasta 512 tokens.
- Inferencia compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, y con la API `neuralops.hub.load_surgeried_model` / `load_pretrained_bert`.
- Carga modular: reconstruye la base BERT congelada y superpone los pesos de atención destilados, sin descargar el checkpoint completo de 450 MB.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés; no hay evaluación en otros idiomas.
- Adecuado como banco de pruebas para comparar mecanismos de atención subcuadrática frente a atención softmax estándar.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica secuencias binarias y puede integrarse en un pipeline de Transformers con una sola llamada a `from_pretrained`.
- Investigación sobre atención eficiente: sirve como punto de partida reproducible para medir el coste/beneficio de sustituir atención cuadrática por `phantom` en tareas GLUE, con métricas y telemetría de entrenamiento publicadas.
- Destilación de profesores BERT en entornos con poca VRAM: el protocolo de caché offline permite reproducir el experimento en una GPU de consumo de 24 GB sin cargar simultáneamente profesor y alumno.
- Prototipado de clasificadores ligeros: el formato de ~55 MB facilita el despliegue en entornos con almacenamiento limitado, siempre que se acepte la dependencia del código remoto de NeuralOps.
- Evaluación comparativa de checkpoints del Attention Zoo: permite contrastar `phantom` con otros mecanismos del zoo sobre el mismo split de SST-2 y el mismo profesor.
- Docencia y experimentación con serialización modular de pesos: ilustra cómo publicar solo los parámetros entrenados y reconstruir el resto desde el modelo base.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`phantom`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precisión SST-2 | 91,63 % | 50,92 % | 78,78 % | +27,87 pp |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,4713 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el conjunto base + atención (los pesos publicados son ~55 MB; la base BERT-base congelada ocupa ~440 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizó en una RTX 3090 (24 GB) con un pico de 6.870 MB.
- Cabe en GPU de consumo: sí, en GTX 1650/1660, RTX 2060, RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el único dato de rendimiento es el entrenamiento (43.677,2 tokens/s, 276 pasos en 51,8 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-phantom-sst2` | 110 M (base) + atención destilada | 512 | 78,78 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor, fine-tune SST-2) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, estándar |

La comparación con DistilBERT se ofrece como referencia de categoría (clasificador SST-2 ligero), pero no se dispone de su métrica exacta en la información proporcionada; no se han incluido otros modelos del Attention Zoo porque no se detallan en la model card.

## Limitaciones y advertencias

- Precisión muy por debajo del profesor: 78,78 % frente a 91,63 % en SST-2, una diferencia de casi 13 puntos porcentuales que lo hace inadecuado para producción sensible a la calidad.
- Entrenado y evaluado únicamente en SST-2 (inglés, clasificación binaria); no hay evidencia de generalización a otras tareas GLUE ni a otros dominios.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`) al cargar el modelo; implica un riesgo de seguridad y una dependencia de la librería NeuralOps que puede romper la compatibilidad futura.
- El repositorio no incluye los pesos completos de BERT-base: depende de la descarga de `google-bert/bert-base-uncased` en tiempo de carga, lo que añade una dependencia externa.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en entradas ambiguas o fuera de distribución; no se documentan sesgos específicos.
- Sin datos publicados sobre robustez ante adversariales, dominios distintos de reseñas o textos largos cerca del límite de 512 tokens.
- Aunque la licencia es MIT, el uso comercial debe valorar la dependencia del código remoto y del modelo base (Apache 2.0) por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-phantom-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
