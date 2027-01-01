# SLM-Records/BananaMind__MiniBananaMind-v4-9M

## Resumen

MiniBananaMind-v4-9M es un modelo de lenguaje causal de 8,88 millones de parámetros desarrollado por SLM-Records, entrenado como continuación de MiniBananaMind-v3-9M. Se trata de un modelo base (no ajustado para instrucciones) pensado para investigar el entrenamiento de modelos de lenguaje de escala reducida con vocabularios especializados en matemáticas.

El modelo emplea una arquitectura de decodificador tipo Llama personalizada, con 9 capas, dimensión oculta de 256, 8 cabezas de atención con 2 cabezas KV (GQA) y embeddings de entrada y salida compartidos. Destaca por su tokenizador BPE byte-level de 8.192 tokens con tokenización numérica sensible a dígitos: cada dígito se codifica como un token individual, de modo que números como «18» se representan como dos tokens separados, evitando que las cifras se colapsen en tokens numéricos grandes.

Su relevancia radica en el enfoque eficiente: solo 3.082 millones de tokens adicionales de preentrenamiento continuado sobre Cosmopedia-v2 con una única NVIDIA RTX 5070 Ti, partiendo de un modelo ya entrenado sobre ~13.500 millones de tokens de FineWeb-Edu y FineMath. Es un ejemplo práctico de adaptación de dominio con recursos de consumo, publicada con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador Llama personalizado (9 capas, hidden 256, intermediate 768, 8 cabezas de atencion, 2 cabezas KV) |
| Parametros totales | 8.884.992 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; apto para conversiones mediante herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con arquitectura de decodificador tipo Llama: 9 capas, dimensión oculta de 256, tamaño intermedio de 768, 8 cabezas de atención y 2 cabezas KV (atención por grupos), con embeddings de entrada y salida compartidos. El vocabulario es de 8.192 tokens mediante un tokenizador BPE byte-level propio con tokenización sensible a dígitos: los IDs 9 a 18 corresponden a los dígitos 1–9 y 0 respectivamente, de forma que «18» se tokeniza como [9, 16] y «227» como [10, 10, 15].

El entrenamiento tiene dos fases. La fase base, absorbida de MiniBananaMind-v3-9M, utilizó 12.047.375.481 tokens de FineWeb-Edu (muestra sample-10BT), 1.500.000.000 tokens de FineMath y los datos de smollm-corpus, todo retokenizado con el tokenizador numérico. La fase de preentrenamiento continuado añadió 3.088.259.472 tokens de Cosmopedia-v2 retokenizados, ejecutados durante 2.613 pasos de optimización con secuencia de 1.024, batch de 72, acumulación de gradiente de 16 (1.179.648 tokens por paso), learning rate de 1e-4 con mínimo de 1e-5, warmup de 200 pasos, weight decay de 0,1 y semilla 1337, sobre una NVIDIA RTX 5070 Ti. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en inglés en modo de continuación (modelo base, no chat).
- Tokenización numérica sensible a dígitos que preserva la estructura de las cifras, orientada a tareas aritméticas y matemáticas.
- Preentrenamiento reforzado en dominio matemático y educativo mediante FineMath, FineWeb-Edu y Cosmopedia-v2.
- Ventana de contexto de 1.024 tokens para continuaciones de texto de longitud corta a media.
- Ejecución en hardware de consumo con huella de memoria muy reducida.
- Sin soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Sin ajuste por instrucciones: no responde a prompts conversacionales como un asistente.

## Casos de uso

- Investigación de tokenizadores numéricos: permite reproducir experimentos sobre el efecto de la tokenización dígito a dígito en tareas aritméticas con un modelo de menos de 9 millones de parámetros, entrenable en una GPU de consumo.
- Prototipado rápido de pipelines de generación: por su tamaño (0,1 GB de repo) es adecuado como banco de pruebas para validar configuraciones de muestreo, penalización de repetición o integración con `transformers` antes de escalar a modelos mayores.
- Experimentos de preentrenamiento continuado: sirve como punto de partida documentado (learning rate, batch, pasos, hardware y pérdidas de referencia) para adaptar modelos pequeños a nuevos dominios con presupuestos mínimos.
- Evaluación educativa de técnicas de entrenamiento: el registro detallado de hiperparámetros y volúmenes de tokens permite estudiar el escalado y la mezcla de datasets a esta escala.
- Generación de continuaciones de texto cortas en inglés con fines de demostración: completar frases o párrafos en modo greedy con `max_new_tokens` de 64 a 128 y `repetition_penalty=1.1`.
- Benchmarking de código personalizado: su carga con `trust_remote_code=True` lo convierte en un caso de prueba para verificar compatibilidad de implementaciones propias en versiones recientes de `transformers`.
- Análisis de transferencia entre fases de entrenamiento: comparar las salidas de v3 y v4 permite medir el efecto de 3.082 millones de tokens adicionales de Cosmopedia-v2 en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en precisión completa (fp32) para los 8,88 millones de parámetros; alrededor de 18 MB en bfloat16 y 9 MB en float16. La memoria del tokenizador y del runtime de PyTorch añade varios cientos de MB en la práctica.
- GPU recomendadas: cualquier GPU con soporte CUDA o ROCm; el propio entrenamiento se realizó en una NVIDIA RTX 5070 Ti. También funciona en CPU, dado el tamaño del modelo.
- Cabe en cualquier GPU de consumo actual (RTX 30/40/50, GTX 16, integradas con CUDA) y en muchos dispositivos edge.
- Opciones de despliegue: carga nativa con `transformers` usando `trust_remote_code=True` (código de arquitectura personalizado). No se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, y la conversión a GGUF no está verificada en la información disponible.
- Latencia y throughput estimados: no disponibles; con este número de parámetros la generación es del orden de milisegundos a decenas de milisegundos por token en GPU de consumo, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| MiniBananaMind-v4-9M | 8,88 M | 1.024 | Apache 2.0 | Publicado en Hugging Face, 0 descargas |
| MiniBananaMind-v3-9M | ~8,9 M (misma arquitectura y tokenizador) | 1.024 | Apache 2.0 | Checkpoint base del que parte v4 |
| Modelos de la serie SmolLM | No disponible en la información proporcionada | No disponible | No disponible | No disponible |
| Otros SLM de ~10 M parámetros | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría no está respaldada por datos publicados en la información disponible; el único punto de referencia explícito es el checkpoint base v3.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene formato de chat.
- Riesgo alto de alucinación y de continuaciones incoherentes por la escala (8,88 millones de parámetros) y la ventana de solo 1.024 tokens.
- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- La tokenización numérica sensible a dígitos alarga las secuencias con muchos números, lo que reduce el número efectivo de cifras que caben en el contexto de 1.024 tokens.
- Requiere `trust_remote_code=True` por su arquitectura personalizada, lo que implica ejecutar código del repositorio; conviene auditar dicho código antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay garantías de calidad para aplicaciones productivas.
- No hay datos publicados de benchmarks, descargas ni validaciones independientes (0 descargas y 0 likes en el Hub en el momento de la consulta).
- El checkpoint corresponde al paso 2.613 del preentrenamiento continuado; no se documenta una curva de pérdida ni criterios de selección del checkpoint final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MiniBananaMind-v4-9M
- Checkpoint base MiniBananaMind-v3-9M (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Cosmopedia-v2 (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
