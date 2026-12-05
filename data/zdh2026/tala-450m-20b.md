# zdh2026/TALA-450M-20B

## Resumen

TALA-450M-20B es un modelo de lenguaje base de tipo "looped transformer" desarrollado por Dehong Zheng y colaboradores (publicado en arXiv:2611.39694v1, con el identificador de Hugging Face zdh2026). El modelo resuelve un problema concreto: el coste de la caché KV en transformers con recursión de capas. Para ello comparte un "Base" derivado del token a través de la profundidad computacional y construye latentes "Stage" compactos a partir del estado oculto actual, eliminando la necesidad de una tabla de lookup de tokens aprendida adicional.

El checkpoint público contiene 445.937.312 parámetros únicos distribuidos en 18 capas físicas con 4 recursiones, una ventana de contexto de 4.096 tokens y el vocabulario de GPT-2 (50.257 tokens). Se entrenó sobre FineWeb-Edu con atención causal de documentos empaquetados y reinicios de posición, procesando 20.000.014.336 posiciones a lo largo de 38.147 actualizaciones con decaimiento WSD final.

Su relevancia actual radica en que demuestra una vía arquitectónica para reducir el almacenamiento lógico de la caché KV (27.904 bytes por token en BF16 según el paper) manteniendo un rendimiento razonable en tareas zero-shot (51,31 % en CS9, media de nueve tareas) y en recuperación de contexto largo (80,74 % en NIAH6 a 4K). Es un modelo de investigación, no un asistente conversacional afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con Base compartido y latentes Stage; 18 capas físicas, 4 recursiones |
| Parametros totales | 445.937.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos FP32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (257 tensores FP32, 1.783.777.192 bytes) |

## Arquitectura y entrenamiento

TALA es un transformer con recursión de capas ("looped"): comparte un Base derivado del token a través de la profundidad computacional y genera latentes Stage compactos a partir del estado oculto actual. Cada capa suma las claves y valores de contenido del Base y del Stage antes de una única softmax causal. La arquitectura no usa tabla de lookup de tokens aprendida adicional. Los detalles públicos indican Base 704, Stage 176 por ejecución, proyecciones Stage atadas entre recursiones, 32 dimensiones posicionales y vocabulario GPT-2 de 50.257 tokens con ID de fin de texto 50.256.

El entrenamiento es de predicción del siguiente token sobre FineWeb-Edu con atención causal de documentos empaquetados y reinicios de posición. Se procesaron 20.000.014.336 posiciones en 38.147 actualizaciones con decaimiento WSD final. El paper reporta 213,561 EFLOPs de entrenamiento. No se documentan fases de RLHF, DPO ni ajuste por instrucciones: es un modelo base de completado.

## Capacidades

- Generación de texto por completado del siguiente token (modelo base, no afinado para instrucciones).
- Razonamiento zero-shot evaluado en nueve tareas (CS9), incluyendo ambas variantes de LAMBADA y MMLU en formato de continuación.
- Recuperación de información en contexto largo (NIAH6, seis tareas RULER a 4K).
- Capacidad multilingüe: no documentada; el corpus FineWeb-Edu es mayoritariamente inglés.
- Tool calling / function calling: no soportado de forma nativa (modelo base sin formato de herramientas).
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas eficientes en caché KV: sirve como referencia reproducible para medir el impacto del Base compartido y los latentes Stage frente a transformers convencionales con la misma profundidad efectiva.
- Completado de texto corto en CPU: el bundle incluye un comando de referencia (`tala-complete`) que ejecuta forwards de prefijo completo y genera ocho tokens, útil para validación de pipelines de inferencia en entornos sin GPU.
- Pruebas de recuperación en contexto largo: con 4.096 tokens de ventana y un 80,74 % en NIAH6, permite experimentar con tareas de needle retrieval y comparar con arquitecturas de atención completa.
- Benchmarking de decodificación y latencia: al ser un modelo pequeño (445M parámetros) con 18 capas físicas y 4 recursiones, es adecuado para medir coste computacional por token y validar estimaciones de memoria en distintos backends.
- Reproducibilidad de papers: el repo incluye `resolved_config.json`, `release_manifest.json` y verificación SHA-256, lo que facilita replicar los resultados del paper en entornos controlados.
- Educación y docencia: modelo de tamaño contenido para explicar conceptos de transformers con recursión, compartición de latentes y atención causal empaquetada en cursos o talleres.

## Benchmarks y rendimiento

Datos publicados en las Tablas 2 y 6 del paper (arXiv:2611.39694v1) al final del entrenamiento (20B posiciones). CS9 es la media de nueve tareas zero-shot; NIAH6 es la media de seis tareas RULER de recuperación a 4K.

| Modelo | Parametros unicos | KV BF16 B/token | EFLOPs de entrenamiento | NLL de validacion | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|---:|
| TALA | 445.937.312 | 27.904 | 213,561 | 2,511 | 51,31 | 80,74 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estas mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,8 GB solo para pesos, más activaciones y caché KV; el repo no publica medidas de memoria pico en dispositivo.
- El paper reporta 27.904 bytes por token de almacenamiento lógico de caché KV en BF16 a 4K; a 4.096 tokens esto supone unos 114 MB de caché lógica.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en FP32 o cuantizado, aunque no se han validado estos despliegues.
- Despliegue: el autor proporciona el paquete `tala` (instalable desde GitHub en el commit 8ccec13) con comando `tala-complete` para CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el comportamiento de serving y la memoria pico requieren mediciones separadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para enfrentar TALA con alternativas de la misma categoría. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| TALA-450M-20B | 445.937.312 | 4.096 | Apache 2.0 | Hugging Face (zdh2026/TALA-450M-20B) |
| GPT-2 (referencia de vocabulario) | 124M–1.5B | 1.024 | MIT | Hugging Face |
| Alternativas looped/eficientes en KV | no disponible | no disponible | no disponible | no disponible |

La comparación de rendimiento con modelos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base de completado del siguiente token: no está afinado para instrucciones, diálogo ni formato de chat.
- Riesgo de alucinación inherente a un modelo base entrenado solo con predicción del siguiente token; no se documentan mitigaciones.
- Ventana de contexto limitada a 4.096 tokens; no soporta contextos más largos de forma nativa.
- Idiomas: no documentados; el corpus FineWeb-Edu es mayoritariamente inglés, por lo que el rendimiento en castellano es incierto.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa.
- El bundle de datos excluye el orden original de los datos y solo proporciona agregados, lo que limita la reproducibilidad exacta del entrenamiento.
- El autor advierte que las cifras de KV en BF16 describen almacenamiento lógico persistente a 4K y que el comportamiento de serving y la memoria pico requieren mediciones separadas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación sin evaluación de seguridad, su uso en producción requiere auditoría propia.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta; ecosistema y soporte de terceros muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/TALA-450M-20B
- Paper: https://arxiv.org/abs/2611.39694v1
- Página del proyecto: https://ddshif.github.io/TALA/
- Repositorio GitHub: https://github.com/ddshif/TALA
- Guía de E/S del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guía de evaluación: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuración resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/tala_l18_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
