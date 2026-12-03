# Tesseract3D/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es una cuantización comunitaria del modelo Ergo de Amazon Frontier Model Research, un transformer de mezcla de expertos (MoE) con 564.385.054.464 parámetros totales según los tensores publicados y un tamaño declarado de 1,1 billones de parámetros en su versión original BF16. La conversión la firma Tesseract3D y se ha realizado sobre dos NVIDIA DGX Spark, que cuantizaron de forma alterna los shards del checkpoint original fijado en el commit f47e685ec4b5095a0880e05cc514a4026859f9ed. El resultado es un checkpoint de 659.816.707.072 bytes (614,50 GiB) distribuido en 65 shards de pesos.

El interés técnico de esta ficha reside en el formato NVFP4 aplicado a los expertos enrutados: cada byte empaqueta dos pesos E2M1, cada bloque de 16 features de entrada lleva una escala E4M3 y cada matriz de experto conserva una escala FP32. Las proyecciones up y down de los 256 expertos enrutados en cada una de las 63 capas MoE —32.256 matrices en total— están cuantizadas, mientras que atención, embeddings, expertos compartidos, capa densa, routers, normalizaciones y cabeza de salida mantienen sus bytes originales.

Es relevante ahora porque demuestra un flujo de cuantización reproducible y verificable byte a byte en hardware consumer/prosumer (DGX Spark) sobre un modelo de escala frontera, con métricas de reconstrucción publicadas y checksums SHA-256 por shard. No obstante, la calidad de generación extremo a extremo, la precisión en tareas y el throughput de servicio todavía no se han medido según la model card, y el checkpoint completo de pesos estaba pendiente en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 63 capas MoE con 256 expertos enrutados por capa |
| Parametros totales | 564.385.054.464 (según tensores safetensors); 1,1 billones declarados en el modelo base BF16 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas de bloque E4M3 y escala por experto FP32) en expertos enrutados; resto en BF16 original |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license (con Exhibit A de uso aceptable) |
| Formato de pesos | safetensors (65 shards, layout `ergo_nvfp4` con lector propio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 63 capas MoE, cada una con 256 expertos enrutados. La cuantización afecta exclusivamente a las proyecciones up y down de esos expertos (32.256 matrices), empaquetando dos pesos E2M1 por byte con el input par en el nibble bajo. Cada bloque de 16 features de entrada tiene una escala E4M3 y cada matriz de experto una escala FP32. Atención, embeddings, expertos compartidos, capa densa, routers, normalizaciones y cabeza de salida conservan los bytes BF16 originales. El método es puramente de pesos, sin calibración de activaciones.

El proceso de conversión se validó de forma cruzada: cada DGX Spark cuantizó de forma independiente los mismos 33.554.432 pesos BF16 de la capa 1, experto 0, proyección down, y ambos produjeron pesos empaquetados, escalas de bloque y escala de experto idénticos byte a byte a la referencia en CPU. El lector decodifica la matriz a BF16 y se comparó contra los pesos originales con cosine similarity de 0,997234, error L2 relativo de 0,074434 y error absoluto máximo de 0,024414 en esa matriz de prueba. A nivel de checkpoint completo, el conversor verifica cada shard de entrada contra el SHA-256 de Amazon y compara la primera fila reconstruida de salida de cada matriz de experto enrutado con su fuente BF16; el error L2 relativo agregado se registra en `conversion_report.json`. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y de código (tag `coding` en el repo).
- Razonamiento multi-paso mediante arquitectura MoE con 256 expertos enrutados por capa.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes: no disponible en la información.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información.
- Inferencia requiere un adaptador específico para el layout `ergo_nvfp4` de esta release; no es un checkpoint plug-and-play con `transformers` estándar.

## Casos de uso

- Servicio de generación de código en producción: el modelo está etiquetado como `coding` y su naturaleza MoE permite activar solo una fracción de los 256 expertos por capa, reduciendo el coste computacional por token frente a un denso del mismo tamaño; encaja en pipelines de asistencia a desarrolladores si se dispone del adaptador `ergo_nvfp4`.
- Despliegue en clústeres de GPUs con memoria limitada: la cuantización NVFP4 reduce el checkpoint a 614,50 GiB, lo que permite servirlo en 8×H100 80 GB o 8×H200 141 GB en lugar de requerir el doble de memoria para el BF16 original.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible para estudiar el impacto de NVFP4 en calidad de generación frente al BF16 base, con métricas de reconstrucción ya publicadas (cosine 0,997234, L2 relativo 0,074434).
- Investigación en compresión de MoE: el layout documentado en `ergo_nvfp4.json` (nombres de tensores, ejes de almacenamiento, convenciones de escala) permite reutilizar el conversor y el lector para otros modelos MoE con estructura similar.
- Reproducción de flujos de cuantización en hardware prosumer: el proceso se ejecutó en dos DGX Spark, lo que documenta un camino viable para convertir checkpoints de escala frontera sin un clúster dedicado.
- Verificación de integridad en producción: los 65 shards van acompañados de `SHA256SUMS`, lo que permite validar descargas completas con `sha256sum -c` antes de cargar el modelo en un servicio crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de reconstrucción de una única matriz de experto:

| Metrica de reconstruccion (experto unico, capa 1, experto 0, down_proj) | Resultado |
|---|---:|
| Similitud coseno | 0,997234 |
| Error L2 relativo | 0,074434 |
| Error absoluto maximo | 0,024414 |

La calidad de generación extremo a extremo, la precisión en tareas y el throughput de servicio para esta conversión aún no se han medido según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 614,50 GiB en NVFP4, por lo que se necesita un nodo multi-GPU con al menos esa capacidad agregada más overhead de activaciones y KV cache (no cuantificados en la información).
- GPU recomendadas: 8×H100 80 GB (640 GB) o 8×H200 141 GB (1.128 GB) para cubrir el checkpoint con margen; el proceso de conversión se validó en 2×NVIDIA DGX Spark, pero eso no implica que la inferencia completa quepa en esas GPUs.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090; se requeriría un clúster multi-GPU.
- Opciones de despliegue: el layout `ergo_nvfp4` requiere un adaptador propio; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible. El lector de referencia funciona en CPU con PyTorch y `safetensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-NVFP4 (Tesseract3D) | 564.385.054.464 (1,1 B declarados en base) | no disponible | NVFP4 en expertos, BF16 resto | amazon-ergo-open-weight-license | Pesos pendientes en el momento de la publicación |
| Ergo-bf16 (Amazon-FMR) | 1,1 B declarados | no disponible | BF16 | amazon-ergo-open-weight-license | Disponible en Hugging Face |
| Alternativas MoE de escala frontera | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de más de 500.000 millones de parámetros con cuantización FP4) en el material proporcionado.

## Limitaciones y advertencias

- El checkpoint completo de pesos no estaba publicado en el momento de la creación de la ficha: el repo contiene solo la model card y `.gitattributes` como preview; los 65 shards, el índice, el lector y `SHA256SUMS` se añaden tras verificar la conversión.
- La inferencia requiere un adaptador específico para el layout `ergo_nvfp4`; no funciona con `transformers` estándar sin ese código.
- Solo soporta inglés (`en`), lo que limita su uso en aplicaciones multilingües.
- La licencia `amazon-ergo-open-weight-license` incluye un Exhibit A de política de uso aceptable; es responsabilidad del usuario revisar las restricciones antes de uso comercial.
- No se han medido calidad de generación extremo a extremo, precisión en tareas ni throughput de servicio: las únicas métricas publicadas son de reconstrucción de una matriz de experto.
- El error L2 relativo de 0,074434 en la matriz de prueba indica una pérdida de precisión no trivial que puede degradar tareas sensibles (código, matemáticas) sin evaluación específica.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El tag `region:us` y el tamaño del repo (659,9 GB) implican requisitos de almacenamiento y ancho de banda considerables para la descarga.
- La cuantización solo afecta a expertos enrutados; el resto del modelo en BF16 mantiene el coste de memoria de atención, embeddings y cabeza de salida, lo que limita el ahorro total frente a una cuantización completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tesseract3D/Ergo-NVFP4
- Archivos y versiones: https://huggingface.co/Tesseract3D/ERGO-NVFP4/tree/main
- Modelo base Ergo-bf16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Model card original de Amazon: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/f47e685ec4b5095a0880e05cc514a4026859f9ed/README.md
- Licencia Amazon Ergo Open-Weights: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/f47e685ec4b5095a0880e05cc514a4026859f9ed/LICENSE.md
