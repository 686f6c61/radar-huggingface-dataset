# Tiendat88/ruri-base-mlx-6bit

## Resumen
`Tiendat88/ruri-base-mlx-6bit` es una conversión comunitaria cuantizada a 6 bits en formato MLX del modelo de embeddings japonés `cl-nagoya/ruri-base`, desarrollado originalmente por cl-nagoya y pensado para búsqueda semántica de texto en japonés. La conversión permite ejecutar el modelo en Mac con chips Apple Silicon mediante la librería `mlx-embeddings`, reduciendo el tamaño de los pesos de 222 MB (versión original) a 91 MB.

La tarea del modelo es generar embeddings de frases y documentos para recuperación semántica (pipeline `sentence-similarity`). No es un modelo generativo: produce vectores normalizados mediante mean pooling de los estados ocultos del último token, con truncado a 512 tokens.

Su relevancia reside en el tamaño reducido y en el mantenimiento casi exacto del rendimiento de la versión original (coseno 0.9993 frente a la original, con caídas mínimas en JaQuAD: 72.1 → 71.8 nDCG@10). Es una opción práctica para desplegar búsqueda semántica japonesa en local en hardware Apple sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base, encoder transformer) |
| Parametros totales | No disponible (recuento de parametros no verificado en la ficha de HF) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso de la model card) |
| Tipos de cuantizacion | 6-bit (formato MLX) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`, repo de 0.1 GB) |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada a 6 bits del checkpoint `cl-nagoya/ruri-base`, un modelo de tipo BERT orientado a la generación de embeddings de frases. La cuantización se ha realizado en el formato MLX para ejecución en chips Apple Silicon; la model card no detalla los detalles del proceso de cuantización (grupo, algoritmo) ni los datos de entrenamiento originales, que remite a la model card de `cl-nagoya/ruri-base`.

La model card del modelo cuantizado indica que la agregación es mean pooling (promedio de los tokens atendidos por la máscara de atención) y que la salida se normaliza L2. No hay información proporcionada sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO).

## Capacidades
- Generación de embeddings de frases y documentos en japonés para similitud semántica y recuperación de información.
- Búsqueda semántica sobre corpus de texto en japonés (la model card muestra consultas tipo `クエリ:` y documentos tipo `文章:`).
- Extracción de características del encoder (representaciones de tokens o pooling manual).
- Soporte de truncado a 512 tokens para textos largos.
- Capacidad multilingüe: limitada al japonés; no se reporta soporte de otros idiomas.
- No es un modelo generativo: no hace tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No se reportan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso
- Búsqueda semántica local en Mac: indexar y consultar un corpus de documentos japoneses en Apple Silicon usando `mlx-embeddings`, con inferencia totalmente local y sin necesidad de GPU dedicada.
- Recuperación aumentada (RAG) para asistentes en japonés: generar embeddings de fragmentos de documentos y consultas para recuperar los pasajes relevantes antes de pasarlos a un LLM generativo.
- Sistemas de FAQ y atención al cliente en japonés: emparejar preguntas de usuarios con respuestas predefinidas mediante similitud de coseno entre embeddings; la model card evalúa este escenario con JaGovFaqs (90.8 nDCG@10).
- Deduplicación y agrupación de documentos: calcular embeddings de textos y agrupar por similitud para eliminar duplicados o clasificar contenido.
- Búsqueda semántica en pequeños conjuntos de documentos (por la ventana de 512 tokens y el modelo base): adecuado para bases documentales moderadas en un equipo de desarrollo.
- Prototipado y evaluación en portátiles Apple: pruebas rápidas de pipelines de embeddings con una huella de 91 MB de pesos, útil para validar el rendimiento de la cuantización 6-bit frente a la versión original.

## Benchmarks y rendimiento
La model card del autor incluye una comparación entre la versión original, 8-bit y 6-bit. Los resultados se midieron sobre corpus reducidos (400 consultas y 2.000 documentos muestreados), por lo que no son comparables con rankings oficiales.

| Modelo | Tamano | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Coseno vs original |
|---|---|---|---|---|
| Original (`cl-nagoya/ruri-base`) | 222 MB | 72.1 | 90.8 | – |
| 8-bit (`Tiendat88/ruri-base-mlx-8bit`) | 118 MB | 72.1 | 90.8 | 1.0000 |
| 6-bit (`Tiendat88/ruri-base-mlx-6bit`) | 91 MB | 71.8 | 90.8 | 0.9993 |

JaQuAD: 400 consultas sobre 2.000 documentos muestreados de 3.014. JaGovFaqs: 400 consultas sobre 2.000 documentos muestreados de 22.794. Textos truncados a 512 tokens. Solo se midió japonés.

## Requisitos de hardware
- El tamaño de pesos es de 91 MB (según la model card), lo que permite ejecución en CPU y en memoria unificada de Apple Silicon con muy poca huella.
- Pensado para chips Apple Silicon (series M) mediante la librería MLX; no se proporcionan requisitos de VRAM para GPU NVIDIA.
- No requiere GPU dedicada: cabe en cualquier Mac con Apple Silicon y en equipos con RAM modesta.
- Despliegue: `mlx-embeddings` (librería oficial de la conversión); no se reporta soporte directo de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/ruri-base-mlx-6bit` | Cuantizado 6-bit MLX, 91 MB | 512 tokens | JaQuAD 71.8, JaGovFaqs 90.8 nDCG@10 | Apache 2.0 | Hugging Face, librería `mlx` |
| `Tiendat88/ruri-base-mlx-8bit` | Cuantizado 8-bit MLX, 118 MB | 512 tokens | JaQuAD 72.1, JaGovFaqs 90.8 nDCG@10 | Apache 2.0 | Hugging Face, librería `mlx` |
| `cl-nagoya/ruri-base` (original) | BERT base, 222 MB | 512 tokens | JaQuAD 72.1, JaGovFaqs 90.8 nDCG@10 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria: no está afiliada a los autores originales (`cl-nagoya`); la model card lo advierte explícitamente.
- Solo japonés: no se reporta rendimiento ni soporte en otros idiomas.
- Ventana truncada a 512 tokens: los documentos largos se recortan, lo que puede degradar la recuperación si la información relevante está más allá de ese límite.
- Benchmark limitado y no comparable con rankings: los corpus están reducidos (documentos muestreados), y las puntuaciones son superiores a las de consultas sobre el corpus completo.
- Riesgo de pérdida de calidad por cuantización: JaQuAD baja de 72.1 a 71.8 nDCG@10 en la versión 6-bit frente a la original, aunque la similitud de coseno con la original es 0.9993.
- Sin datos de sesgos, alucinación (no genera texto) ni limitaciones adicionales en la información proporcionada.
- Formato MLX: la ejecución está atada a macOS/Apple Silicon y a la librería `mlx-embeddings`; el uso en otros entornos requiere reconversión.
- La model card no documenta el proceso de cuantización ni la semilla o métodos empleados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tiendat88/ruri-base-mlx-6bit
- Modelo base original: https://huggingface.co/cl-nagoya/ruri-base
- Versión 8-bit: https://huggingface.co/Tiendat88/ruri-base-mlx-8bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
