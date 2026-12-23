# tahamajs/bert-comp-proxsparse-sst2

## Resumen

`tahamajs/bert-comp-proxsparse-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre GLUE SST-2. El modelo lo publica el usuario tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que incluye un "zoo" de checkpoints comprimidos. La pieza diferencial es el motor de poda `ProxSparsePruner` (clave de registro `proxsparse`), que aplica esparsidad por gradiente proximal con restricciones estructuradas, 2:4 o por percentil, y permite un paso opcional de recuperación mediante LoRA.

El checkpoint serializado corresponde al rango de exhibición `k=32`, aunque la evaluación multi-rango publicada (k=256, 128, 64 y 32) reporta en todos los casos una ratio de compresión física de 1,00x y un recuento de parámetros sin reducción (109.483.778, -0,00 %). Es decir, el modelo no reduce tamaño físico respecto al BERT-base original; su interés es metodológico: sirve como referencia reproducible de cómo se comporta el pipeline de poda ProxSparse sobre SST-2 antes de que la compresión sea efectiva.

La precisión declarada en validación de GLUE SST-2 es 82,34 %, frente al 91,63 % del profesor (`bert-base-uncased` ajustado), una caída de paridad de -9,29 puntos. El repositorio ocupa 0,2 GB, se distribuye con licencia MIT y se carga mediante la librería `neuralops` o reconstruyendo la topología con `transformers` y el estado serializado en `pytorch_model.bin`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), con topología de poda ProxSparse |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (arquitectura base BERT-base: 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); assets de tokenizer `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas con 109.483.778 parámetros. Sobre esa base se aplica el compresor `proxsparse` de NeuralOps (`ProxSparsePruner`, familia `pruning`), que implementa esparsidad mediante gradiente proximal con restricciones estructuradas, 2:4 o por percentil, con opción de ajuste fino LoRA y fallback seguro. El checkpoint se ajusta a la tarea de clasificación de sentimiento binaria de GLUE SST-2 (`num_labels=2`).

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El pipeline aplica "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresión zero-shot degrada más de 2,0 puntos de precisión con una reducción superior a 1,10x. En este checkpoint, el rango serializado es `k=32` con `LoRA Recovery Applied: False`, y todos los rangos evaluados (256, 128, 64 y 32) arrojan ratio física 1,00x y precisión idéntica de 82,34 %, lo que indica que la poda no llegó a eliminar parámetros de forma efectiva en esta configuración.

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos de una sola frase o fragmento, típico de SST-2.
- Generación de logits de clasificación (`BertForSequenceClassification`) utilizables en pipelines de inferencia supervisada.
- Extracción de representaciones contextuales de BERT-base si se reutiliza el encoder para otras tareas de clasificación o similitud.
- No soporta generación de texto libre, tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- Capacidades multilingües: limitadas al inglés (vocabulario `bert-base-uncased`).
- No dispone de modo "thinking", visión, audio ni otras modalidades.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa con una precisión de 82,34 % en SST-2, adecuado para monitorización de opiniones a gran escala donde no se requiere la precisión de un modelo mayor.
- Moderación de comentarios en foros y redes: filtrado previo de mensajes con carga emocional negativa antes de pasar a revisión humana, aprovechando la baja latencia de un BERT-base en GPU.
- Enrutado de tickets de soporte: clasificación automática de quejas frente a feedback positivo para priorizar colas de atención al cliente.
- Etiquetado débil para construcción de datasets: generación de etiquetas preliminares de sentimiento sobre corpus no anotados que después se revisan manualmente.
- Benchmark de pipelines de compresión: el checkpoint sirve como referencia reproducible para comparar el efecto de ProxSparse frente a otras técnicas de poda (magnitud, movimiento, 2:4) sobre una tarea estándar como SST-2.
- Investigación sobre "LoRA healing": punto de partida para estudiar cómo la recuperación con adaptadores de bajo rango afecta a la precisión tras poda, dado que el autor publica telemetría por rango en `compression_summary.json`.
- Integración en pipelines de CI/CD de modelos: verificación automática de que una nueva versión del compresor no degrada la precisión de SST-2 por debajo de un umbral definido (por ejemplo, 80 %).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 82,34 % |

Evaluación multi-rango publicada por el autor (RTX 3090, 872 muestras de validación SST-2):

| Rank (k) | Ratio fisica | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |
| 32 (serializado) | 1,00x | 109.483.778 (-0,0 %) | 82,34 % | 82,34 % | -9,29 % |

Referencia del profesor (`bert-base-uncased` ajustado a SST-2): 91,63 % de precisión según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB en FP32 para el checkpoint completo (109,5 M de parámetros, ~438 MB de pesos en FP32 más activaciones y overhead de PyTorch); ~0,25-0,5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier RTX (incluso series 20xx/30xx/40xx de gama baja) y en GPUs integradas con suficiente memoria compartida; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la vía documentada es la librería `neuralops` (`load_surgeried_model`) o la reconstrucción manual con `transformers` (`BertForSequenceClassification`) y carga del state dict con `strict=False`. No se documentan exportaciones a ONNX, GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un BERT-base en RTX 3090 se esperan decenas de miles de inferencias por segundo en batch, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-proxsparse-sst2` | 109,5 M | No disponible (base BERT-base: 512) | 82,34 % | MIT | Hugging Face (50 descargas, 0 likes) |
| `google-bert/bert-base-uncased` (profesor ajustado a SST-2, segun el autor) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: el checkpoint de NeuralOps mantiene el mismo tamaño que el BERT-base original pero con 9,29 puntos menos de precisión en SST-2, por lo que no ofrece ventaja de eficiencia ni de exactitud frente al profesor. Su valor es de reproducibilidad metodológica del pipeline ProxSparse.

## Limitaciones y advertencias

- Precisión inferior al profesor: 82,34 % frente a 91,63 % en SST-2 (-9,29 puntos), lo que lo hace inadecuado para producción sensible a la exactitud.
- Compresión no efectiva: todos los rangos evaluados reportan ratio 1,00x y 0 % de reducción de parámetros; el checkpoint no ahorra memoria ni cómputo respecto al BERT-base original.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2 (reseñas de películas).
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de BERT-base uncased y entrenarse en SST-2, hereda los sesgos del corpus de reseñas de películas.
- Limitación de idioma: solo inglés; el vocabulario `bert-base-uncased` no cubre adecuadamente otros idiomas.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones relevantes, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0, cuyos términos deben respetarse.
- Dependencia de la librería `neuralops`: la carga requiere reconstruir la topología de poda antes de aplicar el state dict (`strict=False`), lo que introduce fragilidad ante cambios de versión de la librería.
- Repositorio con muy baja adopción (50 descargas, 0 likes) y sin verificación independiente de los resultados (`verified: false` en el model-index).
- Fecha de creación del repositorio: 2026-11-10; última actualización: 2026-12-19.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-proxsparse-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ProxSparsePruner: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/proxsparse.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
