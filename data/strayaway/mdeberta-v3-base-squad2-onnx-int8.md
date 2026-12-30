# strayaway/mdeberta-v3-base-squad2-onnx-int8

## Resumen

mdeberta-v3-base-squad2-onnx-int8 es una versión comprimida del modelo de respuesta a preguntas extractiva timpal0l/mdeberta-v3-base-squad2, fine-tuning del modelo base multilingüe microsoft/mdeberta-v3-base sobre SQuAD 2 (incluye preguntas sin respuesta). El autor, strayaway, lo exporta a ONNX y lo cuantiza a 8 bits (esquema MatMulNBits), reduciendo el tamaño de 1.114 MB a 320 MB sin reentrenar.

El problema que resuelve es ejecutar Question Answering multilingüe en entornos con recursos muy limitados: según la model card, corre en CPU de móvil con unos 330 MB de memoria pico y responde en 0,18 s (PC x86 de 8 núcleos) o 1,2 s (móvil Android de gama media) para ventanas de 384 tokens. La innovación clave está en que preserva la calidad casi intacta (F1 83,90 en SQuAD 2 dev frente a 84,01 del original) manteniendo operaciones de atención en precisión exacta para evitar la degradación típica de la cuantización int8.

Es relevante para despliegues edge, búsqueda semántica local y sistemas de QA on-device sin GPU, donde el modelo original (~1,1 GB en ONNX) resulta inviable y alternativas como onnx-community/...-ONNX (int8 a 317 MB) degradan drásticamente la calidad (F1 59,79).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (mDeBERTa-v3 base), transformer encoder con disentangled attention |
| Parametros totales | ~278 M (derivado de mDeBERTa-v3-base; dato no indicado explicitamente en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de 384 tokens en los ejemplos de la model card (contexto nativo del base: 512 tokens) |
| Tipos de cuantizacion | INT8 (MatMulNBits, bloques de 128; embeddings int8 con una escala por palabra; entradas exactas en las 12 capas de atención key y en la última capa) |
| Idiomas soportados | Multilingüe (probado en ucraniano, alemán, rumano, español, ruso, griego, vietnamita, turco, hindi, árabe y chino) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx + model.onnx.data); tamaño total del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es mDeBERTa-v3-base, un transformer encoder de DeBERTa-v2 preentrenado de forma multilingüe por Microsoft (MIT). Sobre él, timpal0l aplicó un fine-tuning extractivo sobre el dataset rajpurkar/squad_v2, que incluye preguntas con y sin respuesta (el modelo debe devolver la posicion "sin respuesta" cuando la pregunta no es contestable). No se han publicado detalles sobre número de épocas, hiperparámetros o si hubo fases adicionales de RLHF/DPO (no disponible).

La versión presentada aquí no se reentrena: strayaway exporta el modelo original a ONNX y aplica cuantización int8 en dos pasos (word table con una escala por palabra y pesos de capas en bloques de 128, usando el operador MatMulNBits de ONNX Runtime). La decisión técnica central es mantener entradas en precisión exacta para las 12 capas de atención key y la última capa; según la model card, la cuantización int8 de esas capas era la principal fuente de pérdida de calidad. Solo se ha probado con ONNX Runtime 1.32.0 en CPU.

## Capacidades

- Question answering extractivo multilingüe: localiza el fragmento de texto que responde a una pregunta o indica que no hay respuesta.
- Detección de preguntas sin respuesta (SQuAD 2): devuelve una puntuación de "no respuesta" mediante `start[0] + end[0]`.
- Manejo de textos largos mediante ventanas solapadas de hasta 384 tokens (el script de ejemplo recorta a máximo 30 tokens de respuesta).
- Ejecución en CPU sin GPU con ONNX Runtime y el operador `MatMulNBits`.
- No soporta tool calling, agentes, generación libre, visión, audio, ni cómputo o combinación de hechos entre fragmentos (limitación explícita de la model card).
- No incluye tokenizador en el repo; hay que aportar uno compatible con mDeBERTa-v3 (p. ej., desde el modelo base).

## Casos de uso

- Búsqueda de respuestas on-device en móviles: integrar el ONNX en una app Android para responder preguntas sobre documentos locales (contratos, notas) en ~0,3-1,2 s por ventana, con ~330 MB de memoria pico.
- Atención al cliente FAQ sobre catálogos: localizar la respuesta exacta en fichas de producto o bases de conocimiento en varios idiomas (español, alemán, rumano, etc.), sin coste de GPU.
- Sistemas de QA en edge/IoT o dispositivos con RAM limitada: deployments en mini-PC x86 con 8 núcleos y ~290 MB de memoria, respondiendo en ~0,18 s por ventana.
- Análisis documental offline en banca o legal: extraer respuestas concretas sobre cláusulas o importes en contratos multilingües, usando ventanas solapadas y seleccionando la de mayor puntuación.
- Prefiltrado en pipelines RAG: usar el modelo barato para verificar si un chunk contiene la respuesta antes de invocar un LLM generativo de mayor coste.
- Aplicaciones educativas o de estudio de idiomas: generar preguntas y verificar respuestas sobre textos de lectura, aprovechando su cobertura multilingüe.
- Enriquecimiento de bases de datos o motores de búsqueda: añadir "respuestas directas" (estilo featured snippet) a resultados de búsqueda sin infraestructura GPU.

## Benchmarks y rendimiento

SQuAD 2 dev (Exact Match y F1, límite de "no answer" = 0), según la model card:

| Modelo | Tamaño | Preguntas | Exact | F1 | F1 (respuesta existe) | "No answer" correctas |
|---|---|---|---|---|---|---|
| Original (publicado por su autor) | 1.114 MB | 11.873 | 80,88 | 84,01 | 85,91 | 82,10 |
| **Este modelo** | **320 MB** | 11.873 | 80,75 | 83,90 | 85,84 | 81,97 |
| Original (ejecución del autor) | 1.114 MB | 3.000 | 80,53 | 83,69 | 85,45 | 81,99 |
| **Este modelo** | **320 MB** | 3.000 | 80,60 | 83,72 | 85,49 | 81,99 |
| onnx-community int8 | 317 MB | 3.000 | 54,90 | 59,79 | 75,64 | 44,38 |

F1 en otros idiomas (mismas preguntas para ambos modelos, según la model card):

| Idioma | Preguntas | Original | Este modelo |
|---|---|---|---|
| Ucraniano (UA-SQuAD) | 3.000 | 71,22 | 71,22 |
| Alemán (XQuAD) | 400 | 77,20 | 77,83 |
| Rumano (XQuAD) | 400 | 76,55 | 76,78 |
| Español (XQuAD) | 400 | 75,75 | 76,09 |
| Ruso (XQuAD) | 400 | 72,14 | 72,37 |
| Griego (XQuAD) | 400 | 70,67 | 70,51 |
| Vietnamita (XQuAD) | 400 | 69,58 | 70,20 |
| Turco (XQuAD) | 400 | 69,02 | 68,87 |
| Hindi (XQuAD) | 400 | 66,50 | 66,50 |
| Árabe (XQuAD) | 400 | 63,13 | 63,83 |
| Chino (XQuAD) | 400 | 62,02 | 62,10 |

Las diferencias por debajo de ~1 punto son ruido, según la model card.

## Requisitos de hardware

- Memoria: ~330 MB pico en proceso completo en móvil Android; ~290 MB con fichero mapeado en PC x86 de 8 núcleos.
- GPU: no requerida; validado solo en CPU con ONNX Runtime 1.32.0. Cabe de sobra en cualquier GPU consumer si se opta por ejecutar ONNX con EP CUDA (no reportado en la model card).
- Latencia (4 hilos, ventana de 384 tokens): ~0,3 s en Android de gama alta reciente; ~1,2 s en Android de gama media con 6 GB de RAM; ~0,18 s en PC x86 de 8 núcleos.
- Despliegue: ONNX Runtime (operador `MatMulNBits`, `enable_cpu_mem_arena=False` recomendado); no se ha probado vLLM, llama.cpp, Ollama ni TGI (no aplica para un encoder de QA).
- Almacenamiento: 320 MB de pesos (`model.onnx` + `model.onnx.data`) más el tokenizador aparte.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | SQuAD 2 F1 | Licencia | Notas |
|---|---|---|---|---|---|
| **Este modelo** (int8 ONNX) | 320 MB | 384-512 tokens | 83,90 (dev completo) | MIT | CPU-friendly, ~330 MB RAM |
| timpal0l/mdeberta-v3-base-squad2 | ~1.114 MB (ONNX) | 384-512 tokens | 84,01 | MIT | Original sin cuantizar; 3,5x más grande |
| onnx-community/mdeberta-v3-base-squad2-ONNX (`model_int8.onnx`) | 317 MB | 384-512 tokens | 59,79 (con límite 0) / 67,81 (límite óptimo) | MIT | Alternativa int8 con fuerte degradación |
| microsoft/mdeberta-v3-base | ~278 M params | 512 tokens | No aplica (base sin QA) | MIT | Modelo preentrenado, requiere fine-tuning |

## Limitaciones y advertencias

- Falsos positivos en preguntas sin respuesta: en SQuAD 2 responde erróneamente a ~18% de las preguntas no contestables.
- Es puramente extractivo: copia fragmentos del texto; no redacta, cuenta ni combina información de distintas partes del documento.
- No genera texto ni soporta tool calling, agentes o multi-turno; requiere orquestación externa para conversaciones.
- Solo se ha probado en los idiomas de las tablas (ucraniano, alemán, rumano, español, ruso, griego, vietnamita, turco, hindi, árabe, chino); otros pueden funcionar peor.
- Restringe la respuesta a máximo 30 tokens en el ejemplo; respuestas más largas requieren ajustar el código.
- No incluye tokenizador; hay que obtenerlo del modelo base. Requiere ONNX Runtime con `MatMulNBits` (probado solo con 1.32.0).
- Textos largos deben trocearse en ventanas solapadas y elegir la mejor puntuación; puede fallar si la respuesta cruza el borde de la ventana.
- Licencia MIT en toda la cadena (modelo, base y derivado), sin restricciones comerciales conocidas; los datasets de test (SQuAD 2 y XQuAD CC BY-SA 4.0) no se redistribuyen en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strayaway/mdeberta-v3-base-squad2-onnx-int8
- Modelo base del fine-tuning: https://huggingface.co/timpal0l/mdeberta-v3-base-squad2
- Modelo base original: https://huggingface.co/microsoft/mdeberta-v3-base
- Alternativa ONNX int8 (onnx-community): https://huggingface.co/onnx-community/mdeberta-v3-base-squad2-ONNX
- Dataset SQuAD 2: https://huggingface.co/datasets/rajpurkar/squad_v2
