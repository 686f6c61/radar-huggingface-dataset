# RikkaBotan/NexteraBERTv2-JaEn-base-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsts-gguf es un conjunto de ficheros GGUF cuantizados del modelo RikkaBotan/NexteraBERTv2-JaEn-base-jsts, un encoder transformer afinado para clasificación de secuencias (text-classification) y orientado a los idiomas japones y inglés. Lo publica el investigador independiente RikkaBotan, autor también del runtime NexteraBERTv2.cpp, que permite cargar estos ficheros y descomprimir los pesos hacia PyTorch.

El interés de esta publicación es práctico: ofrece seis variantes de cuantización (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con pérdidas de precisión mínimas frente al modelo original en fp32, lo que permite desplegar el encoder en entornos con poca memoria (desde 112,4 MiB en Q4_K_M) sin reentrenar ni cambiar el pipeline. Cada fichero es autocontenido: incluye pesos, hiperparámetros, tokenizador y cabeza de clasificación.

Es relevante ahora porque demuestra un flujo de cuantización GGUF para arquitecturas encoder fuera del ecosistema llama.cpp, con métricas de fidelidad publicadas (Spearman y similitud coseno) que permiten decidir qué nivel de compresión usar en producción. La longitud de contexto, el número exacto de parámetros y los datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (NexteraBERTv2, según tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (formatos ggml) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (un fichero por cuantización; contenedor autocontenido) |

Tamaños de fichero publicados:

| Fichero | Tipo | Pesos | Tamaño |
|---|---|---|---:|
| NexteraBERTv2-JaEn-base-jsts-F32.gguf | F32 | sin cuantizar | 633,5 MiB |
| NexteraBERTv2-JaEn-base-jsts-F16.gguf | F16 | media precisión | 320,8 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q8_0.gguf | Q8_0 | 8 bits | 174,2 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q6_K.gguf | Q6_K | 6 bits | 142,5 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,0 MiB |
| NexteraBERTv2-JaEn-base-jsts-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,4 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder transformer (la familia NexteraBERTv2) afinado para clasificación de secuencias, según la model card del modelo base y el pipeline declarado (`text-classification`). La cuantización solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; normas, kernels de convolución, sesgos y tensores pequeños permanecen en float de 32 bits. Los tipos K exigen filas de un múltiplo de 256 pesos; el resto de filas usa el tipo uniforme más cercano, siguiendo la regla de llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el proceso de cuantización se realizó con la herramienta NexteraBERTv2.cpp y que la evaluación de fidelidad se hizo descomprimiendo cada fichero y ejecutándolo en el mismo modelo PyTorch que los pesos originales, de modo que la única diferencia medida es la cuantización.

## Capacidades

- Clasificación de secuencias (pipeline `text-classification`), incluyendo clasificación de pares de frases: el ejemplo de uso pasa dos frases al tokenizador.
- Procesamiento bilingüe japonés-inglés (tags `ja` y `en`).
- Inferencia en modo encoder con posiciones enmascaradas (la evaluación de fidelidad usa posiciones enmascaradas para un encoder).
- Carga mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos hacia el modelo PyTorch.
- No soporta tool calling, agentes, generación de texto ni visión: es un encoder de clasificación, no un modelo generativo.
- No se mencionan modos de razonamiento, etiquetas think ni capacidades multimodales.

## Casos de uso

- Clasificación de textos en japonés e inglés en producción: el modelo permite etiquetar documentos, reseñas o tickets con un encoder de 112,4 MiB en Q4_K_M, adecuado para servicios con presupuesto de memoria reducido.
- Filtrado y moderación de contenido bilingüe: al ser un encoder de clasificación, se integra en pipelines de preprocesado para descartar o priorizar textos antes de pasarlos a un modelo generativo más costoso.
- Verificación de similitud o relación entre pares de frases: el ejemplo de la model card acepta dos frases como entrada, lo que encaja en tareas de detección de duplicados o emparejamiento de consultas.
- Clasificación en dispositivos con poca VRAM o en CPU: las variantes Q4_K_M (112,4 MiB) y Q5_K_M (127,0 MiB) caben en cualquier GPU consumer y permiten despliegue local sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: los ficheros publicados permiten medir el impacto de la compresión (Spearman y coseno frente a fp32) antes de fijar una variante en producción.
- Integración en pipelines de investigación NLP: al cargarse en PyTorch mediante `load_model`, se puede insertar en flujos existentes de Hugging Face sin cambiar el código de inferencia.
- Clasificación de bajo consumo en entornos embebidos o contenedores ligeros: el tamaño de los ficheros Q4_K_M y Q5_K_M facilita imágenes Docker pequeñas y arranques rápidos.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo en fp32 (500 ejemplos de validación, posiciones enmascaradas para un encoder; puntuaciones multiplicadas por 100 salvo el coseno):

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 89,71 | - |
| F32 | 89,71 | 1,0000 |
| F16 | 89,71 | 1,0000 |
| Q8_0 | 89,70 | 1,0000 |
| Q6_K | 89,70 | 1,0000 |
| Q5_K_M | 89,79 | 0,9999 |
| Q4_K_M | 89,57 | 0,9997 |

No se han publicado resultados de benchmarks de tareas (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para los pesos; hay que sumar activaciones y overhead de PyTorch, no cuantificados en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para las variantes cuantizadas; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, en todas las variantes, incluidas las de gama baja, dado el tamaño máximo de 633,5 MiB en F32.
- Opciones de despliegue: carga mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos hacia PyTorch. Los ficheros no cargan en `llama-server` ni `llama-embedding` porque llama.cpp no conoce esta arquitectura. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas de este modelo ni de alternativas comparables en la información proporcionada. A modo de referencia estructural, se compara con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsts-gguf | no disponible | no disponible | CC-BY-SA-4.0 | GGUF (6 cuantizaciones) | Hugging Face |
| NexteraBERTv2-JaEn-base-jsts (base) | no disponible | no disponible | CC-BY-SA-4.0 | no disponible | Hugging Face |

No se identifican en la información disponible otros modelos comparables de la misma categoría (encoder bilingüe ja-en de clasificación) con datos verificables.

## Limitaciones y advertencias

- Es un encoder de clasificación, no un modelo generativo: no sirve para generación de texto, chat, tool calling ni agentes.
- Los ficheros GGUF no son compatibles con llama.cpp (`llama-server`, `llama-embedding`); requieren el runtime NexteraBERTv2.cpp y su script de carga en Python.
- La licencia CC-BY-SA-4.0 impone atribución y compartir igual: cualquier obra derivada debe publicarse bajo la misma licencia, lo que condiciona el uso comercial.
- El alcance lingüístico se limita a japonés e inglés; no hay datos sobre otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado en un encoder de clasificación) ni longitud máxima de contexto.
- Las métricas publicadas son de fidelidad de cuantización, no de calidad en tareas reales; el rendimiento en producción debe validarse con datos propios.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsts
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
