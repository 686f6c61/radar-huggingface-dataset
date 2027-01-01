# zenvex-hf/vocab_transplant

## Resumen

`zenvex-hf/vocab_transplant` es un paquete de artefactos de cirugía de vocabulario derivado de `answerdotai/ModernBERT-base`. No es un modelo entrenado de nuevo cuño, sino un conjunto de ficheros (`sliced_embeddings.pt` y `vocab_map.json`) que recortan las filas de la matriz de embeddings del vocabulario original de 50.368 tokens hasta un subconjunto compacto de 16.384 tokens, con un mapeo determinista de identificadores.

El objetivo es reducir el coste de memoria y de cálculo asociado a la capa de embeddings y a la cabeza de clasificación (LM head) en ModernBERT, manteniendo la dimensión oculta de 768. Es relevante para desarrolladores que despliegan ModernBERT en dominios cerrados, donde una fracción grande del vocabulario original no aparece nunca, y necesitan modelos más pequeños con un único script de remapeo reproducible.

La ficha se basa únicamente en la información publicada en el repositorio y en la model card; los datos no declarados por el autor se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención lineal/roaring attention, base) |
| Parametros totales | no disponible (el artefacto reformatea la matriz de embeddings de 50.368 × 768 a 16.384 × 768; el total del base no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card del artefacto (el base ModernBERT declara 8192, no confirmado por el autor del paquete) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`sliced_embeddings.pt`) más `vocab_map.json` para remapeo |

## Arquitectura y entrenamiento

El paquete no describe entrenamiento alguno: no hay datos de preentrenamiento, ajuste fino, RLHF ni DPO declarados. La operación documentada es puramente de cirugía de modelo: se parte de la matriz de embeddings de `answerdotai/ModernBERT-base` con 50.368 filas y dimensión 768, se seleccionan las filas correspondientes a un subconjunto de vocabulario (por ejemplo, 16.384 tokens) y se exporta la matriz recortada junto con un fichero `vocab_map.json` que contiene la correspondencia determinista entre identificadores antiguos y nuevos.

El artefacto ocupa 0,1 GB, coherente con una matriz de 16.384 × 768 en precisión reducida más los ficheros de mapeo. No se detalla el criterio de selección del subconjunto de tokens (frecuencia, dominio, etc.), ni si se recorta también la capa de salida, ni si se realizan ajustes posteriores de los pesos. Tampoco se especifica el procedimiento para reconstruir un modelo ModernBERT funcional a partir de los artefactos.

## Capacidades

- El paquete no es un modelo ejecutable en sí: no expone pipeline ni inferencia directa.
- Recorte de la matriz de embeddings de ModernBERT de 50.368 a 16.384 filas con dimensión 768.
- Exportación de `sliced_embeddings.pt` (tensor PyTorch) y `vocab_map.json` (remapeo determinista de IDs).
- No se declara soporte de tool calling ni de función de llamada.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües.
- No se declara modo de razonamiento ni etiquetas think, ni capacidades de visión o audio.

## Casos de uso

- Despliegue de ModernBERT en dominios cerrados: si el vocabulario efectivo de una tarea (por ejemplo, clasificación de titulares financieros) cubre menos de una tercera parte del vocabulario original, sustituir la matriz de embeddings por la versión de 16.384 filas reduce el tamaño de la capa de embeddings y de la LM head, y con ello los requisitos de memoria en inferencia.
- Clasificación de documentos con vocabulario especializado: modelos de ModernBERT ajustados con fine-tuning sobre corpus técnicos pueden reemplazar sus filas de embeddings usando `sliced_embeddings.pt` y remapear los IDs de los tokens con `vocab_map.json`, manteniendo las dimensiones 768 del encoder.
- Extracción de entidades con presupuesto de memoria ajustado: en entornos con GPU de gama media, recortar el vocabulario permite encajar el modelo en memoria con mayor margen y reducir el tiempo de inicialización al cargar menos filas.
- Búsqueda semántica de baja latencia: al reducir el número de filas de embeddings y la cabeza de salida, el paso de proyección de logits se acelera, lo que puede aprovecharse en tareas de recuperación densa con ModernBERT como encoder.
- Pipeline de destilación o compresión: los artefactos sirven como paso intermedio de un flujo de compresión de modelos que después se ajusta (fine-tuning) sobre el subconjunto de vocabulario, con `vocab_map.json` garantizando la correspondencia de tokens.
- Evaluación reproducible de técnicas de model surgery: el paquete permite reproducir experimentos de reducción de vocabulario con un mapeo determinista de IDs, sin depender de transformaciones ad hoc en cada script.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del artefacto en sí: 0,1 GB (tamaño del repositorio); la matriz recortada de 16.384 × 768 en FP32 ocupa aproximadamente 50 MB, en FP16 unos 25 MB.
- GPU recomendadas: no disponible en la información publicada; el artefacto es independiente del hardware de inferencia.
- Cabe en cualquier GPU de consumo (incluidas GTX y RTX de gama baja) por tamaño de artefacto, aunque la carga del modelo ModernBERT reconstruido requiere memoria adicional no especificada.
- Opciones de despliegue: descarga vía `hf download`; el resultado se integra manualmente en un modelo ModernBERT, por lo que el despliegue (vLLM, TGI, llama.cpp, Ollama) no está documentado para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Base | Vocabulario resultante | Dim | Licencia | Formato |
|---|---|---|---|---|---|
| `zenvex-hf/vocab_transplant` | `answerdotai/ModernBERT-base` | 16.384 | 768 | Apache 2.0 | PyTorch (.pt + .json) |
| `answerdotai/ModernBERT-base` (original) | — | 50.368 | 768 | Apache 2.0 | safetensors/PyTorch |
| Otros paquetes de vocab pruning | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo completo: la model card no describe cómo reintegrar `sliced_embeddings.pt` y `vocab_map.json` en un ModernBERT funcional ni si se recorta la cabeza de salida; sin ese paso el paquete no es utilizable en inferencia.
- El criterio de selección del vocabulario (qué tokens se conservan y cuáles no) no está documentado, lo que impide evaluar la pérdida de cobertura léxica en dominios concretos.
- Al eliminar tokens del vocabulario, cualquier texto fuera del dominio previsto puede tokenizarse de forma distinta o quedar fuera, degradando el rendimiento; no se ha publicado ninguna evaluación al respecto.
- Riesgo de alucinación: no aplica al paquete en sí, pero se hereda del base `answerdotai/ModernBERT-base` si se usa para generación.
- Licencia Apache 2.0: permite uso comercial con atribución y con las obligaciones de aviso correspondientes; debe conservarse el aviso de copyright.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingüe.
- El repo ha recibido 73 descargas y 2 likes en el momento de redactar esta ficha, lo que refleja un uso muy reducido y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/vocab_transplant
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Descarga vía CLI: `hf download zenvex-hf/modernbert-vocab-transplant --local-dir ./artifacts/modernbert-vocab-transplant`
