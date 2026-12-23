# sheey/atttc-mmbert-12l-mikan-nyaa-42k

## Resumen

`atttc-mmbert-12l-mikan-nyaa-42k` es un modelo de clasificación de tokens (NER) desarrollado por el usuario de Hugging Face `sheey`, diseñado específicamente para extraer campos estructurados de títulos de torrents de anime en los trackers Mikan y Nyaa. El modelo parte de `jhu-clsp/mmBERT-small` (una variante multilingüe de ModernBERT) y se ha comprimido mediante poda de vocabulario, poda estructurada de profundidad y destilación de conocimiento con estudiante ruidoso regularizado, hasta alcanzar 30,6 millones de parámetros y un paquete de 30,3 MB con cuantización INT8.

Su relevancia radica en que sustituye a un DistilBERT de 135 M de parámetros con un modelo 4,35 veces más pequeño que, según la model card, mejora el rendimiento: 97/100 títulos exactos y 99,77 % de Span F1 en un benchmark duro de 100 títulos, frente a 91/100 y 98,86 % del DistilBERT anterior. Está pensado para despliegue en CPU con ONNX Runtime y enlazado desde Go, con una pérdida por cuantización INT8 prácticamente nula (-0,00005 F1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT) con 12 capas, d_model=384, intermediate=1152, 6 cabezas, RoPE + GeGLU y atención alternante global/local |
| Parametros totales | 30.596.773 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinámico (QUInt8, opset 17, IR 8) en ONNX; checkpoint FP32 en safetensors |
| Idiomas soportados | zh, en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/Transformers), ONNX (model-int8.onnx), tokenizer.json (Rust tokenizers BPE) |

## Arquitectura y entrenamiento

El backbone es un ModernBERT de 12 capas obtenido por poda estructurada de profundidad desde `jhu-clsp/mmBERT-small`, conservando las capas sintácticas inferiores `[0, 1, 2, 3]` y las capas `[5, 6, 9, 12, 15, 18, 20, 21]`. El vocabulario original de 256.000 tokens BPE (Gemma-2) se podó a 19.328 tokens mediante recorte exacto de embeddings preentrenados, con `<pad>=0`. El pre-tokenizador aísla espacios, dígitos, puntuación y CJK/Kana, con fallback a bytes UTF-8, lo que según la model card elimina tokens `[UNK]` y logra un 100 % de fidelidad en el round-trip BIO (41.747/41.747), corrigiendo errores de fusión de fronteras típicos de WordPiece.

El entrenamiento se realizó por destilación de conocimiento desde un profesor `jhu-clsp/mmBERT-base` podado en vocabulario (22 capas × 768, 125,8 M de parámetros, F1 INT8 de validación 0,99544). La función de pérdida combina `0.3 * CE_ls + 0.6 * T^2 * KL(T=2.0) + 0.1 * (1 - cos(Proj(H_s), H_t))`, con regularización consistente en dropout de embedding/atención/MLP de 0,10, dropout de clasificador de 0,15, 10 % de dropout de tokens `<mask>` en el estudiante (el profesor ve entradas limpias), label smoothing de 0,05 y weight decay de 0,05. El conjunto de entrenamiento son 41.647 muestras reales y sintéticas verificadas con `muse-ember-1.1` y limpiadas por etiqueta de idioma, sin solapamiento con el benchmark de 100 títulos.

## Capacidades

- Clasificación de tokens (NER) orientada a extracción de campos de títulos de torrents de anime: nombre de serie, episodio, grupo de fansub, resolución, códec, contenedor, idioma de subtítulos, etc.
- Salida en formato BIO con fidelidad completa de round-trip (100 % en 41.747 casos).
- Multilingüe en chino, inglés y japonés, con manejo correcto de CJK y kana.
- Tokenizador compatible con Go (`daulet/tokenizers`) y con Hugging Face `tokenizers`.
- Inferencia en CPU con ONNX Runtime; no requiere GPU.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un modelo discriminativo de etiquetado de secuencias.

## Casos de uso

- Indexación y catalogación de torrents de anime: el modelo etiqueta cada token del título y permite extraer automáticamente serie, episodio, grupo y calidad para poblar una base de datos de catálogo sin intervención manual.
- Renombrado automático de ficheros descargados: integrado en un pipeline en Go, procesa el nombre del fichero o del torrent y genera un nombre normalizado y consistente antes de moverlo a la biblioteca.
- Deduplicación y agrupación de releases: al extraer campos estructurados se pueden agrupar versiones del mismo episodio (distintos grupos, resoluciones o códecs) y detectar duplicados.
- Filtrado y alertas personalizadas: un usuario que solo quiera releases en 1080p con subtítulos en español puede clasificar cada torrent entrante y descartar los que no cumplan.
- Motor de búsqueda facetada sobre trackers: los campos extraídos alimentan filtros por episodio, grupo, resolución o idioma en una interfaz de búsqueda propia.
- Clasificación en lote de grandes volúmenes de títulos: con 7,76 ms por lote de 8 en CPU, un único núcleo puede procesar decenas de miles de títulos por minuto, lo que lo hace apto para rastrear listados completos de Mikan o Nyaa periódicamente.
- Servicio ligero embebido en un binario Go: el paquete de 30,3 MB (modelo ONNX de 29,7 MB + tokenizador de 0,64 MB) se distribuye junto con la aplicación sin dependencias pesadas.

## Benchmarks y rendimiento

Datos de la model card, medidos en ONNX INT8 sobre CPU con el tokenizador Rust:

| Modelo | Params | Paquete (ONNX + tok) | Val FP32 -> INT8 F1 | Benchmark-100 (Exact / Span F1 / CharAcc) | Tests Go | Latencia CPU (1x / Batch-8) |
|---|---|---|---|---|---|---|
| `atttc-distilbert-mikan-nyaa-42k` (v4) | 135,0 M | 131,8 MB (129,0 + 2,78) | 0,99480 -> 0,99380 | 91/100 / 98,86 % / 99,73 % | 8/8 | 8,29 ms / 7,90 ms |
| `atttc-mmbert-12l-mikan-nyaa-42k` | 30,6 M | 30,3 MB (29,7 + 0,64) | 0,99508 -> 0,99503 | 97/100 / 99,77 % / 99,94 % | 8/8 | 9,31 ms / 7,76 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; la evaluación se limita al benchmark interno de 100 títulos y al conjunto de validación.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo recomendado (inferencia en CPU con ONNX INT8). El modelo pesa 29,7 MB en INT8 y aproximadamente 120 MB en FP32.
- GPU recomendadas: no son necesarias. Cualquier GPU con soporte de ONNX Runtime o PyTorch podría ejecutarlo, pero el diseño apunta a CPU.
- Cabe en cualquier equipo consumer: incluso en Raspberry Pi o contenedores con poca memoria, dado el tamaño reducido del paquete.
- Opciones de despliegue: ONNX Runtime (recomendado, `model-int8.onnx`), Transformers con el checkpoint safetensors, y enlace desde Go mediante `daulet/tokenizers` para el tokenizador.
- Latencia y throughput: 9,31 ms por inferencia individual y 7,76 ms por lote de 8 en CPU (según la model card), lo que equivale a más de 1.000 títulos por segundo en lotes de 8.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (Benchmark-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `atttc-mmbert-12l-mikan-nyaa-42k` | 30,6 M | No disponible | 97/100 exactos, 99,77 % Span F1 | MIT | Hugging Face, ONNX + safetensors |
| `atttc-distilbert-mikan-nyaa-42k` (v4) | 135,0 M | No disponible | 91/100 exactos, 98,86 % Span F1 | No disponible | Hugging Face |
| `jhu-clsp/mmBERT-small` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa con el DistilBERT del mismo autor muestra una reducción de 4,35 veces en tamaño con mejora en exactitud y Span F1. Frente al `mmBERT-small` original, este modelo añade poda de vocabulario, poda de capas y destilación, pero no se han publicado métricas del base en el mismo benchmark.

## Limitaciones y advertencias

- Dominio muy restringido: está entrenado exclusivamente para títulos de torrents de anime en Mikan y Nyaa; su rendimiento fuera de ese dominio no está evaluado y previsiblemente será pobre.
- Idiomas limitados a zh, en y ja; títulos en otros idiomas o con transliteraciones mixtas pueden degradar la precisión.
- Riesgo de alucinación de etiquetas: como cualquier NER, puede asignar campos incorrectos en títulos ambiguos o mal formados; conviene validar la salida en producción.
- La longitud de contexto no está documentada en la información disponible; los títulos de torrents suelen ser cortos, pero no hay garantía para entradas largas.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, siempre que se mantenga el aviso de copyright.
- El modelo es discriminativo: no genera texto ni razona; no debe usarse para tareas conversacionales.
- Los datos de benchmark provienen del propio autor y de un conjunto interno de 100 títulos; no hay evaluación independiente publicada.
- El modelo tiene muy poca tracción en el Hub (43 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheey/atttc-mmbert-12l-mikan-nyaa-42k
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo comparable del mismo autor: https://huggingface.co/sheey/atttc-distilbert-mikan-nyaa-42k
- Tokenizador Rust para Go: https://github.com/daulet/tokenizers
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
