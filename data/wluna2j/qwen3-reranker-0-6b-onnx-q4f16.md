# wluna2j/qwen3-reranker-0.6b-onnx-q4f16

## Resumen

`wluna2j/qwen3-reranker-0.6b-onnx-q4f16` es una copia redistribuida del archivo `model_yesno_q4f16.onnx` (revision `6bfe03d2a4b91b5c07add333760778b0dc1602fa`) publicado originalmente en el repositorio `n24q02m/Qwen3-Reranker-0.6B-ONNX`. Se trata de una exportación a ONNX con pesos cuantizados a 4 bits en formato `q4f16` del modelo base `Qwen/Qwen3-Reranker-0.6B`, un reranker de texto de 0,6 mil millones de parámetros desarrollado por Qwen (Alibaba).

El modelo resuelve el problema del re-ranking en pipelines de recuperación de información: dada una consulta y un conjunto de documentos candidatos, puntúa cada par consulta-documento mediante una probabilidad de relevancia derivada de dos logits (`no`, `yes`). La particularidad de esta variante es que expone directamente esos logits en la salida del grafo ONNX, eliminando la necesidad de interpretar texto generado por el modelo.

Su relevancia práctica es doble: por un lado, el formato ONNX permite ejecutar el modelo con `onnxruntime` sin dependencias de PyTorch, en CPU y con unos 2,1 GB de memoria residente y 0,1 s por pasaje con 8 hilos; por otro, el autor indica que la cuantización 8-bit dinámica alternativa rinde peor (Pearson 0,87-0,91), lo que convierte esta variante 4-bit en una opción de referencia dentro de la misma familia de archivos. El repositorio ocupa 0,6 GB y se publica bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3), exportación ONNX; sin detalles adicionales disponibles |
| Parámetros totales | 0,6 B (modelo base Qwen3-Reranker-0.6B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit `q4f16` (pesos 4 bits, activaciones/entrada-salida en float16); logits de salida float16 |
| Idiomas soportados | no disponible (la evaluación del autor cubre japonés e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_yesno_q4f16.onnx`, 541.697.102 bytes) |

Otros detalles técnicos del grafo: entradas `input_ids` y `attention_mask` de tipo int64 con forma `[batch, sequence]`; salida `logits` de tipo float16 con forma `[batch, 2]`, correspondiente a `[no, yes]` en la última posición. El padding debe realizarse por la izquierda. El repositorio incluye `tokenizer.json`, `tokenizer_config.json`, `config.json`, `chat_template.jinja` y el runner de referencia `rerank_yesno.py`.

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3-Reranker-0.6B` pertenece a la familia Qwen3 y se distribuye como reranker especializado en emparejamiento consulta-documento. Esta ficha no dispone del detalle de arquitectura interna (número de capas, dimensiones, mecanismo de atención, número de cabezas), ni de la composición del dataset ni del proceso de entrenamiento (tokens, RLHF/DPO u otras técnicas) del modelo base.

Sí se conoce el protocolo de inferencia del reranker: se construye un prompt con una línea de sistema sobre «yes»/«no», seguida de `<Instruct>: ...`, `<Query>: ...` y `<Document>: ...`, y un turno de asistente con un bloque de razonamiento vacío (etiquetas think vacías). El score de relevancia es la diferencia `logit(yes) - logit(no)`, y su sigmoidea es la probabilidad de relevancia usada en la model card del modelo base. La exportación a ONNX mantiene ese comportamiento del modelo PyTorch original.

## Capacidades

- Re-ranking de pasajes en texto: puntúa pares consulta-documento y devuelve un score de relevancia derivado de los logits `yes`/`no`.
- Salida binaria de logits por secuencia (`[batch, 2]`), lo que simplifica la integración en pipelines de búsqueda sin decodificación de texto.
- Ejecución en CPU con `onnxruntime` sin dependencias de PyTorch (solo `onnxruntime`, `numpy` y `tokenizers`).
- Soporte batch: las entradas admiten `[batch, sequence]`.
- Evaluación reportada en japonés e inglés; el soporte multilingüe del modelo base no está documentado en la información disponible.
- No se documentan otras capacidades (generación de texto libre, tool calling, agentes, visión, audio): el modelo está especializado en ranking.

## Casos de uso

- Re-ranking en motores de búsqueda y RAG: tras una primera fase de recuperación (BM25, búsqueda vectorial), el modelo puntúa los pasajes candidatos y se ordenan por la sigmoidea de `logit(yes) - logit(no)`. El coste de ~0,1 s por pasaje en CPU de portátil lo hace viable para conjuntos de decenas de candidatos.
- Atención al cliente con base de conocimiento: recuperar artículos y puntuarlos con este reranker reduce el ruido en las respuestas generadas aguas abajo; el runner de ejemplo ya plantea el caso de una consulta sobre restablecimiento de contraseña frente a documentos relevantes e irrelevantes.
- Búsqueda documental multilingüe en inglés y japonés: el autor evaluó el comportamiento en esos dos idiomas, por lo que es directamente aplicable a corpus bilingües con esos idiomas.
- Despliegue en entornos sin GPU: al ejecutarse con `onnxruntime` sobre CPU y ~2,1 GB de memoria residente con 8 hilos, encaja en servidores modestos o instalaciones on-premise sin acelerador.
- Pipelines de evaluación de datos de entrenamiento: filtrar y priorizar pares consulta-respuesta de conjuntos de microajuste mediante el score de relevancia, sin decodificación generativa.
- Procesamiento por lotes de deduplicación y ordenación de resultados: la interfaz `[batch, sequence]` permite puntuar varios pares en una sola pasada del grafo ONNX.
- Empaquetado reproducible en contenedores: al ser una copia de un archivo ONNX concreto con tokenizer y script de referencia, puede fijarse por revisión y tamaño en imágenes Docker sin depender del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB u otros) en la información disponible. El autor solo reporta una comparación de fidelidad frente al modelo PyTorch float32 original:

| Métrica | Valor |
|---|---|
| Conjunto de evaluación | 12 pasajes por 4 consultas (japonés e inglés) |
| Correlación de Pearson frente a PyTorch float32 | 0,987 |
| Ordenación de pasajes relevantes frente a irrelevantes | correcta según el autor |
| Latencia por pasaje (CPU de portátil, 8 hilos) | ~0,1 s |
| Memoria residente | ~2,1 GB |
| Variante alternativa 8-bit dinámica | Pearson 0,87-0,91 (peor) |

## Requisitos de hardware

- VRAM estimada: el autor no reporta consumo en GPU; el archivo ONNX ocupa 541.697.102 bytes (~542 MB) y la ejecución de referencia reporta ~2,1 GB de memoria residente en CPU.
- GPU recomendadas: no disponible (el modelo está orientado por diseño a `onnxruntime`, con ejecución de referencia en CPU).
- GPU de consumo: no hay datos publicados sobre VRAM; con ~542 MB de pesos en disco, la huella teórica es muy reducida, pero no se ha medido en RTX 4090 ni modelos similares.
- Opciones de despliegue: `onnxruntime` (recomendada, junto con `numpy` y `tokenizers` y el script `rerank_yesno.py` incluido); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~0,1 s por pasaje en CPU de portátil con 8 hilos; throughput agregado no disponible. La interfaz batch permite procesar múltiples pares por invocación.
- Consideración de memoria: el proceso consume ~2,1 GB residentes, por encima del tamaño del archivo de pesos, dato a tener en cuenta al dimensionar contenedores.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Licencia | Notas |
|---|---|---|---|---|
| `wluna2j/qwen3-reranker-0.6b-onnx-q4f16` (esta ficha) | ~0,6 B | ONNX `q4f16` | Apache-2.0 | Copia exacta del archivo de `n24q02m/Qwen3-Reranker-0.6B-ONNX`; Pearson 0,987 frente a PyTorch float32 |
| `n24q02m/Qwen3-Reranker-0.6B-ONNX` (revisión `6bfe03d2...`) | ~0,6 B | ONNX (varias cuantizaciones) | Apache-2.0 (hereda del base) | Repositorio original; incluye la variante 8-bit dinámica con Pearson 0,87-0,91 |
| `Qwen/Qwen3-Reranker-0.6B` | ~0,6 B | safetensors (PyTorch) | Apache-2.0 | Modelo base de referencia; requiere PyTorch y es el patrón de comparación de fidelidad |
| Otros rerankers de la familia | no disponible | no disponible | no disponible | No se dispone de datos comparativos de otros modelos en la información proporcionada |

No se dispone de comparativas de rendimiento frente a modelos alternativos (por ejemplo, rerankers de otros proveedores) en la información disponible; la única comparación documentada es la fidelidad numérica respecto al modelo base en PyTorch float32.

## Limitaciones y advertencias

- La evaluación de fidelidad se realizó sobre una muestra reducida: 12 pasajes y 4 consultas, en japonés e inglés, sin benchmark público estándar; la generalización a otros dominios o idiomas no está validada.
- No se documenta la longitud máxima de contexto; las secuencias más largas que el límite del modelo base pueden requerir truncado y degradar el ranking.
- El padding debe hacerse por la izquierda: un padding incorrecto produce salidas no válidas.
- El formato `q4f16` introduce error de cuantización: la variante 8-bit dinámica del mismo repositorio rinde peor (Pearson 0,87-0,91), lo que indica que la cuantización afecta de forma medible a las puntuaciones.
- El score es `logit(yes) - logit(no)`; usar los logits sin esa diferencia o aplicar sigmoidea sobre otro elemento cambia la interpretación de la relevancia.
- El repositorio es una copia de terceros: procede de `n24q02m/Qwen3-Reranker-0.6B-ONNX` en una revisión concreta; las actualizaciones o correcciones del original no se propagan automáticamente.
- Licencia Apache-2.0 en el modelo base; el autor indica que se conservan `LICENSE` y `NOTICE`. Conviene verificar los avisos de atribución del modelo base antes de su uso comercial.
- No se documentan sesgos concretos ni tasas de alucinación del modelo base en la información disponible.
- No incluye capacidades de generación: está pensado exclusivamente para ranking; no debe usarse como modelo generativo.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/wluna2j/qwen3-reranker-0.6b-onnx-q4f16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio ONNX original: https://huggingface.co/n24q02m/Qwen3-Reranker-0.6B-ONNX (revisión `6bfe03d2a4b91b5c07add333760778b0dc1602fa`)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
