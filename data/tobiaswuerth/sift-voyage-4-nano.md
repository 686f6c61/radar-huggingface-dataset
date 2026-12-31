# tobiaswuerth/sift-voyage-4-nano

## Resumen
`tobiaswuerth/sift-voyage-4-nano` es un paquete de grafos ONNX del modelo de embeddings `MongoDB/voyage-4-nano` (revisión `587d8d6dcaec029a9779c2098d6af020e4a07c01`), empaquetado por la herramienta `sift` de su autor, un motor de búsqueda local. Convierte una consulta o un pasaje en un vector de 1.024 dimensiones y se carga desde ONNX Runtime, sin necesidad de framework de entrenamiento. El repositorio ocupa 2,1 GB e incluye `package.json`, `tokenizer.json`, dos grafos (`graphs.cpu/` en float32 y `graphs.gpu/` en float16), y `reference.bin` con entradas de prueba y salidas del grafo de 32 bits para validar cada carga. La identidad del paquete es el hash de su contenido, `cc962a5968be00f5c7e34b56fbe59469850e1ed06fd15a2adc92107b961309ec`. Es relevante porque redistribuye en formato ONNX portable y verificado un modelo de embeddings orientado a similaridad semántica, con integración específica en `sift` (verificación por checksum y ejecución con ONNX Runtime). El contexto de entrada admitido por `package.json` es de hasta 8.192 tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings (encoder transformer) exportado a grafos ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | Hasta 8.192 tokens (entrada definida en `package.json`) |
| Tipos de cuantizacion | Grafos ONNX en float32 (`graphs.cpu/`) y float16 con escalado entre capas y normalización final en 32 bits (`graphs.gpu/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo original; `LICENSE` y `NOTICE` copiados sin cambios) |
| Formato de pesos | ONNX (`graphs.cpu/`, `graphs.gpu/`), más `tokenizer.json`, `package.json` y `reference.bin` |

## Arquitectura y entrenamiento
El paquete no entrena pesos nuevos: el empaquetador de `sift` lee los pesos desde el archivo publicado de `MongoDB/voyage-4-nano` y los escribe en grafos ONNX. Para el grafo de GPU realiza una conversión a 16 bits con escalado que mantiene los valores entre capas dentro de rango y conserva la última normalización en 32 bits. El modelo original es un encoder de embeddings que produce vectores de 1.024 dimensiones; la ficha disponible no detalla numero de capas, dimensiones internas ni composición del dataset de entrenamiento. El repositorio incluye `reference.bin`, con entradas de prueba y las salidas del grafo de 32 bits, de modo que cada carga se valida contra esas referencias. El paquete se identifica por el hash de su contenido, lo que permite integridad verificable frente a la release.

## Capacidades
- Generación de embeddings de 1.024 dimensiones a partir de consultas o pasajes para tareas de similaridad semántica (`pipeline: sentence-similarity`).
- Procesamiento de entradas largas: el manifiesto declara вход hasta 8.192 tokens.
- Recuperación y búsqueda semántica local: integrado en el motor `sift`, que verifica checksums de los archivos y ejecuta los grafos con ONNX Runtime.
- Ejecución en dos backends: CPU con pesos float32 y GPU con pesos float16.
- Validación determinista de resultados mediante `reference.bin` (compara salidas del grafo de 32 bits).
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio; el propósito declarado es exclusivamente embeddings.

## Casos de uso
- Búsqueda semántica local en escritorio: ejecutar el grafo ONNX con ONNX Runtime sobre `graphs.cpu/` para indexar y consultar documentos sin salida a red, usando los 8.192 tokens de entrada para pasajes largos.
- Recuperación aumentada (RAG) en entornos con GPU: usar `graphs.gpu/` en float16 para calcular embeddings de chunks y consultas, con validación contra `reference.bin` para asegurar que la conversión a 16 bits no degrada las salidas.
- Deduplicación de contenido: vectorizar títulos y párrafos de un corpus y agrupar por similitud coseno, tarea para la que basta la dimensión fija de 1.024 y el contexto largo.
- Motor de búsqueda integrado con `sift`: distribuir el paquete por su nombre de modelo y hash; `sift` descarga el repositorio, comprueba cada archivo contra el checksum de la release y ejecuta los grafos.
- Filtrado y clasificación cero-shot por similitud: comparar embeddings de entradas con embeddings de etiquetas o prototipos predefinidos para enrutado de tickets o moderación basada en cercanía semántica.
- Evaluación reproducible en pipelines de CI: usar `reference.bin` como test de regresión al cambiar de backend (CPU vs. GPU) o al actualizar ONNX Runtime, verificando que la salida de 16 bits se mantiene dentro de tolerancia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no cuantificada en la información disponible; el repositorio ocupa 2,1 GB y contiene los grafos float32 (CPU) y float16 (GPU), por lo que el grafo de GPU requiere menos memoria que el de CPU.
- GPU recomendadas: no especificadas; el formato float16 de `graphs.gpu/` es adecuado para GPUs con soporte de operaciones FP16 (por ejemplo, series RTX y A100/H100), pero no hay datos publicados de compatibilidad verificada.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) consumido por `sift`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no sería esperable para un modelo de embeddings en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Dimension de embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tobiaswuerth/sift-voyage-4-nano` | Paquete ONNX del encoder `MongoDB/voyage-4-nano` | 1.024 | 8.192 tokens (según `package.json`) | Apache-2.0 | Hugging Face (repositorio de autor, 0 descargas, 0 likes) |
| `MongoDB/voyage-4-nano` | Modelo original | 1.024 | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (repositorio base) |
| Otros modelos de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los pesos no se han entrenado de nuevo: cualquier limitación, sesgo o comportamiento del modelo original `MongoDB/voyage-4-nano` se conserva íntegramente.
- El grafo de GPU usa float16 con escalado; las salidas pueden diferir ligeramente del grafo de 32 bits, por lo que `reference.bin` debe usarse con tolerancia explícita.
- Idiomas soportados no disponibles: no hay garantía documentada de rendimiento multilingüe.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no debe emplearse en tareas fuera de embedding y similitud semántica.
- El repositorio declara explícitamente no estar afiliado ni respaldado por el publicador del modelo original.
- El contexto máximo (8.192 tokens) procede del manifiesto `package.json`; no hay documentación adicional sobre truncado, pooling o precisión más allá de lo indicado.
- Licencia Apache-2.0 heredada con `LICENSE` y `NOTICE` sin cambios: conviene revisar las obligaciones de atribución en productos derivados.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-23: no hay evidencia pública de uso en producción.

## Enlaces
- Repositorio del paquete: https://huggingface.co/tobiaswuerth/sift-voyage-4-nano
- Modelo base: https://huggingface.co/MongoDB/voyage-4-nano
- Herramienta de empaquetado sift: https://github.com/tobiaswuerth/sift
