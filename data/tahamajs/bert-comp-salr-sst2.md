# tahamajs/bert-comp-salr-sst2

## Resumen
`bert-comp-salr-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y comprimido físicamente con el operador `SALRCompressor` de la librería NeuralOps. SALR combina descomposición SVD con poda de cuellos de botella y, en este caso, se ha aplicado un proceso de "LoRA healing" para intentar recuperar precisión tras la compresión.

El modelo está publicado por el usuario `tahamajs` como parte de un zoo de modelos comprimidos y se presenta como un ejemplo de evaluación de Pareto en cuatro rangos (k = 256, 128, 64, 32) sobre GLUE SST-2. El checkpoint empaquetado corresponde al rango k = 64, con 35.165.954 parámetros (reducción del 67,88 %, ratio de compresión de 3,113x) y un tamaño de repositorio de 0,1 GB.

Es relevante ahora, más que por su calidad predictiva, por su valor metodológico: documenta el coste real de la compresión agresiva extremo a extremo en una tarea de clasificación. La precisión final en validación de GLUE SST-2 es del 49,08 %, frente al 91,63 % del profesor original, lo que supone un deterioro de 42,55 puntos y un resultado prácticamente equivalente al azar en una tarea binaria. El modelo solo está pensado para estudiar el comportamiento de los compressores y no para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (encoder-only), 12 capas, D=768; topología comprimida con SALR (low-rank + poda de cuellos de botella) y adaptadores LoRA de curación |
| Parametros totales | 35.165.954 en el checkpoint comprimido (base: 109.483.778; reducción del 67,88 %, ratio 3,113x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el autor menciona "quantization buffers" como parte del estado serializado, sin detallar tipos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); requiere reconstruir la topología NeuralOps antes de cargarlo |

Datos adicionales del repositorio: librería `neuralops`, pipeline `text-classification`, tarea GLUE SST-2 (config `sst2`, split `validation`), rango de showcase k = 64, `LoRA Recovery Applied: True`, 42 descargas y 0 likes en Hugging Face.

## Arquitectura y entrenamiento
El punto de partida es `google-bert/bert-base-uncased`, un transformer encoder-only de 12 capas y 768 dimensiones de ocultación, afinado previamente en GLUE SST-2 con una precisión de referencia del 91,63 % (línea base del "profesor" que cita el autor). Sobre ese modelo se aplica el `SALRCompressor` (clase `SALRCompressor`, familia `low_rank`, registrada en `COMPRESSOR_REGISTRY` como `salr`, `salr_factory` y `salr_compressor_factory`), que combina SVD con poda de cuellos de botella para eliminar pesos redundantes de forma físicamente irreversible.

El autor evalúa cuatro rangos (k = 256, 128, 64 y 32) sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Los rangos k = 256, 128 y 32 terminan en `FAIL_CRASH`, por lo que solo k = 64 llega a empaquetarse. La política de curación aplicada por NeuralOps es: cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, se ejecuta un ajuste LoRA de rango 8 durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos. En este caso la curación no evitó el colapso: la precisión zero-shot era del 49,89 % y la "curada" bajó al 49,08 %, un diferencial de -42,55 puntos frente al profesor.

## Capacidades
- Clasificación de sentimiento binaria en inglés (etiquetas 0 = negativo, 1 = positivo) según el pipeline `text-classification`.
- Generación de texto: no, es un modelo encoder-only de clasificación.
- Razonamiento, código y matemáticas: no disponibles como capacidades declaradas; el modelo está restringido a la tarea de clasificación para la que se afinó.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no; solo inglés (`en`).
- Capacidades especiales: ninguna declarada (sin modo thinking, visión ni audio).
- Carga mediante la API `neuralops.hub.load_surgeried_model("tahamajs/bert-comp-salr-sst2")` o reconstruyendo la topología comprimida con `compress_model` y cargando el state dict con `strict=False`.

## Casos de uso
- Estudio y comparación de técnicas de compresión: el checkpoint sirve para reproducir la evaluación de Pareto en k = 256/128/64/32 y analizar por qué tres de los cuatro rangos fallan y por qué la curación LoRA de 50 pasos no recupera la precisión. Es adecuado porque el repositorio incluye `compression_summary.json` con la telemetría completa de los cuatro rangos.
- Validación de la cadena de herramientas NeuralOps: permite comprobar la reconstrucción de topologías comprimidas con `compress_model` y la carga de pesos con `strict=False`, verificando que el flujo de serialización y deserialización funciona sobre un BERT-base real.
- Benchmarking de infraestructura de inferencia: con 35,17 M de parámetros y un artefacto de 67,2 MB, sirve para medir latencia y throughput de checkpoints de tamaño reducido en distintas GPU (RTX 3090 y similares) usadas por el autor.
- Reproducción de experimentos académicos: para trabajos que necesiten un punto de referencia documentado sobre el efecto de la compresión low-rank sobre una tarea de clasificación binaria con métrica de validación trazable.
- Docencia sobre degradación de modelos: un caso ilustrativo de que la reducción de parámetros no garantiza retención de calidad, útil para clases o talleres de eficiencia de modelos.
- Pruebas unitarias de pipelines de despliegue: puede integrarse en un CI que valide que un modelo clasificador se carga y ejecuta inferencia, dado su tamaño reducido y su licencia MIT.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (no verificados; `verified: false`):

| Metrica | Dataset | Split | Valor | Profesor (BERT-base SST-2) | Diferencial |
|---|---|---|---:|---:|---:|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | 49,08 % | 91,63 % | -42,55 % |

Evaluación multi-rango reportada por el autor (872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Acc curada (LoRA) | Paridad vs profesor |
|---|---|---|---:|---:|---:|
| 256 | No disponible (`FAIL_CRASH`) | No disponible | No disponible | No disponible | No disponible |
| 128 | No disponible (`FAIL_CRASH`) | No disponible | No disponible | No disponible | No disponible |
| 64 (empaquetado) | 3,11x | 35.165.954 (-67,9 %) | 49,89 % | 49,08 % | -42,55 % |
| 32 | No disponible (`FAIL_CRASH`) | No disponible | No disponible | No disponible | No disponible |

No hay otros benchmarks (MMLU, HumanEval, GSM8K u otros) publicados en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 35,17 M de parámetros en fp32 el peso ocupa unas decenas de megabytes y la inferencia en fp16 cabe holgadamente en cualquier GPU consumer. El autor menciona un artefacto de 67,2 MB.
- GPU utilizadas en la evaluación: NVIDIA GeForce RTX 3090 de 24 GB.
- GPU consumer compatible: sí, ampliamente; cualquier GPU con al menos unos pocos GB de VRAM debería poder ejecutar este modelo, aunque el autor no publica una tabla de compatibilidad.
- Opciones de despliegue: no hay despliegue estándar con vLLM, llama.cpp, Ollama o TGI documentado; el único camino descrito es cargar la topología con NeuralOps (`compress_model` o `load_surgeried_model`) y el state dict con `torch.load`/`load_state_dict(strict=False)`. No se publican pesos en GGUF ni safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; el único dato temporal es el presupuesto de 45 segundos para la curación LoRA de 50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-salr-sst2` (k=64) | 35,17 M (-67,9 %) | No disponible | 49,08 % (validación, declarado) | MIT | Hugging Face, 42 descargas |
| `google-bert/bert-base-uncased` (profesor afinado en SST-2, según el autor) | 109,48 M | 512 tokens (estándar del base) | 91,63 % (línea base declarada) | Apache-2.0 (modelo base) | Hugging Face, ampliamente distribuido |
| BERT-base comprimido sin curación LoRA | 35,17 M (mismo rango k=64) | No disponible | 49,89 % zero-shot (declarado) | MIT (en este zoo) | No disponible como artefacto separado |

Alternativas comparables específicas de compresión low-rank de BERT no se han encontrado en la información disponible. La comparativa relevante es frente al propio profesor, dado que el modelo comprimido pierde 42,55 puntos de precisión y no supera el rendimiento de un clasificador trivial en una tarea binaria.

## Limitaciones y advertencias
- Precisión muy baja: 49,08 % en validación de GLUE SST-2, prácticamente al nivel del azar para una tarea binaria; no debe usarse para clasificación de sentimiento real.
- La curación LoRA no mejora el resultado: la precisión pasa de 49,89 % zero-shot a 49,08 % tras el ajuste LoRA, lo que sugiere que la topología comprimida ya ha perdido información no recuperable con 50 pasos de adaptación.
- Tres de los cuatro rangos evaluados (k = 256, 128, 32) fallan con `FAIL_CRASH`; la estabilidad del operador de compresión no está demostrada.
- Requiere la librería NeuralOps y la reconstrucción previa de la topología comprimida antes de cargar el state dict; no es un modelo de transformers estándar y no se puede cargar directamente con `AutoModel.from_pretrained` sin ese paso, y la carga usa `strict=False`, lo que puede ocultar pesos no cargados.
- Sin cuantización documentada: no hay pesos GGUF ni safetensors, y el autor menciona "quantization buffers" sin especificar el esquema.
- Solo inglés; no hay datos sobre el resto de tareas de GLUE ni sobre robustez fuera de dominio.
- Sesgos conocidos: no documentados en la información disponible; el modelo base BERT-base-uncased tiene los sesgos propios de su corpus de entrenamiento (WebText, BookCorpus) en inglés.
- Riesgo de alucinación: no aplica como tal en una tarea de clasificación binaria, pero la salida es esencialmente no informativa por la precisión aleatoria.
- Licencia MIT: permite uso comercial del artefacto, pero la utilidad práctica es nula por la precisión; verificar además la compatibilidad con los términos del modelo base `google-bert/bert-base-uncased`, cuya licencia es Apache-2.0.
- Resultado declarado no verificado (`verified: false`): la precisión de 49,08 % no ha sido comprobada de forma independiente.
- Repositorio con muy baja tracción (42 descargas, 0 likes) y actualizado el 2026-12-19; no hay garantía de mantenimiento.
- La model card cita un identificador `neuralops2026compressorzoo` en la entrada de citación BibTeX y enlaces al repositorio `tahamajs/NeuralOps`, pero no se han podido verificar desde la búsqueda web.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-salr-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor SALR: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/salr.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- No se han encontrado papers, blogs, demos ni otros enlaces relevantes en la búsqueda web.
